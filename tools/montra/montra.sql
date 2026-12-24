-- Cartas que decoram as partes informativas do site. Lista pública para ler; só o admin altera, por RPC.
create table if not exists public.site_cards (
  path text primary key check (path ~ '^(en|jp|cn|tw)/[A-Za-z0-9._-]+/[A-Za-z0-9_-]+$'),
  name text not null check (char_length(name) between 1 and 120),
  added_at timestamptz not null default now()
);
alter table public.site_cards enable row level security;
revoke all on public.site_cards from anon, authenticated;
grant select on public.site_cards to anon, authenticated;
create policy site_cards_read on public.site_cards for select to anon, authenticated using (true);

create or replace function public.admin_montra() returns json language plpgsql stable security definer set search_path to 'public' as $$
begin
  if not public.is_admin() then raise exception 'sem_permissao'; end if;
  return (select coalesce(json_agg(json_build_object('path',path,'name',name) order by added_at desc, path),'[]'::json) from site_cards);
end $$;
create or replace function public.admin_montra_set(p_path text, p_name text, p_on boolean) returns void language plpgsql security definer set search_path to 'public' as $$
declare n text := btrim(coalesce(p_name,''));
begin
  if not public.is_admin() then raise exception 'sem_permissao'; end if;
  if p_on then insert into site_cards(path,name) values (p_path,n) on conflict (path) do nothing;
  else delete from site_cards where path = p_path; end if;
  if found then perform private.admin_note(case when p_on then 'montra_juntar' else 'montra_tirar' end, null, n, p_path); end if;
end $$;
revoke all on function public.admin_montra() from public, anon;
revoke all on function public.admin_montra_set(text,text,boolean) from public, anon;
grant execute on function public.admin_montra() to authenticated;
grant execute on function public.admin_montra_set(text,text,boolean) to authenticated;
