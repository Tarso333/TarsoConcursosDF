# DECISIONS — TarsoConcursosDF (Architecture Decision Records)

> Cada decisão arquitetural relevante é registrada como um ADR imutável.
> Quando uma decisão muda, cria-se um novo ADR que **supersede** o anterior (não se reescreve o antigo).
> Formato: Contexto · Decisão · Consequências · Status.

- **Última atualização:** 2026-06-19
- **Status legend:** `Aceito` · `Proposto` · `Substituído` · `Descontinuado`

---

## ADR-001 — Monorepo com pnpm workspaces + Turborepo
**Status:** Aceito
**Contexto:** Frontend (Next.js) e backend (Fastify) compartilham tipos e schemas de validação. Haverá um app mobile na Fase 5. Repositórios separados causariam divergência de contrato e duplicação.
**Decisão:** Monorepo único com `pnpm workspaces` (instalação eficiente, link de pacotes locais) e `Turborepo` (cache de build/test, orquestração de tarefas). Pacote `packages/shared` como fronteira de contrato.
**Consequências:** (+) Type-safety ponta a ponta, refactors atômicos, CI unificado. (−) Tooling de monorepo a configurar; pipelines precisam de filtros por app. Aceitável.

## ADR-002 — Backend Fastify separado do Next.js
**Status:** Aceito
**Contexto:** A especificação aprovada define API Fastify dedicada. Alternativa seria fullstack só com Next.js (API routes/Server Actions).
**Decisão:** Manter a API Fastify desacoplada. Justificativa: (1) app mobile e API pública futuras (Fase 5) consomem a mesma API; (2) backend stateless escala independente do frontend; (3) separação clara de responsabilidades. O custo operacional extra é mitigado pelo monorepo.
**Consequências:** (+) Reuso por múltiplos clientes, escala independente. (−) Dois processos para orquestrar em dev/deploy. Mitigado por Docker Compose e Turborepo.

## ADR-003 — REST + Zod + OpenAPI (em vez de tRPC/GraphQL)
**Status:** Aceito
**Contexto:** Em um monorepo TS, tRPC daria type-safety automática. Porém a especificação prevê OpenAPI e clientes heterogêneos futuros (mobile, API pública).
**Decisão:** REST com schemas Zod compartilhados; OpenAPI gerado a partir dos schemas. Type-safety obtida importando os tipos do `packages/shared` no cliente.
**Consequências:** (+) Contrato padrão da indústria, documentável, consumível por qualquer cliente. (−) Um pouco mais verboso que tRPC. Aceitável dado o roadmap.

## ADR-004 — Prisma como ORM
**Status:** Aceito
**Contexto:** Necessidade de migrations versionadas, type-safety e produtividade sem DBA dedicado.
**Decisão:** Prisma como ORM e ferramenta de migration. Repositories encapsulam o acesso; o domínio não conhece Prisma.
**Consequências:** (+) Tipos gerados, migrations seguras, DX excelente. (−) RLS exige extensão/middleware (ver ADR-007); queries muito complexas podem cair para SQL bruto via `$queryRaw`. Aceitável.

## ADR-005 — PostgreSQL como banco primário + Redis
**Status:** Aceito
**Contexto:** Dados de progresso exigem ACID. Há necessidade futura de full-text search e busca semântica.
**Decisão:** PostgreSQL 16 (ACID, JSONB, FTS nativo, extensão `pg_vector`) como banco primário. Redis para cache, filas de revisão e rate limiting.
**Consequências:** (+) Um banco cobre relacional, JSON, busca textual e vetorial no início, evitando Elasticsearch prematuro. (−) FTS do PG tem limites de escala — endereçado pelo ADR-008-search (migração a Meilisearch na Fase 2/3).

## ADR-006 — Autenticação JWT com refresh token rotation
**Status:** Aceito
**Contexto:** Backend stateless precisa de auth escalável; proteção contra XSS e roubo de token.
**Decisão:** Access token JWT curto (15 min) no header `Authorization`; refresh token (7 dias) em cookie `httpOnly + secure + sameSite`, com **rotação** a cada uso e revogação persistida. `bcrypt` (custo ≥ 12) para senhas.
**Consequências:** (+) Stateless, resistente a XSS no refresh, tokens roubados expiram rápido. (−) Exige store de revogação e cuidado com CORS/credentials. Documentado na ARCHITECTURE §8.

