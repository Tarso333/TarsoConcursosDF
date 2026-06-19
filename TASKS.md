# TASKS — TarsoConcursosDF (Backlog)

> Backlog acionável, derivado do [`ROADMAP.md`](./ROADMAP.md).
> Detalhamento fino apenas para o milestone corrente; milestones futuros ficam como épicos até serem ativados.

- **Última atualização:** 2026-06-19
- **Milestone corrente:** **M1 — Modelo de Domínio & Banco** (code-complete; aplicação ao vivo pendente de Docker)
- **Próximo:** **M2 — Autenticação & Autorização**
- **Status:** ⬜ Pendente · 🟡 Em andamento · ✅ Concluído · 🔍 Em revisão · ⏸️ Bloqueado (externo)

---

## 🎯 Milestone Corrente — M1: Modelo de Domínio & Banco

Schema (16 modelos + 14 enums), DTOs Zod, repositórios com ownership e seed — **escritos e validados offline** (typecheck/lint/test verdes; `prisma validate` OK; migração inicial `0_init` gerada com 21 tabelas). Faltam apenas os passos que exigem banco no ar (Docker).

| ID | Tarefa | Prioridade | Dependências | Status |
|---|---|---|---|---|
| T-M1-01 | Convenções do schema (cuid2, timestamps, soft delete, JSONB, ownership) + ADR-017 | Crítica | — | ✅ |
| T-M1-02 | Enums de domínio (Prisma + espelho Zod em `@tarso/shared`) | Alta | T-M1-01 | ✅ |
| T-M1-03 | Catálogo: ExamBoard, Contest, Position, Subject, Topic (hierárquico), CurriculumWeight | Crítica | T-M1-01 | ✅ |
| T-M1-04 | Conteúdo: Question, Option, QuestionTopic + índices de filtro | Crítica | T-M1-03 | ✅ |
| T-M1-05 | Usuário/progresso: User, RefreshToken, Answer, Deck, Flashcard, SRSProgress, MockExam, StudyPlan/Goal, StudySession | Crítica | T-M1-04 | ✅ |
| T-M1-06 | Padrão Repository com escopo por `userId` + DeckRepository (referência) + testes | Crítica | T-M1-05 | ✅ |
| T-M1-07 | DTOs Zod (`@tarso/shared`): enums, paginação, filtro de questão, auth | Alta | T-M1-05 | ✅ |
| T-M1-08 | Seed (bancas, disciplinas, assuntos, concursos, cargos, pesos, questões) + migração `0_init` | Crítica | T-M1-05 | ✅ |
| T-M1-09 | Aplicar a migration no banco (`pnpm db:migrate`) | Crítica | **Docker** | ⏸️ |
| T-M1-10 | Executar e validar o seed (`pnpm db:seed`) | Alta | T-M1-09 | ⏸️ |

**Definição de Pronto (M1):** migration aplicada do zero + seed populando dados navegáveis. **Pendente apenas de Docker** — assim que ativo: `pnpm infra:up && pnpm db:migrate && pnpm db:seed`.

---

## ⏭️ Próximo Milestone — M2: Autenticação & Autorização (épicos)

| ID | Épico | Prioridade |
|---|---|---|
| T-M2-01 | Hashing de senha (bcryptjs) + serviço de credenciais | Crítica |
| T-M2-02 | JWT access + refresh token rotation (cookie httpOnly) + revogação (tabela já existe) | Crítica |
| T-M2-03 | Rotas: register, login, refresh, logout, me | Crítica |
| T-M2-04 | Middleware de autenticação + RBAC (USER/ADMIN) + injeção de userId nos repositórios | Crítica |
| T-M2-05 | Frontend: páginas de login/cadastro, store de auth, guarda de rotas | Alta |
| T-M2-06 | Testes de integração (register/login/refresh/ownership) — requer Docker | Alta |

---

## ✅ Concluído

### M0 — Fundação Técnica & DevOps (2026-06-19)
Monorepo executável e validado (typecheck/lint/test/build verdes; API ao vivo em `/health`, `/ready`, `/docs`). Commit `ce16c7f`.

### M1 — Modelo de Domínio (offline) (2026-06-19)
Schema completo, DTOs, repositórios e seed validados sem banco; migração `0_init` (21 tabelas) gerada.

| ID | Entregue | Status |
|---|---|---|
| T-DOC-01/02 | Especificação (PDF) + governança (ARCHITECTURE, DECISIONS, ROADMAP, TASKS) | ✅ |
| T-M0-01..15 | Toda a fundação técnica e DevOps | ✅ |
| T-M1-01..08 | Modelagem, DTOs, repositórios e seed | ✅ |

---

## 🗂️ Backlog de Épicos (Blocos A–E)

| ID | Épico | Bloco |
|---|---|---|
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
| B-01 | **Docker Desktop não instalado** | Bloqueia aplicar migration/seed (M1) e a validação ao vivo de **todos** os milestones DB-dependentes (M2+) | `winget install Docker.DockerDesktop` → abrir → `pnpm infra:up` |
| B-02 | **Sem repositório GitHub remoto** | CI não executa; sem backup remoto | `gh repo create ... --source . --push` (etapa posterior) |
