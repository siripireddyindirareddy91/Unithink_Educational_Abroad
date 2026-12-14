alter table public.india_colleges add column details jsonb not null default '{}'::jsonb check(jsonb_typeof(details)='object' and octet_length(details::text)<=64000);
comment on column public.india_colleges.details is 'Optional source-backed profile facts. Empty objects mean unknown, never zero or not offered.';
