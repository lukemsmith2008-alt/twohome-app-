-- Removes the trip calendar table and everything in it.
drop table if exists public.client_trips cascade;
drop function if exists public.client_trips_touch();
