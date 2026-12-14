-- Additive Phase 8: separate owner-only application documents and private activity.
create table public.college_application_documents(
 id uuid primary key,user_id uuid not null references auth.users(id) on delete cascade,
 category text not null check(category in ('resume','tenth','twelfth','degree-marksheets','graduation-certificate','entrance-scorecard','identity','photograph','other')),
 name text not null check(length(name) between 1 and 160),path text unique not null check(path like user_id::text||'/%'),
 mime text not null check(mime in ('application/pdf','image/jpeg','image/png')),size integer not null check(size between 1 and 10485760),
 status text not null default 'pending' check(status in ('pending','uploaded')),created_at timestamptz not null default now()
);
alter table public.college_application_documents enable row level security;
revoke all on public.college_application_documents from public,anon,authenticated;
grant select,insert,update,delete on public.college_application_documents to authenticated;
create policy application_document_owner on public.college_application_documents for all to authenticated using(user_id=(select auth.uid()) and (select public.session_is_active())) with check(user_id=(select auth.uid()) and (select public.session_is_active()));
create table public.college_application_document_links(
 user_id uuid not null references auth.users(id) on delete cascade,college_id text not null,category text not null,document_id uuid not null references public.college_application_documents(id) on delete cascade,
 consented_at timestamptz not null default now(),primary key(user_id,college_id,category),
 foreign key(user_id,college_id) references public.college_application_drafts(user_id,college_id) on delete cascade
);
alter table public.college_application_document_links enable row level security;
revoke all on public.college_application_document_links from public,anon,authenticated;
grant select,insert,update,delete on public.college_application_document_links to authenticated;
create policy application_document_link_owner on public.college_application_document_links for all to authenticated
 using(user_id=(select auth.uid()) and (select public.session_is_active()))
 with check(user_id=(select auth.uid()) and (select public.session_is_active()) and exists(select 1 from public.college_application_documents d where d.id=document_id and d.user_id=auth.uid() and d.status='uploaded' and d.category=college_application_document_links.category));
insert into storage.buckets(id,name,public,file_size_limit,allowed_mime_types) values('college-application-documents','college-application-documents',false,10485760,array['application/pdf','image/jpeg','image/png']);
create policy application_files_insert on storage.objects for insert to authenticated with check(bucket_id='college-application-documents' and (storage.foldername(name))[1]=(select auth.uid())::text and (select public.session_is_active()));
create policy application_files_select on storage.objects for select to authenticated using(bucket_id='college-application-documents' and (storage.foldername(name))[1]=(select auth.uid())::text and (select public.session_is_active()));
create policy application_files_delete on storage.objects for delete to authenticated using(bucket_id='college-application-documents' and (storage.foldername(name))[1]=(select auth.uid())::text and (select public.session_is_active()));
create table public.college_application_events(
 id uuid primary key,user_id uuid not null references auth.users(id) on delete cascade,college_id text not null,
 fingerprint text not null check(fingerprint ~ '^[a-f0-9]{64}$'),kind text not null check(kind in ('handoff','integration')),
 status text not null check(status in ('handoff_required','started','submitted','failed','requires_action','uncertain')),
 reference text, response jsonb,checklist jsonb not null check(jsonb_typeof(checklist)='object'),
 created_at timestamptz not null default now(),completed_at timestamptz,
 foreign key(user_id,college_id) references public.college_application_drafts(user_id,college_id) on delete cascade,
 unique(user_id,college_id,fingerprint,kind)
);
alter table public.college_application_events enable row level security;
revoke all on public.college_application_events from public,anon,authenticated;
grant select,insert on public.college_application_events to authenticated;
grant all on public.college_application_events to service_role;
create policy application_event_owner_read on public.college_application_events for select to authenticated using(user_id=(select auth.uid()) and (select public.session_is_active()));
create policy application_event_handoff on public.college_application_events for insert to authenticated with check(user_id=(select auth.uid()) and (select public.session_is_active()) and kind='handoff' and status='handoff_required' and reference is null and response is null and completed_at is null);
