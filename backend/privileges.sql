-- Remove provider default table grants, then grant only needed operations.
revoke all on public.account_roles,public.profiles,public.guardian_links,public.enquiries,public.assessments,public.documents,public.payment_orders,public.portal_records,public.referrals,public.assessment_access from anon,authenticated;
grant select on public.account_roles,public.guardian_links,public.portal_records,public.assessment_access to authenticated;
grant select,insert,update on public.profiles,public.assessments,public.documents to authenticated;
grant insert on public.enquiries to anon,authenticated;
grant select on public.enquiries to authenticated;
grant select,insert on public.payment_orders,public.referrals to authenticated;