## ADR-007 — Isolamento de dados por aplicação agora, RLS depois
**Status:** Aceito
**Contexto:** Produto nasce single-user mas vira multi-tenant na Fase 4. Vazamento entre usuários é risco crítico.
**Decisão:** Toda tabela de usuário tem `userId`; todo acesso passa por repository com escopo obrigatório por `userId` (impossível esquecer o filtro). Postgres **Row-Level Security** será adicionado como defesa em profundidade na Fase 4, não como única barreira.
**Consequências:** (+) Isolamento correto desde o dia 1, sem reescrita futura. (−) Disciplina de não criar queries fora do repository — reforçada por revisão e testes de isolamento.

## ADR-008 — ts-fsrs para repetição espaçada
**Status:** Aceito
**Contexto:** Implementar FSRS/SM-2 do zero é fonte de bugs sutis de agendamento que corroem a confiança no produto.
**Decisão:** Usar a biblioteca open-source **ts-fsrs** (algoritmo FSRS moderno, superior ao SM-2). O estado do card é persistido em `SpacedRepetitionProgress`.
**Consequências:** (+) Algoritmo validado pela comunidade, menos risco. (−) Dependência externa — mitigada por ser pequena, tipada e testável.

## ADR-009 — Camada de IA provider-agnostic (build adiado)
**Status:** Aceito
**Contexto:** A IA é diferencial da Fase 3, mas o lock-in em um provedor é risco. Construir agora seria prematuro.
**Decisão:** Definir a interface `AIService` (adapters para provedores de LLM) já no MVP como costura; **não** implementar até a Fase 3. Provedor e modelo a definir na Fase 3. Respostas frequentes serão cacheadas no Redis para controlar custo.
**Consequências:** (+) Sem lock-in, troca de provedor trivial. (−) Nenhuma no MVP (apenas a interface existe).

## ADR-010 — Ambiente de desenvolvimento via Docker Compose
**Status:** Aceito
**Contexto:** Reprodutibilidade de Postgres + Redis entre máquinas e CI; ambiente Windows do desenvolvedor.
**Decisão:** `infra/docker-compose.yml` provê Postgres 16 e Redis. Scripts npm padronizam subida/derrubada. CI usa containers efêmeros equivalentes.
**Consequências:** (+) “Funciona na minha máquina” eliminado, paridade dev/CI. (−) Requer Docker instalado localmente. Aceitável e padrão de mercado.

## ADR-011 — Stack de testes: Vitest + inject/Supertest, Playwright depois
**Status:** Aceito
**Contexto:** A especificação define cobertura mínima de 70% em unidades críticas; E2E é débito aceitável até a Fase 2.
**Decisão:** **Vitest** para unitário/integração (rápido, nativo a TS/ESM); testes de API via `fastify.inject()`/Supertest; **Playwright** para E2E a partir da Fase 2. Foco de cobertura: FSRS, auth, ownership, correção de respostas.
**Consequências:** (+) Feedback rápido, foco no que é crítico. (−) Ausência de E2E no MVP é risco consciente (ver ROADMAP/§débitos).

## ADR-012 — Instalação do pnpm via npm global (corepack bloqueado)
**Status:** Aceito
**Contexto:** O padrão preferido seria `corepack` (vem com Node 20, pina a versão). Porém `corepack enable` falhou com `EPERM` ao escrever em `C:\Program Files\nodejs` (requer admin) no ambiente do desenvolvedor.
**Decisão:** Instalar o pnpm no prefixo global do npm do usuário (`npm install -g pnpm@9.15.0`), que é gravável sem privilégios. A versão permanece pinada via `packageManager` no `package.json` e no CI (`pnpm/action-setup`).
**Consequências:** (+) Sem necessidade de admin, versão controlada. (−) O diretório `%APPDATA%\npm` precisa estar no PATH (documentado no README). Em uma máquina com admin, `corepack enable` pode ser adotado depois sem impacto.

