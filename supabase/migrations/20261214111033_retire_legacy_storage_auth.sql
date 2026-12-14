-- Retire provider-only storage access; preserve all existing folder/guardian predicates.
do $$declare r record; statement text;begin
 for r in select * from pg_policies where schemaname='storage' and tablename='objects' and policyname in ('private_read','private_upload','application_files_select','application_files_insert','application_files_delete') loop
  insert into ut_auth.migration_backup values('policy','storage.objects.'||r.policyname,to_jsonb(r));
  statement:=format('alter policy %I on storage.objects',r.policyname);
  if r.qual is not null then statement:=statement||' using (('||replace(r.qual,'auth.uid()','ut_auth.subject_id()')||') and public.session_is_active())';end if;
  if r.with_check is not null then statement:=statement||' with check (('||replace(r.with_check,'auth.uid()','ut_auth.subject_id()')||') and public.session_is_active())';end if;
  execute statement;
 end loop;
 update ut_auth.settings set allow_legacy=false where singleton;
end;$$;
notify pgrst,'reload schema';
