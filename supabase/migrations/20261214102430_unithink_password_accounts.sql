-- Unithink owns accounts and sessions. Supabase remains database/storage only.
-- Initial cutover permits the existing deployment until the final switch.
do $$begin
 if (select count(*) from pg_policies where schemaname='public' and (coalesce(qual,'') like '%auth.uid()%' or coalesce(with_check,'') like '%auth.uid()%'))<>28 then raise exception 'Ownership policy scope changed; review migration again.';end if;
 if (select count(*) from pg_constraint where contype='f' and confrelid='auth.users'::regclass and connamespace in ('public'::regnamespace,'app_private'::regnamespace))<>19 then raise exception 'Account reference scope changed; review migration again.';end if;
 if exists(select 1 from auth.users where email is null) then raise exception 'A non-email identity requires an explicit migration plan.';end if;
end;$$;
create schema ut_auth;
revoke all on schema ut_auth from public,anon,authenticated;
grant usage on schema ut_auth to anon,authenticated,service_role;
create table ut_auth.settings(singleton boolean primary key default true check(singleton),allow_legacy boolean not null default true);
insert into ut_auth.settings values(true,true);
create table ut_auth.accounts(id uuid primary key default gen_random_uuid(),email text not null unique check(email=lower(btrim(email))),name text not null default '',password_hash text,failed_attempts integer not null default 0,locked_until timestamptz,disabled boolean not null default false,created_at timestamptz not null default now());
create table ut_auth.sessions(token_hash text primary key,user_id uuid not null references ut_auth.accounts(id),created_at timestamptz not null default now(),expires_at timestamptz not null,revoked_at timestamptz);
create index ut_sessions_owner on ut_auth.sessions(user_id);
create table ut_auth.registration_attempts(client_key text not null,created_at timestamptz not null default now());
create index ut_registration_window on ut_auth.registration_attempts(created_at,client_key);
create table ut_auth.migration_backup(kind text not null,name text not null,definition jsonb not null,primary key(kind,name));
alter table ut_auth.accounts enable row level security;
alter table ut_auth.sessions enable row level security;
alter table ut_auth.settings enable row level security;
alter table ut_auth.registration_attempts enable row level security;
alter table ut_auth.migration_backup enable row level security;
revoke all on all tables in schema ut_auth from public,anon,authenticated;

-- IDs and password hashes move inside the database; no credentials leave it.
insert into ut_auth.accounts(id,email,name,password_hash,created_at,disabled)
select id,lower(btrim(email)),left(coalesce(raw_user_meta_data->>'name',''),120),nullif(encrypted_password,''),created_at,coalesce(banned_until>now(),false) or deleted_at is not null from auth.users where email is not null;

create function ut_auth.subject_id() returns uuid language plpgsql stable security definer set search_path='' as $$
declare token text; subject uuid;
begin
 token:=coalesce(nullif(current_setting('request.headers',true),'')::jsonb->>'x-unithink-session','');
 if token ~ '^[a-f0-9]{64}$' then
  select s.user_id into subject from ut_auth.sessions s join ut_auth.accounts a on a.id=s.user_id where s.token_hash=encode(extensions.digest(token,'sha256'),'hex') and s.revoked_at is null and s.expires_at>now() and not a.disabled;
  return subject;
 end if;
 if (select allow_legacy from ut_auth.settings where singleton) then return auth.uid();end if;
 return null;
end;$$;
revoke all on function ut_auth.subject_id() from public;
grant execute on function ut_auth.subject_id() to anon,authenticated,service_role;

