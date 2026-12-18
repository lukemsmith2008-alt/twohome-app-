-- Hearth client portal: push notifications for new reports and statements.
-- Run once in Supabase: SQL Editor > New query > paste all of this > Run.
create extension if not exists pg_net with schema extensions;

-- Phones that turned on notifications. A client can only see and change their own.
create table if not exists public.push_subs(
  endpoint   text primary key,
  email      text not null,
  p256dh     text not null,
  auth       text not null,
  created_at timestamptz not null default now()
);
alter table public.push_subs enable row level security;
drop policy if exists "own push subs" on public.push_subs;
create policy "own push subs" on public.push_subs for all to authenticated
  using (lower(email) = lower(auth.jwt() ->> 'email'))
  with check (lower(email) = lower(auth.jwt() ->> 'email'));

-- Keys the notify function creates for itself, and a log so each document notifies once.
-- Row level security with no policies: only the function (service role) can read them.
create table if not exists public.push_keys(
  id int primary key, public_key text not null, private_key text not null);
alter table public.push_keys enable row level security;
create table if not exists public.push_log(
  doc_id text primary key, sent_at timestamptz not null default now());
alter table public.push_log enable row level security;

-- When the team app publishes a new report or statement, call the notify function.
create or replace function public.notify_new_client_doc() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if new.kind in ('report', 'statement') then
    begin
      perform net.http_post(
        url := 'https://hbgsyaofudiuajobwfaa.supabase.co/functions/v1/notify',
        body := jsonb_build_object('id', new.id),
        headers := '{"Content-Type": "application/json"}'::jsonb);
    exception when others then null;  -- never block publishing
    end;
  end if;
  return new;
end $$;
drop trigger if exists client_docs_notify on public.client_docs;
create trigger client_docs_notify after insert on public.client_docs
  for each row execute function public.notify_new_client_doc();
