-- Private single-use recovery tokens. Existing RLS and account permissions stay intact.
alter table ut_auth.settings add column recovery_key_hash text;
create table ut_auth.password_resets(token_hash text primary key,user_id uuid not null references ut_auth.accounts(id),created_at timestamptz not null default now(),expires_at timestamptz not null,consumed_at timestamptz,delivery_state text not null default 'queued' check(delivery_state in ('queued','accepted','failed')),provider_reference text);
create index ut_reset_owner on ut_auth.password_resets(user_id);
create table ut_auth.reset_attempts(email_hash text not null,client_hash text not null,created_at timestamptz not null default now());
create index ut_reset_attempt_window on ut_auth.reset_attempts(created_at);
alter table ut_auth.password_resets enable row level security;
alter table ut_auth.reset_attempts enable row level security;
revoke all on ut_auth.password_resets,ut_auth.reset_attempts from public,anon,authenticated;

create function public.ut_recovery_start(p_key text,p_email text,p_hash text,p_client text) returns jsonb language plpgsql security definer set search_path='' as $$
declare uid uuid; eh text;
begin
 if p_key is null or length(p_key)<32 or not exists(select 1 from ut_auth.settings where singleton and recovery_key_hash=encode(extensions.digest(p_key,'sha256'),'hex')) then return jsonb_build_object('ok',false,'code','forbidden');end if;
 if p_hash is null or p_hash !~ '^[a-f0-9]{64}$' or p_client is null or p_client !~ '^[a-f0-9]{64}$' or p_email is null or length(p_email)>254 then return jsonb_build_object('ok',false,'code','invalid');end if;
 eh:=encode(extensions.digest(lower(btrim(p_email)),'sha256'),'hex');
 perform pg_advisory_xact_lock(hashtextextended('ut-reset:'||eh,0));
 if (select count(*) from ut_auth.reset_attempts where email_hash=eh and created_at>now()-interval '15 minutes')>=4 or (select count(*) from ut_auth.reset_attempts where client_hash=p_client and created_at>now()-interval '15 minutes')>=12 then return jsonb_build_object('ok',false,'code','rate');end if;
 insert into ut_auth.reset_attempts(email_hash,client_hash) values(eh,p_client);
 select id into uid from ut_auth.accounts where email=lower(btrim(p_email)) and not disabled for update;
 if uid is null then return jsonb_build_object('ok',true,'eligible',false);end if;
 update ut_auth.password_resets set consumed_at=now() where user_id=uid and consumed_at is null;
 insert into ut_auth.password_resets(token_hash,user_id,expires_at) values(p_hash,uid,now()+interval '20 minutes');
 return jsonb_build_object('ok',true,'eligible',true);
end;$$;

create function public.ut_recovery_delivery(p_key text,p_hash text,p_state text,p_reference text) returns boolean language plpgsql security definer set search_path='' as $$
begin
 if p_key is null or not exists(select 1 from ut_auth.settings where singleton and recovery_key_hash=encode(extensions.digest(p_key,'sha256'),'hex')) then return false;end if;
 if p_state not in ('accepted','failed') then return false;end if;
 update ut_auth.password_resets set delivery_state=p_state,provider_reference=left(p_reference,200),consumed_at=case when p_state='failed' then now() else consumed_at end where token_hash=p_hash;
 return found;
end;$$;

create function public.ut_recovery_finish(p_token text,p_password text) returns boolean language plpgsql security definer set search_path='' as $$
declare uid uuid; digest text; valid boolean;
begin
 if p_token is null or p_token !~ '^[a-f0-9]{64}$' or p_password is null or length(p_password)<12 or octet_length(p_password)>72 then return false;end if;
 digest:=encode(extensions.digest(p_token,'sha256'),'hex');
 select user_id into uid from ut_auth.password_resets where token_hash=digest;
 if uid is null then return false;end if;
 perform 1 from ut_auth.accounts where id=uid and not disabled for update;
 if not found then return false;end if;
 select true into valid from ut_auth.password_resets where token_hash=digest and consumed_at is null and expires_at>now() for update;
 if valid is distinct from true then return false;end if;
 update ut_auth.accounts set password_hash=extensions.crypt(p_password,extensions.gen_salt('bf',12)),failed_attempts=0,locked_until=null where id=uid;
 update ut_auth.sessions set revoked_at=now() where user_id=uid and revoked_at is null;
 update ut_auth.password_resets set consumed_at=now() where user_id=uid and consumed_at is null;
 return true;
end;$$;
revoke all on function public.ut_recovery_start(text,text,text,text),public.ut_recovery_delivery(text,text,text,text),public.ut_recovery_finish(text,text) from public,anon,authenticated;
grant execute on function public.ut_recovery_start(text,text,text,text),public.ut_recovery_delivery(text,text,text,text),public.ut_recovery_finish(text,text) to service_role;
notify pgrst,'reload schema';
