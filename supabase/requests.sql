-- Hearth client portal: checklist requests ("Request a change").
-- Run once in Supabase: SQL Editor > New query > paste all of this > Run.
-- To remove it again, run requests-undo.sql (that also deletes the requests clients sent).
create table if not exists public.client_requests(
  id         uuid primary key default gen_random_uuid(),
  home_id    text not null,
  email      text not null default lower(auth.jwt() ->> 'email'),
  kind       text not null check (kind in ('add','remove','note','once')),
  label      text not null,                 -- the task, the instruction, or the one-time request
  target     text not null default '',      -- the existing checklist item (for remove and note)
  status     text not null default 'requested'
             check (status in ('requested','priced','accepted','approved','declined','cancelled')),
  price      numeric(8,2),                  -- per visit, set by the team when it costs extra
  team_note  text not null default '',
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
alter table public.client_requests enable row level security;

drop policy if exists "client requests" on public.client_requests;
create policy "client requests" on public.client_requests for all to authenticated
  using (exists (select 1 from public.client_access a
                 where a.home_id = client_requests.home_id and lower(a.email) = lower(auth.jwt() ->> 'email')))
  with check (exists (select 1 from public.client_access a
                 where a.home_id = client_requests.home_id and lower(a.email) = lower(auth.jwt() ->> 'email')));
drop policy if exists "team requests" on public.client_requests;
create policy "team requests" on public.client_requests for all to authenticated
  using (public.is_team()) with check (public.is_team());

-- Clients may only: send new requests, cancel their own open request, or accept/decline a price.
-- Everything else (approving, pricing, notes) is the team's.
create or replace function public.client_requests_guard() returns trigger language plpgsql as $$
begin
  new.updated_at := now();
  if public.is_team() then return new; end if;
  if tg_op = 'INSERT' then
    new.status := 'requested'; new.price := null; new.team_note := '';
    return new;
  end if;
  if new.home_id <> old.home_id or new.kind <> old.kind or new.label <> old.label or new.target <> old.target
     or new.price is distinct from old.price or new.team_note <> old.team_note then
    raise exception 'Only the Hearth team can change that';
  end if;
  if (old.status = 'requested' and new.status = 'cancelled')
     or (old.status = 'priced' and new.status in ('accepted','declined')) then
    return new;
  end if;
  raise exception 'Only the Hearth team can change that';
end $$;
drop trigger if exists client_requests_guard on public.client_requests;
create trigger client_requests_guard before insert or update on public.client_requests
  for each row execute function public.client_requests_guard();