-- These RPCs are callable only by the server-side accounts gateway.
create function public.ut_password_register(p_email text,p_name text,p_password text,p_client_key text) returns jsonb language plpgsql security definer set search_path='' as $$
declare new_id uuid;
begin
 if p_email is null or p_name is null or p_password is null or p_client_key is null or length(p_email)>254 or p_email<>lower(btrim(p_email)) or p_email !~ '^[^[:space:]@]+@[^[:space:]@]+\.[^[:space:]@]+$' or length(btrim(p_name)) not between 2 and 120 or octet_length(p_password) not between 12 and 72 or p_client_key !~ '^[a-f0-9]{64}$' then return jsonb_build_object('ok',false,'code','invalid');end if;
 perform pg_advisory_xact_lock(hashtextextended('ut-registration',0));
 if (select count(*) from ut_auth.registration_attempts where created_at>now()-interval '15 minutes' and client_key=p_client_key)>=20 or (select count(*) from ut_auth.registration_attempts where created_at>now()-interval '1 hour')>=200 then return jsonb_build_object('ok',false,'code','rate');end if;
 insert into ut_auth.registration_attempts(client_key) values(p_client_key);
 insert into ut_auth.accounts(email,name,password_hash) values(p_email,btrim(p_name),extensions.crypt(p_password,extensions.gen_salt('bf',12))) on conflict(email) do nothing returning id into new_id;
 if new_id is null then return jsonb_build_object('ok',false,'code','exists');end if;
 insert into public.profiles(user_id,name) values(new_id,btrim(p_name));
 return jsonb_build_object('ok',true);
end;$$;

create function public.ut_password_login(p_email text,p_password text,p_token text) returns jsonb language plpgsql security definer set search_path='' as $$
declare a ut_auth.accounts%rowtype; matched boolean;
begin
 if p_token is null or p_password is null or p_token !~ '^[a-f0-9]{64}$' or octet_length(p_password) not between 1 and 72 then return null;end if;
 select * into a from ut_auth.accounts where email=lower(btrim(p_email)) for update;
 if not found then perform extensions.crypt(p_password,extensions.gen_salt('bf',12));return null;end if;
 if a.disabled or a.locked_until>now() or a.password_hash is null then return null;end if;
 matched:=extensions.crypt(p_password,a.password_hash)=a.password_hash;
 if matched is not true then update ut_auth.accounts set failed_attempts=case when locked_until<now() then 1 else failed_attempts+1 end,locked_until=case when locked_until<now() then null when failed_attempts>=9 then now()+interval '15 minutes' else locked_until end where id=a.id;return null;end if;
 update ut_auth.accounts set failed_attempts=0,locked_until=null where id=a.id;
 insert into ut_auth.sessions(token_hash,user_id,expires_at) values(encode(extensions.digest(p_token,'sha256'),'hex'),a.id,now()+interval '7 days');
 return jsonb_build_object('id',a.id,'email',a.email,'user_metadata',jsonb_build_object('name',a.name));
end;$$;

create function public.ut_password_session(p_token text) returns jsonb language sql stable security definer set search_path='' as $$
 select jsonb_build_object('id',a.id,'email',a.email,'user_metadata',jsonb_build_object('name',a.name)) from ut_auth.sessions s join ut_auth.accounts a on a.id=s.user_id where p_token ~ '^[a-f0-9]{64}$' and s.token_hash=encode(extensions.digest(p_token,'sha256'),'hex') and s.revoked_at is null and s.expires_at>now() and not a.disabled;
$$;
create function public.ut_password_logout(p_token text) returns boolean language plpgsql security definer set search_path='' as $$
begin update ut_auth.sessions set revoked_at=now() where token_hash=encode(extensions.digest(p_token,'sha256'),'hex') and revoked_at is null;return true;end;$$;
revoke all on function public.ut_password_register(text,text,text,text),public.ut_password_login(text,text,text),public.ut_password_session(text),public.ut_password_logout(text) from public,anon,authenticated;
grant execute on function public.ut_password_register(text,text,text,text),public.ut_password_login(text,text,text),public.ut_password_session(text),public.ut_password_logout(text) to service_role;

