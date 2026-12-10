-- New, isolated Unithink database. Authorization never uses editable user metadata.
create table public.account_roles(user_id uuid primary key references auth.users(id) on delete cascade, role text not null check(role in ('student','parent','partner','admin')));
alter table public.account_roles enable row level security;
create policy roles_read_own on public.account_roles for select to authenticated using(user_id=(select auth.uid()));
grant select on public.account_roles to authenticated;
create table public.profiles(user_id uuid primary key references auth.users(id) on delete cascade, name text not null default '' check(length(name)<=120), created_at timestamptz not null default now());
alter table public.profiles enable row level security;
create policy profile_own on public.profiles for all to authenticated using(user_id=(select auth.uid())) with check(user_id=(select auth.uid()));
grant select,insert,update on public.profiles to authenticated;
create table public.guardian_links(guardian_id uuid references auth.users(id) on delete cascade, student_id uuid references auth.users(id) on delete cascade, approved_at timestamptz not null default now(), primary key(guardian_id,student_id), check(guardian_id<>student_id));
alter table public.guardian_links enable row level security;
create policy guardian_read on public.guardian_links for select to authenticated using(guardian_id=(select auth.uid()) or student_id=(select auth.uid()));
grant select on public.guardian_links to authenticated;
create table public.enquiries(id uuid primary key, user_id uuid references auth.users(id), name text not null check(length(name) between 2 and 120), phone text not null check(length(phone) between 7 and 25), email text check(length(email)<=254), source text not null check(length(source)<=200), details jsonb not null default '{}' check(octet_length(details::text)<=16000), consent boolean not null check(consent), created_at timestamptz not null default now());
alter table public.enquiries enable row level security;
create policy enquiry_insert on public.enquiries for insert to anon,authenticated with check(user_id is null or user_id=(select auth.uid()));
create policy enquiry_read on public.enquiries for select to authenticated using(user_id=(select auth.uid()) or exists(select 1 from public.account_roles r where r.user_id=(select auth.uid()) and r.role='admin'));
grant insert on public.enquiries to anon,authenticated;
grant select on public.enquiries to authenticated;
create table public.assessments(user_id uuid references auth.users(id) on delete cascade, kind text check(kind in ('career-profile','career-assessment','happy-path')), state jsonb not null check(octet_length(state::text)<=512000), revision integer not null default 1 check(revision>0), updated_at timestamptz not null default now(), primary key(user_id,kind));
alter table public.assessments enable row level security;
create policy assessment_own on public.assessments for all to authenticated using(user_id=(select auth.uid())) with check(user_id=(select auth.uid()));
create policy assessment_parent on public.assessments for select to authenticated using(exists(select 1 from public.guardian_links g where g.guardian_id=(select auth.uid()) and g.student_id=user_id));
grant select,insert,update on public.assessments to authenticated;
create function public.save_assessment(p_kind text,p_state jsonb,p_revision integer) returns setof public.assessments language sql security invoker set search_path='' as $$
 insert into public.assessments(user_id,kind,state,revision) values(auth.uid(),p_kind,p_state,1)
 on conflict(user_id,kind) do update set state=excluded.state,revision=public.assessments.revision+1,updated_at=now()
 where public.assessments.revision=p_revision returning *;
$$;
revoke all on function public.save_assessment(text,jsonb,integer) from public,anon;
grant execute on function public.save_assessment(text,jsonb,integer) to authenticated;
create table public.documents(id uuid primary key,user_id uuid not null references auth.users(id) on delete cascade, name text not null check(length(name)<=160), path text unique not null, mime text not null check(mime in ('application/pdf','image/jpeg','image/png')), size integer not null check(size between 1 and 10485760), status text not null default 'pending' check(status in ('pending','uploaded')),created_at timestamptz not null default now(),check(path like user_id::text||'/%'));
alter table public.documents enable row level security;
create policy document_own on public.documents for all to authenticated using(user_id=(select auth.uid())) with check(user_id=(select auth.uid()));
create policy document_parent on public.documents for select to authenticated using(exists(select 1 from public.guardian_links g where g.guardian_id=(select auth.uid()) and g.student_id=user_id));
grant select,insert,update on public.documents to authenticated;
insert into storage.buckets(id,name,public,file_size_limit,allowed_mime_types) values('student-documents','student-documents',false,10485760,array['application/pdf','image/jpeg','image/png']);
create policy private_upload on storage.objects for insert to authenticated with check(bucket_id='student-documents' and (storage.foldername(name))[1]=(select auth.uid())::text);
create policy private_read on storage.objects for select to authenticated using(bucket_id='student-documents' and ((storage.foldername(name))[1]=(select auth.uid())::text or exists(select 1 from public.guardian_links g where g.guardian_id=(select auth.uid()) and g.student_id::text=(storage.foldername(name))[1])));
create table public.payment_orders(id text primary key,user_id uuid not null references auth.users(id),package text not null,amount integer not null check(amount>0),currency text not null check(currency='INR'),status text not null default 'created' check(status in ('created','paid','failed')),payment_id text unique,created_at timestamptz not null default now(),paid_at timestamptz);
alter table public.payment_orders enable row level security;
create policy payment_read on public.payment_orders for select to authenticated using(user_id=(select auth.uid()));
create policy payment_create on public.payment_orders for insert to authenticated with check(user_id=(select auth.uid()) and status='created' and payment_id is null and paid_at is null);
grant select,insert on public.payment_orders to authenticated;
-- Paid transitions are server-only after Razorpay signature and provider verification.
create table public.portal_records(user_id uuid primary key references auth.users(id),advisor jsonb,counselling jsonb not null default '[]',sessions jsonb not null default '[]',applications jsonb not null default '[]');
alter table public.portal_records enable row level security;
create policy portal_read on public.portal_records for select to authenticated using(user_id=(select auth.uid()) or exists(select 1 from public.guardian_links g where g.guardian_id=(select auth.uid()) and g.student_id=user_id));
grant select on public.portal_records to authenticated;
create table public.referrals(id uuid primary key,partner_id uuid not null references auth.users(id),name text not null,phone text not null,consent boolean not null check(consent),status text not null default 'received' check(status='received'),created_at timestamptz not null default now());
alter table public.referrals enable row level security;
create policy partner_read on public.referrals for select to authenticated using(partner_id=(select auth.uid()) and exists(select 1 from public.account_roles r where r.user_id=(select auth.uid()) and r.role='partner'));
create policy partner_insert on public.referrals for insert to authenticated with check(partner_id=(select auth.uid()) and exists(select 1 from public.account_roles r where r.user_id=(select auth.uid()) and r.role='partner'));
grant select,insert on public.referrals to authenticated;
-- Fresh tables have no PUBLIC access; explicitly granted operations above remain RLS constrained.
revoke all on public.account_roles,public.profiles,public.guardian_links,public.enquiries,public.assessments,public.documents,public.payment_orders,public.portal_records,public.referrals from public;
