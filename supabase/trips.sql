-- Hearth client portal: trip calendar ("Let us know you're coming").
-- Run once in Supabase: SQL Editor > New query > paste all of this > Run.
-- To remove it again, run trips-undo.sql (that also deletes any trips clients entered).
create table if not exists public.client_trips(
  id         uuid primary key default gen_random_uuid(),
  home_id    text not null,
  email      text not null default lower(auth.jwt() ->> 'email'),
  arrive     date not null,             -- the day they arrive at this home
  depart     date,                      -- the day they leave it again (optional)
  prep       jsonb not null default '[]'::jsonb,   -- arrival requests the client ticked
  note       text not null default '',
  status     text not null default 'requested' check (status in ('requested','confirmed','cancelled')),
  team_note  text not null default '',
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
alter table public.client_trips enable row level security;

-- Clients: see, add and change trips only for homes they have portal access to.
drop policy if exists "client trips" on public.client_trips;
create policy "client trips" on public.client_trips for all to authenticated
  using (exists (select 1 from public.client_access a
                 where a.home_id = client_trips.home_id and lower(a.email) = lower(auth.jwt() ->> 'email')))
  with check (exists (select 1 from public.client_access a
                 where a.home_id = client_trips.home_id and lower(a.email) = lower(auth.jwt() ->> 'email')));

-- Team: see and update every trip.
drop policy if exists "team trips" on public.client_trips;
create policy "team trips" on public.client_trips for all to authenticated
  using (public.is_team()) with check (public.is_team());

create or replace function public.client_trips_touch() returns trigger language plpgsql as $$
begin new.updated_at := now(); return new; end $$;
drop trigger if exists client_trips_touch on public.client_trips;
create trigger client_trips_touch before update on public.client_trips
  for each row execute function public.client_trips_touch();
