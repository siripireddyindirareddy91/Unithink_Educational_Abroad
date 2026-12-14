-- Additive public college facts. Personal student profile tables are untouched.
create table public.india_regions(id text primary key,name text unique not null,kind text not null check(kind in ('state','union-territory')));
create table public.india_colleges(
 id text primary key,name text not null,city text not null,region_id text not null references public.india_regions(id),
 ownership text not null default 'unknown' check(ownership in ('government','private','unknown')),
 website text,admission_url text,courses jsonb not null default '[]' check(jsonb_typeof(courses)='array'),
 accreditations jsonb not null default '[]' check(jsonb_typeof(accreditations)='array'),placements jsonb not null default '[]' check(jsonb_typeof(placements)='array'),
 sources jsonb not null check(jsonb_typeof(sources)='object' and sources ? 'identity'),checked_on date not null,published boolean not null default false,
 updated_at timestamptz not null default now(),unique(name,region_id)
);
create table public.india_college_rankings(
 college_id text not null references public.india_colleges(id),category text not null,year integer not null check(year between 2000 and 2199),
 rank integer not null check(rank>0),source jsonb not null check(jsonb_typeof(source)='object'),primary key(college_id,category,year)
);
create index india_colleges_region_type on public.india_colleges(region_id,ownership) where published;
create index india_colleges_courses on public.india_colleges using gin(courses);
create index india_rankings_sort on public.india_college_rankings(category,year,rank);
alter table public.india_regions enable row level security;
alter table public.india_colleges enable row level security;
alter table public.india_college_rankings enable row level security;
revoke all on public.india_regions,public.india_colleges,public.india_college_rankings from public,anon,authenticated;
grant select on public.india_regions,public.india_colleges,public.india_college_rankings to anon,authenticated;
grant all on public.india_regions,public.india_colleges,public.india_college_rankings to service_role;
create policy regions_public_read on public.india_regions for select to anon,authenticated using(true);
create policy colleges_published_read on public.india_colleges for select to anon,authenticated using(published);
create policy ranking_published_read on public.india_college_rankings for select to anon,authenticated using(exists(select 1 from public.india_colleges c where c.id=college_id and c.published));
create function public.import_india_colleges(p_records jsonb) returns integer language plpgsql security invoker set search_path='' as $$
declare item jsonb;n integer:=0;
begin
 if jsonb_typeof(p_records)<>'array' or jsonb_array_length(p_records)>500 then raise exception 'Invalid import batch';end if;
 for item in select value from jsonb_array_elements(p_records) loop
  insert into public.india_colleges(id,name,city,region_id,ownership,website,admission_url,courses,accreditations,placements,sources,checked_on,published)
  values(item->>'id',item->>'name',item->>'city',item->>'region_id',item->>'ownership',item->>'website',item->>'admission_url',item->'courses',item->'accreditations',item->'placements',item->'sources',(item->>'checked_on')::date,(item->>'published')::boolean)
  on conflict(id) do update set name=excluded.name,city=excluded.city,region_id=excluded.region_id,ownership=case when excluded.ownership='unknown' then public.india_colleges.ownership else excluded.ownership end,website=coalesce(excluded.website,public.india_colleges.website),admission_url=coalesce(excluded.admission_url,public.india_colleges.admission_url),courses=case when excluded.courses='[]'::jsonb then public.india_colleges.courses else excluded.courses end,accreditations=case when excluded.accreditations='[]'::jsonb then public.india_colleges.accreditations else excluded.accreditations end,placements=case when excluded.placements='[]'::jsonb then public.india_colleges.placements else excluded.placements end,sources=public.india_colleges.sources||excluded.sources,checked_on=excluded.checked_on,published=public.india_colleges.published,updated_at=now();
  if item->'ranking' is not null and item->'ranking'<>'null'::jsonb then
  insert into public.india_college_rankings(college_id,category,year,rank,source)
  values(item->>'id',item->'ranking'->>'category',(item->'ranking'->>'year')::integer,(item->'ranking'->>'rank')::integer,item->'ranking'->'source')
  on conflict(college_id,category,year) do update set rank=excluded.rank,source=excluded.source;
  end if;
  n:=n+1;
 end loop;
 return n;
