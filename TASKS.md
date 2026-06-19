# TASKS — TarsoConcursosDF (Backlog)

> Backlog acionável, derivado do [`ROADMAP.md`](./ROADMAP.md).
> Detalhamento fino apenas para o milestone corrente; milestones futuros ficam como épicos até serem ativados.

- **Última atualização:** 2026-06-19
- **Milestone corrente:** **M1 — Modelo de Domínio & Banco**
- **Status:** ⬜ Pendente · 🟡 Em andamento · ✅ Concluído · 🔍 Em revisão · ⏸️ Bloqueado (externo)
- **ID:** `T-<milestone>-<n>`

---

## 🎯 Milestone Corrente — M1: Modelo de Domínio & Banco

> Boa parte do M1 (modelagem do schema, seed, repositórios, schemas Zod) **não depende de Docker** e pode ser executada já. Apenas *aplicar* a migration e rodar o seed exigem o banco no ar (Docker — bloqueio externo, ver rodapé).

| ID | Tarefa | Prioridade | Estimativa | Dependências | Status |
|---|---|---|---|---|---|
| T-M1-01 | Definir convenções do schema (ID `cuid2`, timestamps, soft delete, `metadata JSONB`, naming) + ADR | Crítica | S | — | ⬜ |
| T-M1-02 | Enums de domínio (TipoQuestao, Dificuldade, EstadoSRS, TipoErro, StatusQuestao, …) | Alta | S | T-M1-01 | ⬜ |
| T-M1-03 | Modelar catálogo: ExamBoard, Contest, Position, Subject, Topic (hierárquico), CurriculumWeight | Crítica | M | T-M1-01 | ⬜ |
| T-M1-04 | Modelar conteúdo: Question, Option + índices de filtro (banca, ano, disciplina, assunto, dificuldade) | Crítica | M | T-M1-03 | ⬜ |
| T-M1-05 | Modelar usuário/progresso: User, Answer, Deck, Flashcard, SpacedRepetitionProgress, StudyPlan, StudySession, MockExam | Crítica | L | T-M1-04 | ⬜ |
| T-M1-06 | Padrão Repository base com escopo obrigatório por `userId` (ADR-007) | Crítica | M | T-M1-05 | ⬜ |
| T-M1-07 | Expandir `@tarso/shared` com schemas Zod (DTOs) espelhando o domínio | Alta | M | T-M1-05 | ⬜ |
| T-M1-08 | Script de seed: bancas, disciplinas, assuntos e cargos reais do DF + questões de amostra | Crítica | M | T-M1-05 | ⬜ |
| T-M1-09 | Aplicar primeira migration (`prisma migrate dev`) | Crítica | S | T-M1-05, **Docker** | ⏸️ |
| T-M1-10 | Executar e validar o seed no banco | Alta | S | T-M1-08, T-M1-09 | ⏸️ |

**Definição de Pronto (M1):** `prisma migrate` aplica o schema do zero; `pnpm db:seed` popula dados navegáveis; tipos do Prisma e schemas Zod de `@tarso/shared` consistentes; repositórios base com ownership testados.

---

## ✅ Concluído

### M0 — Fundação Técnica & DevOps (2026-06-19)
Monorepo executável, padronizado e validado (typecheck ✅ · lint ✅ · test ✅ · build ✅; API ao vivo respondendo `/health`, `/ready`, `/docs`).

| ID | Tarefa | Status |
|---|---|---|
| T-M0-01 | Monorepo (pnpm-workspace, turbo.json, package.json raiz, .gitignore, .nvmrc, .editorconfig) | ✅ |
| T-M0-02 | `@tarso/config`: tsconfig base, ESLint flat config, Prettier compartilhados | ✅ |
| T-M0-03 | `infra/docker-compose.yml`: PostgreSQL 16 + Redis 7 + healthchecks | ✅ (arquivo pronto; execução requer Docker) |
| T-M0-04 | `lib/config` (api): env validado por Zod (fail-fast) + `.env.example` | ✅ |
| T-M0-05 | `@tarso/api`: bootstrap Fastify + pino + estrutura modules/plugins/lib | ✅ |
| T-M0-06 | Healthchecks `GET /health` e `GET /ready` (checa Postgres) | ✅ (verificado ao vivo) |
| T-M0-07 | Plugins base: helmet, cors, rate-limit, sensible, swagger (OpenAPI/Zod) | ✅ |
| T-M0-08 | `@tarso/db`: Prisma inicializado (datasource, generator, client singleton) | ✅ |
| T-M0-09 | `@tarso/shared`: pacote de contratos Zod + exports | ✅ |
| T-M0-10 | `@tarso/web`: Next.js (App Router) + Tailwind + estrutura de rotas | ✅ |
| T-M0-11 | Web: cliente de API tipado + TanStack Query provider + Zustand base | ✅ |
| T-M0-12 | Scripts raiz (`dev`, `build`, `lint`, `typecheck`, `test`, `db:*`, `infra:*`) via Turborepo | ✅ |
| T-M0-13 | CI GitHub Actions (install → generate → lint → typecheck → test → build) | ✅ (arquivo pronto; ativa ao conectar remoto) |
| T-M0-14 | Vitest em api e web + smoke tests (health + utils) | ✅ |
| T-M0-15 | `README.md` raiz com instruções de execução | ✅ |
| T-DOC-01 | Especificação de produto aprovada (PDF) | ✅ |
| T-DOC-02 | Governança: ARCHITECTURE, DECISIONS, ROADMAP, TASKS | ✅ |

---

## 🗂️ Backlog de Épicos (Blocos A–E)

| ID | Épico | Bloco |
|---|---|---|
| EP-AUTH | Autenticação & RBAC (M2) | A |
| EP-ADMIN | Gestão de conteúdo / admin (M3) | A |
| EP-QBANK | Banco de questões & resolução (M4) | A |
| EP-ERRORS | Caderno de erros (M5) | A |
| EP-CARDS | Flashcards & decks (M6) | A |
| EP-SRS | Revisão espaçada FSRS (M7) | A |
| EP-DASH | Dashboard básico (M8) | A |
| EP-HARDEN | Hardening & deploy (M9) | A |
| EP-SIM | Simulados + por edital (M10–M11) | B |
| EP-PLAN | Planejamento de estudos (M13) | B |
| EP-AI | Plataforma e features de IA (M14–M16) | C |
| EP-SAAS | Multi-tenant, planos, pagamento (M17–M19) | D |
| EP-MOBILE | Mobile, offline, expansão (M20–M22) | E |

---

## ⏸️ Bloqueios externos (dependem de ação humana)

| # | Bloqueio | Impacto | Como destravar |
|---|---|---|---|
| B-01 | **Docker Desktop não instalado** | Impede subir Postgres/Redis locais → aplicar migration (T-M1-09) e seed (T-M1-10) | Instalar Docker Desktop (passos no fim do relatório do M0) |
| B-02 | **Sem repositório GitHub remoto** | CI não executa; sem backup remoto | Criar repo privado e `git remote add` (etapa posterior, conforme diretriz) |
