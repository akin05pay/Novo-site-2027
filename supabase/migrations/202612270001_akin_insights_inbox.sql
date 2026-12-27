create table public.akin_insights_inbox (
 id uuid primary key default gen_random_uuid(),
 created_at timestamptz not null default now(),
 kind text not null check (kind in ('comment','article')),
 page text not null check (page ~ '^/blog/(pt/)?([a-z0-9-]{1,120}\.html)?$'),
 author text not null check (length(trim(author)) between 2 and 70),
 title text,
 email text,
 body text not null check (length(trim(body)) between 8 and 15000 and length(body)<=15000),
 consent boolean not null check (consent),
 status text not null default 'pending' check (status in ('pending','published','declined','reviewed')),
 check ((kind='comment' and page like '%.html' and email is null and title is null and length(body)<=1500)
 or (kind='article' and status<>'published' and title is not null and length(trim(title)) between 5 and 160 and email is not null and length(email)<=254 and email ~ '^[^@[:space:]]+@[^@[:space:]]+\.[^@[:space:]]+$'))
);
create index akin_insights_page on public.akin_insights_inbox(page,status,created_at);
alter table public.akin_insights_inbox enable row level security;
revoke all on public.akin_insights_inbox from public,anon,authenticated;
grant insert(kind,page,author,title,email,body,consent) on public.akin_insights_inbox to anon;
grant select(author,body,created_at,page) on public.akin_insights_inbox to anon;
create policy send_pending on public.akin_insights_inbox for insert to anon with check (status='pending' and consent);
create policy read_moderated on public.akin_insights_inbox for select to anon using (kind='comment' and status='published');
create function public.akin_insights_throttle() returns trigger language plpgsql security definer set search_path='' as $$
begin
 perform pg_catalog.pg_advisory_xact_lock(6811276);
 if (select count(*) from public.akin_insights_inbox where created_at>now()-interval '1 minute')>=40 or exists(
 select 1 from public.akin_insights_inbox where page=new.page and author=new.author and created_at>now()-interval '30 seconds'
 ) then raise exception 'Please retry later' using errcode='PT429'; end if;
 return new;
end $$;
revoke all on function public.akin_insights_throttle() from public,anon,authenticated;
create trigger akin_limit before insert on public.akin_insights_inbox for each row execute function public.akin_insights_throttle();
