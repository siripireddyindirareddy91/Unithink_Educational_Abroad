create or replace function public.import_india_colleges(p_records jsonb) returns integer language plpgsql security invoker set search_path='' as $$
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

create or replace function public.india_college_metadata() returns jsonb language sql stable security invoker set search_path='' as $$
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
