-- DoubleCheck moderated chat. Run AFTER schema.sql: Supabase -> SQL Editor -> New query -> paste -> Run.
create table if not exists public.blocked_words (word text primary key check (word = lower(word) and length(word) >= 2));
alter table public.blocked_words enable row level security;  -- no policies: not readable through the API. Add words in the Table Editor.
create table if not exists public.messages (
  id bigint generated always as identity primary key,
  room text not null check (room in ('lobby','rooftop-rush','neon-drift','gravity-lab','daily-cipher','tower-stack','fact-or-fake')),
  nickname text not null check (nickname ~ '^[A-Za-z0-9 _-]{3,16}$'),
  body text not null check (char_length(body) between 1 and 200
    and body !~* '(https?://|www\.|[a-z0-9-]+\.(com|net|org|in|io|me|ly|xyz)\y|\S+@\S+\.\S+|[0-9]{7,})'),
  player_id uuid not null,
  hidden boolean not null default false,
  created_at timestamptz not null default now()
);
create index if not exists messages_room_time on public.messages (room, created_at desc);
create table if not exists public.reports (
  id bigint generated always as identity primary key,
  message_id bigint not null references public.messages(id) on delete cascade,
  reporter_id uuid not null,
  created_at timestamptz not null default now(),
  unique (message_id, reporter_id)
);
alter table public.messages enable row level security;
alter table public.reports enable row level security;
create policy "read visible messages" on public.messages for select using (not hidden);
create policy "post messages" on public.messages for insert with check (hidden = false);
create policy "file reports" on public.reports for insert with check (true);  -- reports are write-only; nobody can read them through the API
grant select, insert on public.messages to anon;
grant insert on public.reports to anon;
create or replace function public.messages_guard() returns trigger language plpgsql security definer set search_path = public as $$
begin
  if (select count(*) from public.messages where player_id = new.player_id and created_at > now() - interval '30 seconds') >= 5 then raise exception 'slow down'; end if;
  if exists (select 1 from public.messages where player_id = new.player_id and body = new.body and created_at > now() - interval '60 seconds') then raise exception 'duplicate message'; end if;
  if exists (select 1 from public.blocked_words w where lower(new.body) like '%' || w.word || '%' or lower(new.nickname) like '%' || w.word || '%') then raise exception 'not allowed'; end if;
  return new;
end $$;
drop trigger if exists messages_guard_t on public.messages;
create trigger messages_guard_t before insert on public.messages for each row execute function public.messages_guard();
create or replace function public.reports_guard() returns trigger language plpgsql security definer set search_path = public as $$
begin
  if (select count(*) from public.reports where reporter_id = new.reporter_id and created_at > now() - interval '1 minute') >= 10 then raise exception 'slow down'; end if;
  return new;
end $$;
drop trigger if exists reports_guard_t on public.reports;
create trigger reports_guard_t before insert on public.reports for each row execute function public.reports_guard();
-- Auto-hide: 3 different people reporting a message hides it until you review it.
create or replace function public.reports_autohide() returns trigger language plpgsql security definer set search_path = public as $$
begin
  if (select count(distinct reporter_id) from public.reports where message_id = new.message_id) >= 3 then update public.messages set hidden = true where id = new.message_id; end if;
  return new;
end $$;
drop trigger if exists reports_autohide_t on public.reports;
create trigger reports_autohide_t after insert on public.reports for each row execute function public.reports_autohide();
-- Moderation (you): hide  ->  update public.messages set hidden = true where id = 123;
--                   review reports -> select message_id, count(*) from public.reports group by 1 order by 2 desc;
