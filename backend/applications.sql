-- Private preparation drafts only; no external submissions or payments.
create table public.college_application_drafts(
 user_id uuid not null references auth.users(id) on delete cascade,
 college_id text not null references public.india_colleges(id),
 status text not null default 'draft' check(status='draft'),
 config jsonb not null check(coalesce(jsonb_typeof(config)='object' and config->>'mode'='preparation-only' and config->>'collegeId'=college_id and jsonb_typeof(config->'fields')='array' and jsonb_array_length(config->'fields') between 1 and 50 and octet_length(config::text)<=24000,false)),
 fields jsonb not null check(jsonb_typeof(fields)='object' and octet_length(fields::text)<=40000),
 profile_revision integer not null check(profile_revision>0),revision integer not null default 1 check(revision>0),
 created_at timestamptz not null default now(),updated_at timestamptz not null default now(),primary key(user_id,college_id)
);
alter table public.college_application_drafts enable row level security;
revoke all on public.college_application_drafts from public,anon,authenticated;
grant select,insert,update,delete on public.college_application_drafts to authenticated;
grant all on public.college_application_drafts to service_role;
create policy application_draft_read on public.college_application_drafts for select to authenticated using(user_id=(select auth.uid()) and (select public.session_is_active()));
create policy application_draft_insert on public.college_application_drafts for insert to authenticated with check(user_id=(select auth.uid()) and (select public.session_is_active()) and exists(select 1 from public.college_recommendation_state s where s.user_id=auth.uid() and college_id=any(s.selected_ids)) and exists(select 1 from public.india_colleges c where c.id=college_id and c.published));
create policy application_draft_update on public.college_application_drafts for update to authenticated using(user_id=(select auth.uid()) and (select public.session_is_active())) with check(user_id=(select auth.uid()) and (select public.session_is_active()));
create policy application_draft_delete on public.college_application_drafts for delete to authenticated using(user_id=(select auth.uid()) and (select public.session_is_active()));
create function public.guard_college_application_draft() returns trigger language plpgsql security invoker set search_path='' as $$
begin
 if TG_OP='INSERT' then
  perform 1 from public.college_student_profiles where user_id=auth.uid() and revision=new.profile_revision and profile->'review'->>'confirmed'='true' for update;
  if not found then raise exception 'Confirmed profile revision required';end if;
  if not exists(select 1 from public.college_application_drafts where user_id=new.user_id and college_id=new.college_id) and (select count(*) from public.college_application_drafts where user_id=new.user_id)>=10 then raise exception 'At most ten drafts; remove an obsolete draft first';end if;
 elsif new.user_id<>old.user_id or new.college_id<>old.college_id or new.config<>old.config or new.profile_revision<>old.profile_revision or new.created_at<>old.created_at or new.revision<>old.revision+1 then raise exception 'Draft identity and mapping are immutable; revision must advance by one';
 end if;
 if exists(select 1 from jsonb_each(new.fields) f where jsonb_typeof(f.value)<>'string') then raise exception 'Draft values must be strings';end if;
 return new;
end;$$;
revoke all on function public.guard_college_application_draft() from public,anon;
create trigger college_application_draft_guard before insert or update on public.college_application_drafts for each row execute function public.guard_college_application_draft();
create function public.create_college_application_drafts(p_items jsonb,p_profile_revision integer,p_recommendation_revision integer) returns setof public.college_application_drafts language plpgsql security invoker set search_path='' as $$
begin
 if jsonb_typeof(p_items)<>'array' or jsonb_array_length(p_items) not between 1 and 10 then raise exception 'Choose one to ten colleges';end if;
 perform 1 from public.college_student_profiles where user_id=auth.uid() and revision=p_profile_revision and profile->'review'->>'confirmed'='true' for update;
 if not found then return;end if;
 perform 1 from public.college_recommendation_state where user_id=auth.uid() and revision=p_recommendation_revision for update;
 if not found then return;end if;
 if exists(select 1 from jsonb_array_elements(p_items) i where not exists(select 1 from public.college_recommendation_state s where s.user_id=auth.uid() and i->>'college_id'=any(s.selected_ids))) then return;end if;
 insert into public.college_application_drafts(user_id,college_id,config,fields,profile_revision)
 select auth.uid(),i->>'college_id',i->'config',i->'fields',p_profile_revision from jsonb_array_elements(p_items) i on conflict(user_id,college_id) do nothing;
 return query select d.* from public.college_application_drafts d where d.user_id=auth.uid() and d.college_id in(select i->>'college_id' from jsonb_array_elements(p_items) i);
end;$$;
revoke all on function public.create_college_application_drafts(jsonb,integer,integer) from public,anon;
grant execute on function public.create_college_application_drafts(jsonb,integer,integer) to authenticated;
