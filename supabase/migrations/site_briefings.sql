-- Briefings e pedidos de orçamento enviados pelo site da A12.
-- Só a função "briefing" (chave de serviço) lê e grava: RLS ligado e nenhuma política.
create table if not exists public.site_briefings (
  id uuid primary key default gen_random_uuid(),
  protocolo text not null unique,
  tipo text not null check (tipo in ('hidrossanitario','eletrico','orcamento')),
  titulo text not null,
  nome text not null, email text not null, telefone text, local text,
  respostas jsonb not null default '[]'::jsonb,
  arquivos jsonb not null default '[]'::jsonb,
  situacao text not null default 'enviando' check (situacao in ('enviando','recebido')),
  aviso_email text not null default 'pendente',
  origem_hash text,
  criado_em timestamptz not null default now(),
  recebido_em timestamptz
);
create index if not exists site_briefings_origem on public.site_briefings (origem_hash, criado_em desc);
alter table public.site_briefings enable row level security;
revoke all on public.site_briefings from anon, authenticated;
grant all on public.site_briefings to service_role;

insert into storage.buckets (id, name, public, file_size_limit)
values ('briefings', 'briefings', false, 52428800) on conflict (id) do nothing;