end;$$;
revoke all on function public.import_india_colleges(jsonb) from public,anon,authenticated;
grant execute on function public.import_india_colleges(jsonb) to service_role;
create function public.discover_india_colleges(p_region text,p_city text,p_ownership text,p_course text,p_specialization text,p_level text,p_max_fee numeric,p_fee_basis text,p_fee_year text,p_category text,p_year integer,p_ranked boolean,p_limit integer,p_offset integer)
returns jsonb language sql stable security invoker set search_path='' as $$
 with matches as (
 select c.*,r.rank,r.category,r.year,r.source as ranking_source from public.india_colleges c
 left join public.india_college_rankings r on r.college_id=c.id and r.category=p_category and r.year=p_year
 where c.published and (p_region is null or c.region_id=p_region) and (p_city is null or c.city=p_city)
 and (p_ownership is null or c.ownership=p_ownership) and (not p_ranked or r.rank is not null)
 and ((p_course is null and p_specialization is null and p_level is null and p_max_fee is null) or exists(
 select 1 from jsonb_array_elements(c.courses) x where (p_course is null or x->>'name'=p_course)
 and (p_specialization is null or x->'specializations' ? p_specialization) and (p_level is null or x->>'level'=p_level)
 and (p_max_fee is null or (jsonb_typeof(x->'fee'->'amount')='number' and (x->'fee'->>'amount')::numeric<=p_max_fee and x->'fee'->>'basis'=p_fee_basis and (p_fee_year is null or x->'fee'->>'academic_year'=p_fee_year)))
 ))),page as(select * from matches order by case when p_ranked then rank end asc nulls last,lower(name),id limit greatest(1,least(coalesce(p_limit,5),50)) offset greatest(0,coalesce(p_offset,0)))
 select jsonb_build_object('matched',(select count(*) from matches),'records',coalesce((select jsonb_agg((to_jsonb(page)-'rank'-'category'-'year'-'ranking_source')||jsonb_build_object('ranking',case when rank is null then null else jsonb_build_object('rank',rank,'category',category,'year',year,'source',ranking_source) end)) from page),'[]'::jsonb));
$$;
revoke all on function public.discover_india_colleges(text,text,text,text,text,text,numeric,text,text,text,integer,boolean,integer,integer) from public;
grant execute on function public.discover_india_colleges(text,text,text,text,text,text,numeric,text,text,text,integer,boolean,integer,integer) to anon,authenticated;
create function public.india_college_metadata() returns jsonb language sql stable security invoker set search_path='' as $$
 select jsonb_build_object(
 'regions',(select jsonb_agg(to_jsonb(r)||jsonb_build_object('verified_records',(select count(*) from public.india_colleges c where c.region_id=r.id and c.published)) order by r.name) from public.india_regions r),
 'cities',(select coalesce(jsonb_agg(x),'[]'::jsonb) from(select distinct region_id,city from public.india_colleges where published order by city) x),
 'courses',(select coalesce(jsonb_agg(x),'[]'::jsonb) from(select distinct x->>'name' as name,x->>'level' as level from public.india_colleges c cross join jsonb_array_elements(c.courses) x where c.published) x),
 'specializations',(select coalesce(jsonb_agg(distinct s),'[]'::jsonb) from public.india_colleges c cross join jsonb_array_elements(c.courses) x cross join jsonb_array_elements_text(x->'specializations') s where c.published),
 'ranking_editions',(select coalesce(jsonb_agg(x),'[]'::jsonb) from(select distinct category,year from public.india_college_rankings r join public.india_colleges c on c.id=r.college_id where c.published order by year desc,category) x),
 'fee_years',(select coalesce(jsonb_agg(distinct x->'fee'->>'academic_year') filter(where x->'fee'->>'academic_year' is not null),'[]'::jsonb) from public.india_colleges c cross join jsonb_array_elements(c.courses) x where c.published)
 );
$$;
revoke all on function public.india_college_metadata() from public;
grant execute on function public.india_college_metadata() to anon,authenticated;
