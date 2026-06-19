# TarsoConcursosDF

Plataforma de estudos especializada em concursos públicos do **Distrito Federal**:
banco de questões, simulados, caderno de erros, revisão espaçada, flashcards,
planejamento de estudos, dashboard de desempenho e IA aplicada ao aprendizado.

> Documentação do projeto: [`ARCHITECTURE.md`](./ARCHITECTURE.md) ·
> [`DECISIONS.md`](./DECISIONS.md) · [`ROADMAP.md`](./ROADMAP.md) · [`TASKS.md`](./TASKS.md)

---

## Stack

- **Monorepo:** pnpm workspaces + Turborepo
- **Backend:** Node.js + Fastify + TypeScript + Zod + Prisma
- **Frontend:** Next.js (App Router) + Tailwind CSS + TanStack Query + Zustand
- **Banco:** PostgreSQL · **Cache:** Redis
- **Testes:** Vitest

## Estrutura

```
apps/
  api/        # Backend Fastify
  web/        # Frontend Next.js
packages/
  db/         # Prisma (schema, client, migrations, seed)
  shared/     # Contratos Zod + tipos compartilhados (api <-> web)
  config/     # tsconfig, ESLint e Prettier compartilhados
infra/        # docker-compose (Postgres + Redis)
```

---

## Pré-requisitos

| Ferramenta | Versão | Observação |
| --- | --- | --- |
| Node.js | 20.18.0 (ver `.nvmrc`) | — |
| pnpm | 9.x | `npm install -g pnpm@9.15.0` |
| Docker Desktop | recente | Necessário para Postgres + Redis locais |

> No Windows, o diretório global do npm (`%APPDATA%\npm`) precisa estar no PATH
> para que o comando `pnpm` seja reconhecido.

## Como rodar (desenvolvimento)

```bash
# 1. Instalar dependências (gera o client do Prisma automaticamente)
pnpm install

# 2. Criar o arquivo de ambiente
cp .env.example .env

# 3. Subir Postgres + Redis (requer Docker Desktop em execução)
pnpm infra:up

# 4. Aplicar o schema do banco
pnpm db:migrate

# 5. Subir API (porta 3333) + Web (porta 3000)
pnpm dev
```

Endpoints úteis:

- Web: <http://localhost:3000>
- API health: <http://localhost:3333/health>
- API readiness: <http://localhost:3333/ready>
- API docs (OpenAPI/Swagger): <http://localhost:3333/docs>

## Scripts principais

| Comando | Descrição |
| --- | --- |
| `pnpm dev` | Sobe API + Web em modo desenvolvimento |
| `pnpm build` | Build de produção de todos os pacotes |
| `pnpm lint` | ESLint em todo o monorepo |
| `pnpm typecheck` | Checagem de tipos |
| `pnpm test` | Testes (Vitest) |
| `pnpm format` | Formata o código com Prettier |
| `pnpm infra:up` / `infra:down` | Sobe/derruba Postgres + Redis (Docker) |
| `pnpm db:migrate` | Cria/aplica migrations (dev) |
| `pnpm db:seed` | Popula dados de seed |
| `pnpm db:studio` | Abre o Prisma Studio |
