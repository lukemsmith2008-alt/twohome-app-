-- Removes the checklist requests table and everything in it.
drop table if exists public.client_requests cascade;
drop function if exists public.client_requests_guard();
