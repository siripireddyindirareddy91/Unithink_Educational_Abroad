-- Additive owner-only structured profile storage; original profiles/assessments unchanged.
create table public.college_student_profiles (
 user_id uuid primary key references auth.users(id) on delete cascade,
 profile jsonb not null check (octet_length(profile::text)<=64000 and jsonb_typeof(profile)='object' and profile ? 'schemaVersion' and profile->>'schemaVersion'='1'),
 revision integer not null default 1 check(revision>0),
 updated_at timestamptz not null default now()
);
alter table public.college_student_profiles enable row level security;
revoke all on public.college_student_profiles from public,anon,authenticated;
grant select,insert,update on public.college_student_profiles to authenticated;
create policy college_profile_owner on public.college_student_profiles for all to authenticated
 using(user_id=(select auth.uid()) and (select public.session_is_active()))
 with check(user_id=(select auth.uid()) and (select public.session_is_active()));
-- A single atomic conditional UPDATE or INSERT; stale revisions never overwrite a newer save.
create or replace function public.save_college_student_profile(p_profile jsonb,p_revision integer)
returns setof public.college_student_profiles language plpgsql security invoker set search_path='' as $$
begin
 if p_revision=0 then
  return query insert into public.college_student_profiles(user_id,profile,revision)
  values(auth.uid(),p_profile,1) on conflict(user_id) do nothing returning *;
 elsif p_revision>0 then
  return query update public.college_student_profiles set profile=p_profile,revision=revision+1,updated_at=now()
  where user_id=auth.uid() and revision=p_revision returning *;
 end if;
end;
$$;
revoke all on function public.save_college_student_profile(jsonb,integer) from public,anon;
grant execute on function public.save_college_student_profile(jsonb,integer) to authenticated;
