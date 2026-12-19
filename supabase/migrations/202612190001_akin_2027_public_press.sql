create table public.akin_2027_press (
published_on date primary key, publisher text not null, headline text not null,
url text not null check (url like 'https://%'), published boolean not null default false);
alter table public.akin_2027_press enable row level security;
revoke all on public.akin_2027_press from public,anon,authenticated;
grant select on public.akin_2027_press to anon,authenticated;
create policy published_only on public.akin_2027_press for select to anon,authenticated using (published);
insert into public.akin_2027_press values
('2026-07-13','CNN Brasil','Akin anuncia meta de R$ 10 milhões para expandir a AgroDeri','https://www.cnnbrasil.com.br/agro/akin-s-a-capta-r10-milhoes-para-digitalizar-agronegocio/',true),
('2025-11-06','Agrolink','AgroDeri e AgrInvest aproximam produção agrícola e mercado financeiro','https://www.agrolink.com.br/noticias/inovacao-brasileira-conecta-o-campo-ao-mercado-financeiro_507793.html',true);