## ADR-013 — Tailwind CSS v3 (pin) em vez de v4
**Status:** Aceito
**Contexto:** O Tailwind v4 mudou o modelo de configuração (CSS-first, `@tailwindcss/postcss`). O ecossistema (shadcn/ui, exemplos, conhecimento de IA) ainda é mais maduro e estável no v3.
**Decisão:** Fixar `tailwindcss@^3` com `tailwind.config.ts` e PostCSS clássicos.
**Consequências:** (+) Setup consagrado, máxima compatibilidade com shadcn/ui. (−) Migração ao v4 será um esforço futuro pequeno e isolado quando fizer sentido.

## ADR-014 — Pacotes internos shipam TS source (JIT) + tsup empacota no build da API
**Status:** Aceito
**Contexto:** `@tarso/shared`, `@tarso/db` e `@tarso/config` são consumidos por api e web. Compilar cada pacote a um passo intermediário adiciona complexidade desnecessária para um time solo.
**Decisão:** Pacotes internos exportam o TS source diretamente (padrão Turborepo "Just-in-Time"). O Next transpila via `transpilePackages`; a API usa `tsx` (dev) e, no build, o `tsup` empacota os pacotes internos no bundle (`noExternal`), mantendo `@prisma/client` externo (engine nativo).
**Consequências:** (+) Zero build intermediário, refactors atômicos, DX simples. (−) Consumidores precisam transpilar os pacotes internos — já configurado.

## ADR-015 — Lint desacoplado do `next build`
**Status:** Aceito
**Contexto:** O `next build` roda ESLint por padrão e espera `eslint-config-next`, conflitando com a config flat compartilhada do monorepo.
**Decisão:** `eslint.ignoreDuringBuilds: true` no `next.config`. O lint é uma etapa dedicada do pipeline (`turbo lint` / CI), aplicada uniformemente a todos os pacotes.
**Consequências:** (+) Uma única fonte de regras de lint, build mais rápido. (−) Nenhuma — a cobertura de lint é mantida pelo pipeline.

## ADR-016 — `@types/node` por pacote
**Status:** Aceito
**Contexto:** O `tsconfig.base` usa `lib: ES2022` sem DOM/Node globais, para não vazar tipos de Node em código de browser (web) nem de DOM em código de servidor.
**Decisão:** Adicionar `@types/node` apenas aos pacotes que usam globais do Node (`@tarso/api`, `@tarso/db`). `@tarso/shared` permanece agnóstico; `@tarso/web` traz seus próprios tipos.
**Consequências:** (+) Tipagem precisa por ambiente. (−) Pequena duplicação de devDependency — aceitável e deduplicada pelo pnpm.

---

## ADR-017 — Convenções do schema de domínio
**Status:** Aceito
**Contexto:** Padronizar IDs, timestamps, exclusão e extensibilidade antes de modelar 16 entidades evita inconsistência e migrações disruptivas futuras.
**Decisão:**
- **IDs** `String @default(cuid(2))` — curtos, URL-safe, sem coordenação central.
- **Timestamps** `createdAt`/`updatedAt` em todas as entidades.
- **Soft delete** (`deletedAt`) em entidades de propriedade do usuário (User, Deck, Flashcard); hard delete com `onDelete` apropriado nas demais.
- **`metadata Json?`** em Question como válvula de escape para extensões sem migração.
- **Ownership** via `userId` em toda entidade de usuário (ADR-007).
- **`Question.externalId @unique`** para idempotência de seed e importação em lote (M3).
- **Pensar à frente:** campos FSRS (`stability`, `difficulty`, `due`, `reps`, `lapses`, ...) e o modelo `RefreshToken` já modelados para M7 e M2 não exigirem churn de schema.
**Consequências:** (+) Consistência, M2/M7 sem alteração de schema, importação idempotente. (−) `cuid(2)` não é ordenável no tempo como `uuidv7` — resolvido ordenando por `createdAt` quando necessário.

---

### Decisões em aberto (a resolver antes do milestone correspondente)
| Tema | Decisão pendente | Resolver até |
|---|---|---|
| Hospedagem definitiva | Railway vs Render vs Fly.io | M9 (deploy) |
| Banco gerenciado | Supabase vs Neon | M9 |
| Storage de imagens de questões | Cloudflare R2 vs S3 | M3 (admin/upload) |
| Provedor de e-mail | Resend vs SES | Fase 2 |
