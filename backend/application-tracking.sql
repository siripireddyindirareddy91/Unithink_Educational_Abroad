create table public.college_application_tracking(
 user_id uuid not null references auth.users(id) on delete cascade,college_id text not null references public.india_colleges(id),
 college_name text not null check(length(college_name) between 1 and 300),course text not null check(length(course) between 1 and 200),cycle text not null default '' check(cycle='' or cycle ~ '^(19|20|21)[0-9]{2}$'),
 manual_status text check(manual_status in ('Recommended','Shortlisted','Draft','Information Required','Ready for Review','Submitted','Under Review','Offer Received','Rejected')),
 reported_date date check(reported_date between date '1900-01-01' and (now() at time zone 'Asia/Kolkata')::date),reported_reference text check(length(reported_reference)<=200),note text not null default '' check(length(note)<=2000),attested boolean not null default false,
 archived boolean not null default false,revision integer not null default 1 check(revision>0),created_at timestamptz not null default now(),updated_at timestamptz not null default now(),primary key(user_id,college_id),
 check(manual_status not in ('Submitted','Under Review','Offer Received','Rejected') or attested)
);
alter table public.college_application_tracking enable row level security;
revoke all on public.college_application_tracking from public,anon,authenticated;
grant select,insert,update on public.college_application_tracking to authenticated;
create policy application_tracking_read on public.college_application_tracking for select to authenticated using(user_id=(select auth.uid()) and (select public.session_is_active()));
create policy application_tracking_insert on public.college_application_tracking for insert to authenticated with check(user_id=(select auth.uid()) and (select public.session_is_active()) and (exists(select 1 from public.college_application_drafts d where d.user_id=auth.uid() and d.college_id=college_application_tracking.college_id) or exists(select 1 from public.college_recommendation_state s where s.user_id=auth.uid() and college_application_tracking.college_id=any(s.selected_ids))));
create policy application_tracking_update on public.college_application_tracking for update to authenticated using(user_id=(select auth.uid()) and (select public.session_is_active())) with check(user_id=(select auth.uid()) and (select public.session_is_active()));
create function public.guard_application_tracking() returns trigger language plpgsql security invoker set search_path='' as $$
begin
 perform 1 from public.college_student_profiles where user_id=auth.uid() for update;
 if not found then raise exception 'Saved student profile required';end if;
 if TG_OP='UPDATE' and (new.user_id<>old.user_id or new.college_id<>old.college_id or new.college_name<>old.college_name or new.course<>old.course or new.cycle<>old.cycle or new.created_at<>old.created_at or new.revision<>old.revision+1) then raise exception 'Tracking identity is immutable and revision must advance';end if;
 if not new.archived and (select count(*) from public.college_application_tracking where user_id=new.user_id and not archived and college_id<>new.college_id)>=10 then raise exception 'At most ten active applications';end if;
 return new;
end;$$;
revoke all on function public.guard_application_tracking() from public,anon;
create trigger application_tracking_guard before insert or update on public.college_application_tracking for each row execute function public.guard_application_tracking();
create function public.sync_college_application_tracking(p_items jsonb,p_profile_revision integer,p_recommendation_revision integer) returns setof public.college_application_tracking language plpgsql security invoker set search_path='' as $$
begin
 if jsonb_typeof(p_items)<>'array' or jsonb_array_length(p_items)>10 then raise exception 'At most ten applications per sync';end if;
 perform 1 from public.college_student_profiles where user_id=auth.uid() and revision=p_profile_revision for update;if not found then return;end if;
 perform 1 from public.college_recommendation_state where user_id=auth.uid() and revision=p_recommendation_revision for update;if not found then return;end if;
 insert into public.college_application_tracking(user_id,college_id,college_name,course,cycle)
 select auth.uid(),i->>'college_id',i->>'college_name',i->>'course',coalesce(i->>'cycle','') from jsonb_array_elements(p_items) i where not exists(select 1 from public.college_application_tracking t where t.user_id=auth.uid() and t.college_id=i->>'college_id')
 on conflict(user_id,college_id) do nothing;
 return query select * from public.college_application_tracking where user_id=auth.uid() order by created_at,college_id;
end;$$;
revoke all on function public.sync_college_application_tracking(jsonb,integer,integer) from public,anon;
grant execute on function public.sync_college_application_tracking(jsonb,integer,integer) to authenticated;
create index application_tracking_active on public.college_application_tracking(user_id,archived);
