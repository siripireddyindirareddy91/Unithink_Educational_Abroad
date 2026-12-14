-- Private recommendation preferences and planning selections. No application submissions.
create function public.valid_recommendation_selection(ids text[]) returns boolean language sql stable security invoker set search_path='' as $$
 select ids is not null and cardinality(ids)<=10 and array_position(ids,null) is null
 and cardinality(ids)=(select count(distinct x) from unnest(ids) x)
 and not exists(select 1 from unnest(ids) x where not exists(select 1 from public.india_colleges c where c.id=x and c.published));
$$;
revoke all on function public.valid_recommendation_selection(text[]) from public,anon;
grant execute on function public.valid_recommendation_selection(text[]) to authenticated;
create table public.college_recommendation_state(
 user_id uuid primary key references auth.users(id) on delete cascade,
 preferences jsonb not null default '{}' check(jsonb_typeof(preferences)='object' and octet_length(preferences::text)<=12000),
 selected_ids text[] not null default '{}' check(cardinality(selected_ids)<=10 and array_position(selected_ids,null) is null),
 revision integer not null default 1 check(revision>0),updated_at timestamptz not null default now()
);
alter table public.college_recommendation_state enable row level security;
revoke all on public.college_recommendation_state from public,anon,authenticated;
grant select,insert,update on public.college_recommendation_state to authenticated;
create policy recommendation_owner on public.college_recommendation_state for all to authenticated
 using(user_id=(select auth.uid()) and (select public.session_is_active()))
 with check(user_id=(select auth.uid()) and (select public.session_is_active()) and public.valid_recommendation_selection(selected_ids));
create function public.save_recommendation_state(p_preferences jsonb,p_selected_ids text[],p_revision integer,p_profile_revision integer)
returns setof public.college_recommendation_state language plpgsql security invoker set search_path='' as $$
begin
 perform 1 from public.college_student_profiles where user_id=auth.uid() and revision=p_profile_revision and profile->'review'->>'confirmed'='true' for update;
 if not found then return;end if;
 if p_revision=0 then
  return query insert into public.college_recommendation_state(user_id,preferences,selected_ids)
  values(auth.uid(),coalesce(p_preferences,'{}'::jsonb),coalesce(p_selected_ids,'{}'::text[])) on conflict(user_id) do nothing returning *;
 else
  return query update public.college_recommendation_state set preferences=coalesce(p_preferences,preferences),selected_ids=coalesce(p_selected_ids,selected_ids),revision=revision+1,updated_at=now()
  where user_id=auth.uid() and revision=p_revision returning *;
 end if;
end;$$;
revoke all on function public.save_recommendation_state(jsonb,text[],integer,integer) from public,anon;
grant execute on function public.save_recommendation_state(jsonb,text[],integer,integer) to authenticated;
create table public.india_course_recommendation_rules(
 college_id text not null references public.india_colleges(id),course_name text not null,course_level text not null check(course_level in ('UG','PG')),
 rules jsonb not null check(jsonb_typeof(rules)='object' and rules ? 'source'),published boolean not null default false,
 primary key(college_id,course_name,course_level)
);
alter table public.india_course_recommendation_rules enable row level security;
revoke all on public.india_course_recommendation_rules from public,anon,authenticated;
grant select on public.india_course_recommendation_rules to anon,authenticated;
grant all on public.india_course_recommendation_rules to service_role;
create policy rules_published on public.india_course_recommendation_rules for select to anon,authenticated using(published and exists(select 1 from public.india_colleges c where c.id=college_id and c.published));
