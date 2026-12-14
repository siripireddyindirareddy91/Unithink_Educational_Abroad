-- Do not silently change what an existing consent refers to.
create function public.guard_application_document_identity() returns trigger language plpgsql security invoker set search_path='' as $$
begin
 if new.id<>old.id or new.user_id<>old.user_id or new.category<>old.category or new.name<>old.name or new.path<>old.path or new.mime<>old.mime or new.size<>old.size or new.created_at<>old.created_at then raise exception 'Document identity is immutable; upload a new file and explicitly replace its college attachment';end if;
 return new;
end;$$;
revoke all on function public.guard_application_document_identity() from public,anon;
create trigger application_document_identity before update on public.college_application_documents for each row execute function public.guard_application_document_identity();
