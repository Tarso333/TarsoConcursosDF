# ARCHITECTURE — TarsoConcursosDF

> Documento vivo. Descreve **como** o sistema é construído.
> O **porquê** de cada escolha está em [`DECISIONS.md`](./DECISIONS.md).
> Fonte da verdade do produto: `TarsoConcursosDF_Especificacao.pdf`.

- **Última atualização:** 2026-06-19
- **Responsável:** Tech Lead
- **Status:** Baseline aprovado (pré-implementação)

---

## 1. Princípios Arquiteturais

1. **Definitivo sobre temporário** — nenhuma gambiarra quando há solução adequada.
2. **Projetar para a próxima fase** — criar *costuras* (seams) para multi-tenancy, IA e mobile antes de precisar delas, sem construí-las antecipadamente.
3. **Type-safety ponta a ponta** — um único contrato de tipos do banco ao frontend (Prisma → Zod → cliente).
4. **Domínio isolado de infraestrutura** — regras de negócio não dependem de framework, ORM ou provedor de nuvem.
5. **Stateless por padrão** — backend sem estado de sessão em memória; escala horizontal trivial.
6. **Segurança por padrão** — ownership de dados imposto na camada de aplicação desde o primeiro commit.
7. **Observável desde cedo** — logs estruturados e health checks fazem parte da fundação, não de um retrofit.

---

## 2. Visão Macro (Runtime)

```
┌───────────────────────────────────────────────────────────┐
│                        CLIENTE (Web)                       │
│            Next.js (App Router) + TypeScript               │
│              Tailwind CSS + shadcn/ui                      │
│        TanStack Query (server cache) + Zustand (UI)        │
└───────────────────────────┬───────────────────────────────┘
                            │ HTTPS — REST/JSON (+ cookies httpOnly)
┌───────────────────────────▼───────────────────────────────┐
│                     API (Backend)                          │
│             Node.js + Fastify + TypeScript                 │
│   Zod (validação) · @fastify/jwt · @fastify/swagger        │
│   Camadas: Routes → Services → Repositories → Prisma       │
└──────┬──────────────────┬───────────────────┬─────────────┘
       │                  │                   │
┌──────▼──────┐    ┌──────▼──────┐     ┌──────▼───────────┐
│ PostgreSQL  │    │    Redis    │     │   AI Adapter     │
│ (primário)  │    │ cache/filas │     │ (Claude/OpenAI)  │
│ + pg_vector │    │  + sessões  │     │   — Fase 3       │
└─────────────┘    └─────────────┘     └──────────────────┘
```

Componentes entre tracejado/“Fase X” são **costuras planejadas**, não construídas no MVP.

---

## 3. Estrutura do Repositório (Monorepo)

Gerenciado com **pnpm workspaces + Turborepo**.

```
tarsoconcursosdf/
├── apps/
│   ├── api/                 # Backend Fastify
│   │   ├── src/
│   │   │   ├── modules/     # auth, questions, flashcards, srs, ...
│   │   │   │   └── <mod>/   # routes.ts · service.ts · repository.ts · schema.ts
│   │   │   ├── plugins/     # jwt, cors, swagger, rate-limit, prisma
│   │   │   ├── lib/         # errors, logger, config, result helpers
│   │   │   └── server.ts
│   │   └── test/
│   └── web/                 # Frontend Next.js (App Router)
│       ├── app/             # rotas (route groups: (public)/(app)/(admin))
│       ├── components/      # ui (shadcn) + features
│       ├── lib/             # api client, query hooks, auth
│       └── test/
├── packages/
│   ├── db/                  # Prisma schema, migrations, seed, client
│   ├── shared/              # Zod schemas + tipos compartilhados (contrato API)
│   └── config/              # tsconfig, eslint, prettier compartilhados
├── infra/
│   └── docker-compose.yml   # Postgres + Redis para dev local
├── .github/workflows/       # CI (lint, typecheck, test, build)
├── ARCHITECTURE.md · DECISIONS.md · ROADMAP.md · TASKS.md
└── package.json · pnpm-workspace.yaml · turbo.json
```

**Regra de dependência:** `apps/*` dependem de `packages/*`. `packages/*` nunca dependem de `apps/*`. O pacote `shared` é a fronteira de contrato entre web e api.

---

## 4. Stack Tecnológico

| Camada | Tecnologia | Observação |
|---|---|---|
| Linguagem | TypeScript (strict) | Único idioma em todo o monorepo |
| Frontend | Next.js 14+ (App Router) | SSR p/ landing, RSC p/ performance |
| UI | Tailwind CSS + shadcn/ui | Acessível, sem CSS spaghetti |
| Estado servidor | TanStack Query | Cache, loading/error, invalidation |
| Estado UI | Zustand | Global leve, sem boilerplate |
| Gráficos | Recharts | Nativo React |
| Backend | Fastify | Alto desempenho, plugin system |
| Validação | Zod | Schemas compartilhados web/api |
| ORM | Prisma | Migrations versionadas, type-safe |
| Banco | PostgreSQL 16 | ACID, JSONB, FTS, pg_vector |
| Cache/Filas | Redis | Sessões, fila de revisão, rate limit |
| Auth | @fastify/jwt + @fastify/cookie | Access + refresh rotation |
| Docs API | @fastify/swagger (OpenAPI) | Gerado a partir dos schemas Zod |
| Testes | Vitest + Supertest/inject | Playwright (E2E) na Fase 2 |
| Observabilidade | pino (logs) + Sentry | Posthog (analytics) Fase 4 |
| SRS | ts-fsrs | Biblioteca FSRS validada |
| Gerenciador de pacotes | pnpm 9 (workspaces) | Instalado via npm global (ver ADR-012) |
| Build/Run API | tsx (dev) + tsup (build) | ESM, bundle com pacotes internos (ADR-014) |
| Estilo | Tailwind CSS v3 (pin) | Estável + compatível com shadcn/ui (ADR-013) |
| Dev local | Docker Compose | Postgres + Redis reproduzíveis |