-- Preserve every existing ownership/parent/partner predicate while resolving
-- identity from revocable Unithink sessions instead of provider JWTs.
do $$declare r record; statement text; role_list text;begin
 for r in select * from pg_policies where schemaname='public' and (coalesce(qual,'') like '%auth.uid()%' or coalesce(with_check,'') like '%auth.uid()%') loop
  insert into ut_auth.migration_backup values('policy',r.schemaname||'.'||r.tablename||'.'||r.policyname,to_jsonb(r));
  select string_agg(quote_ident(x),',') into role_list from (select distinct unnest(r.roles||array['anon']::name[])::text as x) q;
  statement:=format('alter policy %I on %I.%I to %s',r.policyname,r.schemaname,r.tablename,role_list);
  if r.qual is not null then statement:=statement||' using ('||replace(r.qual,'auth.uid()','ut_auth.subject_id()')||')';end if;
  if r.with_check is not null then statement:=statement||' with check ('||replace(r.with_check,'auth.uid()','ut_auth.subject_id()')||')';end if;
  execute statement;
 end loop;
 for r in select p.oid,n.nspname,p.proname,pg_get_functiondef(p.oid) as definition from pg_proc p join pg_namespace n on n.oid=p.pronamespace where n.nspname in ('public','app_private') and p.prosrc like '%auth.uid()%' loop
  insert into ut_auth.migration_backup values('function',r.oid::regprocedure::text,jsonb_build_object('definition',r.definition));
  if not (r.nspname='app_private' and r.proname='session_is_active') then execute replace(r.definition,'auth.uid()','ut_auth.subject_id()');end if;
 end loop;
 for r in select oid,conrelid,conname,pg_get_constraintdef(oid) as definition from pg_constraint where contype='f' and confrelid='auth.users'::regclass and connamespace in ('public'::regnamespace,'app_private'::regnamespace) loop
  insert into ut_auth.migration_backup values('foreign-key',r.conrelid::regclass::text||'.'||r.conname,jsonb_build_object('definition',r.definition));
  execute format('alter table %s drop constraint %I',r.conrelid::regclass,r.conname);
  execute format('alter table %s add constraint %I %s',r.conrelid::regclass,r.conname,replace(r.definition,'REFERENCES auth.users(id)','REFERENCES ut_auth.accounts(id)'));
 end loop;
end;$$;
-- Explicit permissions for the 17 existing private application tables only.
grant select on public.account_roles,public.assessment_access,public.guardian_links,public.portal_records to anon;
grant select,insert,update on public.profiles,public.assessments,public.documents,public.college_student_profiles,public.college_recommendation_state,public.college_application_tracking to anon;
grant select,insert on public.enquiries,public.payment_orders,public.referrals,public.college_application_events to anon;
grant select,insert,update,delete on public.college_application_drafts,public.college_application_documents,public.college_application_document_links to anon;
grant execute on function public.valid_recommendation_selection(text[]) to anon;
grant usage on schema app_private to anon;
grant execute on function public.save_assessment(text,jsonb,integer),public.save_college_student_profile(jsonb,integer),public.save_recommendation_state(jsonb,text[],integer,integer),public.create_college_application_drafts(jsonb,integer,integer),public.sync_college_application_tracking(jsonb,integer,integer),public.redeem_assessment_code(text),app_private.redeem_assessment_code(text),public.session_is_active() to anon;

create or replace function app_private.session_is_active() returns boolean language sql stable security definer set search_path='' as $$
 select case when coalesce(nullif(current_setting('request.headers',true),'')::jsonb->>'x-unithink-session','') ~ '^[a-f0-9]{64}$' then ut_auth.subject_id() is not null else (select allow_legacy from ut_auth.settings where singleton) and auth.uid() is not null and exists(select 1 from auth.sessions s where s.user_id=auth.uid() and s.id::text=auth.jwt()->>'session_id') end;
$$;
revoke all on function app_private.session_is_active() from public;
grant execute on function app_private.session_is_active() to anon,authenticated;
notify pgrst,'reload schema';
