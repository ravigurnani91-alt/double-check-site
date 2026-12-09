-- DoubleCheck leaderboard. Run once in Supabase: SQL Editor -> New query -> paste -> Run.
create table if not exists public.scores (
  id bigint generated always as identity primary key,
  game text not null check (game in ('tower-stack')),
  nickname text not null check (nickname ~ '^[A-Za-z0-9 _-]{3,16}$'),
  score int not null check (score between 1 and 500),
  player_id uuid not null,
  hidden boolean not null default false,
  created_at timestamptz not null default now()
);
create index if not exists scores_game_score on public.scores (game, score desc);
alter table public.scores enable row level security;
create policy "read visible scores" on public.scores for select using (not hidden);
create policy "insert valid scores" on public.scores for insert with check (hidden = false);
grant select, insert on public.scores to anon;
-- no update/delete policies: players cannot edit or remove rows
create or replace function public.scores_rate_limit() returns trigger language plpgsql as $$
begin
  if (select count(*) from public.scores where player_id = new.player_id and created_at > now() - interval '1 minute') >= 6 then
    raise exception 'rate limit';
  end if;
  return new;
end $$;
drop trigger if exists scores_rate on public.scores;
create trigger scores_rate before insert on public.scores for each row execute function public.scores_rate_limit();
-- Moderation: hide a row with:  update public.scores set hidden = true where id = 123;
