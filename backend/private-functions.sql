-- Keep privileged implementations out of the exposed API schema.
alter function public.session_is_active() set schema app_private;
alter function public.redeem_assessment_code(text) set schema app_private;
grant usage on schema app_private to authenticated;
revoke all on app_private.access_codes from public,anon,authenticated;
create function public.session_is_active() returns boolean language sql stable security invoker set search_path='' as $$select app_private.session_is_active();$$;
create function public.redeem_assessment_code(p_code text) returns boolean language sql security invoker set search_path='' as $$select app_private.redeem_assessment_code(p_code);$$;
revoke all on function public.session_is_active() from public,anon;
revoke all on function public.redeem_assessment_code(text) from public,anon;
grant execute on function public.session_is_active(),public.redeem_assessment_code(text),app_private.session_is_active(),app_private.redeem_assessment_code(text) to authenticated;
