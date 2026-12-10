create table public.assessment_access(user_id uuid primary key references auth.users(id) on delete cascade,full_access boolean not null default false);
alter table public.assessment_access enable row level security;
create policy access_own_read on public.assessment_access for select to authenticated using(user_id=(select auth.uid()));
grant select on public.assessment_access to authenticated;
create schema if not exists app_private;
revoke all on schema app_private from public,anon,authenticated;
create table app_private.access_codes(code_hash text primary key,expires_at timestamptz not null,used_by uuid references auth.users(id));
-- Privileged operations are confined to the caller's verified identity.
create function public.redeem_assessment_code(p_code text) returns boolean language plpgsql security definer set search_path='' as $$
declare target text;
begin
 if auth.uid() is null or length(p_code)<16 or length(p_code)>80 then return false;end if;
 target=encode(extensions.digest(p_code,'sha256'),'hex');
 update app_private.access_codes set used_by=auth.uid() where code_hash=target and expires_at>now() and (used_by is null or used_by=auth.uid());
 if not found then return false;end if;
 insert into public.assessment_access(user_id,full_access) values(auth.uid(),true) on conflict(user_id) do update set full_access=true;
 return true;
end;$$;
revoke all on function public.redeem_assessment_code(text) from public,anon;
grant execute on function public.redeem_assessment_code(text) to authenticated;
-- Revoked sessions must not retain access to documents or private account APIs.
create function public.session_is_active() returns boolean language sql stable security definer set search_path='' as $$
 select auth.uid() is not null and exists(select 1 from auth.sessions s where s.user_id=auth.uid() and s.id::text=auth.jwt()->>'session_id');
$$;
revoke all on function public.session_is_active() from public,anon;
grant execute on function public.session_is_active() to authenticated;
create or replace function public.save_assessment(p_kind text,p_state jsonb,p_revision integer) returns setof public.assessments language sql security invoker set search_path='' as $$
 insert into public.assessments(user_id,kind,state,revision)
 select auth.uid(),p_kind,p_state,1 where p_revision=0 or exists(select 1 from public.assessments a where a.user_id=auth.uid() and a.kind=p_kind and a.revision=p_revision)
 on conflict(user_id,kind) do update set state=excluded.state,revision=public.assessments.revision+1,updated_at=now()
 where public.assessments.revision=p_revision returning *;
$$;