---

## 5. Padrões Transversais

### 5.1 Camadas do Backend
`Route` (HTTP + validação Zod) → `Service` (regra de negócio) → `Repository` (acesso a dados via Prisma).
O domínio (Service) **não** conhece Fastify nem HTTP. Repositories são o único ponto que toca o Prisma.

### 5.2 Contrato de API
Schemas Zod vivem em `packages/shared`. A API valida entrada/saída com eles e **gera o OpenAPI** a partir deles. O frontend importa os mesmos tipos — não há divergência possível entre cliente e servidor.

### 5.3 Tratamento de Erros
Hierarquia de erros de domínio (`AppError` → `NotFoundError`, `ValidationError`, `UnauthorizedError`, `ConflictError`). Um error handler central do Fastify traduz para HTTP + corpo padronizado `{ error: { code, message, details } }`. Nunca vaza stack trace em produção.

### 5.4 Ownership / Multi-tenancy (costura)
Toda entidade pertencente ao usuário carrega `userId`. **Todo** acesso a dados de usuário passa por um repository com escopo obrigatório por `userId` — nunca uma query “solta”. Isso torna o isolamento correto desde o MVP single-user e prepara o terreno para **Postgres Row-Level Security** como defesa em profundidade na Fase 4. Ver [ADR-007](./DECISIONS.md).

### 5.5 Integração de IA (costura)
Uma interface `AIService` com adapters intercambiáveis (Claude padrão, OpenAI fallback). Nenhum módulo de negócio chama um SDK de IA diretamente. No MVP a interface existe; a implementação é adiada para a Fase 3. Ver [ADR-009](./DECISIONS.md).

### 5.6 Cache
Redis para: fila diária de revisão pré-computada, resultados de filtros de questões frequentes e rate limiting. Política de invalidação explícita por chave de domínio (ex.: `srs:queue:{userId}`).

### 5.7 Configuração
12-factor: toda config por variável de ambiente, validada com Zod no boot (`lib/config.ts`). A aplicação **falha rápido** se uma variável obrigatória faltar.

---

## 6. Modelo de Dados (resumo)

Entidades núcleo (detalhe completo na Etapa 3 da especificação):

`User · ExamBoard(Banca) · Contest(Concurso) · Position(Cargo) · Subject(Disciplina) · Topic(Assunto) · Question · Option · Answer · MockExam(Simulado) · Flashcard · Deck · SpacedRepetitionProgress · CurriculumWeight(PesoEdital) · StudyPlan · StudySession`

Convenções: PK `id` (cuid/uuid), timestamps `createdAt/updatedAt`, soft delete (`deletedAt`) em entidades de progresso do usuário, `metadata JSONB` como válvula de escape para extensões sem migração disruptiva.

---

## 7. Ambientes

| Ambiente | Banco | Deploy | Uso |
|---|---|---|---|
| Local | Docker Compose (PG+Redis) | `pnpm dev` | Desenvolvimento |
| CI | PG efêmero em container | GitHub Actions | Lint, typecheck, testes |
| Produção (MVP) | Postgres gerenciado (Supabase/Neon) + Upstash Redis | Railway/Render | Uso real |

---

## 8. Segurança (baseline)

- Senhas com `bcrypt` (custo ≥ 12).
- JWT access curto (15 min) + refresh rotacionado (httpOnly, secure, sameSite).
- Rate limiting em login e endpoints sensíveis.
- Headers de segurança (`@fastify/helmet`), CORS restrito por origem.
- Validação Zod em **toda** entrada (corpo, query, params).
- Ownership imposto por repository (seção 5.4).
- Segredos só por variável de ambiente; nunca commitados.

---

## 9. Observabilidade (baseline)

- Logs estruturados JSON (`pino`) com `requestId` correlacionável.
- Health checks `GET /health` (liveness) e `GET /ready` (dependências).
- Sentry para captura de exceções (Fase 2+).
- Métricas de latência/erro expostas para scrape (Fase 2+).

---

## 10. Itens Adiados (com costura preparada)

| Item | Fase | Costura existente desde o MVP |
|---|---|---|
| IA (flashcards, diagnóstico, chat) | 3 | Interface `AIService` |
| Busca avançada (Meilisearch) | 2/3 | Abstração de busca no repository |
| Multi-tenant + planos pagos | 4 | Escopo por `userId`, modelo `plano` |
| Row-Level Security | 4 | `userId` em todas as tabelas |
| Mobile (React Native) | 5 | API REST desacoplada + `shared` |
| Modo offline | 5 | PWA-ready no frontend |
