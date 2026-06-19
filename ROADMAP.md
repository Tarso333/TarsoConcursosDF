# ROADMAP — TarsoConcursosDF

> Plano de execução em milestones de engenharia.
> Mapeia as 5 fases de produto da especificação em entregas técnicas verticais.
> Backlog acionável em [`TASKS.md`](./TASKS.md) · Decisões em [`DECISIONS.md`](./DECISIONS.md).

- **Última atualização:** 2026-06-19
- **Status legend:** ⬜ Não iniciado · 🟡 Em andamento · ✅ Concluído · ⏸️ Bloqueado

---

## Mapa de Blocos

| Bloco | Fase de Produto | Milestones | Objetivo |
|---|---|---|---|
| **A — MVP** | Fase 1 | M0 → M9 | Sistema usável diariamente pelo usuário inicial |
| **B — Completude** | Fase 2 | M10 → M13 | Paridade funcional essencial (simulados, planejamento, dashboard pleno) |
| **C — Inteligência** | Fase 3 | M14 → M16 | IA aplicada (flashcards, diagnóstico, padrões, chat) |
| **D — SaaS** | Fase 4 | M17 → M19 | Multi-tenant, planos, pagamento, onboarding |
| **E — Escala** | Fase 5 | M20 → M22 | Mobile, offline, outros estados, comunidade |

---

## BLOCO A — MVP (Fase 1)

> Princípio: após a fundação (M0–M2), cada milestone é uma **fatia vertical** (DB → API → UI) entregável e testável.

### M0 — Fundação Técnica & DevOps ✅ (concluído 2026-06-19)
**Objetivo:** Esqueleto do monorepo executável, padronizado e com CI verde.
**Entregas:** monorepo pnpm+Turborepo; configs TS/ESLint/Prettier compartilhadas; `apps/api` (Fastify) e `apps/web` (Next.js) bootstrapados; `packages/db`, `packages/shared`, `packages/config`; Docker Compose (PG+Redis); validação de env; healthcheck; CI (lint+typecheck+test+build).
**Critérios de conclusão:** `pnpm dev` sobe web+api+infra; `GET /health` responde; CI passa; `pnpm lint && pnpm typecheck` limpos.
**Riscos:** atrito de tooling de monorepo no Windows. **Mitigação:** Docker para serviços, scripts npm padronizados.

### M1 — Modelo de Domínio & Banco 🟡  ← **EM ANDAMENTO** (code-complete; migration/seed pendentes de Docker)
**Objetivo:** Schema Prisma completo e seed realista.
**Entregas:** schema de todas as entidades núcleo; primeira migration; seed (bancas, disciplinas, assuntos, cargos do DF + questões de amostra); base do padrão repository; client Prisma em `packages/db`.
**Critérios:** `prisma migrate` aplica do zero; seed popula dados navegáveis; tipos gerados consumidos por `shared`.
**Riscos:** churn de modelagem. **Mitigação:** modelagem cuidadosa + `metadata JSONB` como escape.
**Dependências:** M0.

### M2 — Autenticação & Autorização ⬜
**Objetivo:** Identidade e controle de acesso definitivos.
**Entregas:** cadastro, login, logout; bcrypt; JWT access + refresh rotation (cookie httpOnly); RBAC (user/admin); middleware de auth + escopo de ownership; telas de login/cadastro/recuperação (fluxo e-mail stub).
**Critérios:** usuário cadastra e autentica; refresh rotaciona; rota protegida nega sem token; admin separado de user.
**Riscos:** bugs sutis de segurança. **Mitigação:** bibliotecas consagradas + testes de auth/ownership.
**Dependências:** M1.

### M3 — Admin / Gestão de Conteúdo ⬜
**Objetivo:** Tornar possível cadastrar o conteúdo que alimenta todo o produto.
**Entregas:** CRUD de questões (com alternativas, explicação, vínculos), bancas, concursos, cargos, disciplinas, assuntos; upload de imagem de questão; importação em lote (formato estruturado); UI de admin.
**Critérios:** admin cadastra uma questão completa e ela aparece no banco de questões; importação em lote funciona.
**Riscos:** modelagem de questão insuficiente para casos reais. **Mitigação:** validar com questões reais do DF cedo.
**Dependências:** M1, M2.

### M4 — Banco de Questões & Resolução ⬜
**Objetivo:** Núcleo de uso diário — resolver questões com filtros.
**Entregas:** listagem paginada com filtros avançados (banca, cargo, ano, disciplina, assunto, dificuldade, status); resolução com feedback imediato; registro de `Answer` (com tempo); favoritar/marcar; estatísticas por questão.
**Critérios:** filtrar por disciplina e resolver 20 questões com feedback e persistência.
**Riscos:** queries lentas por combinação de filtros. **Mitigação:** índices compostos desde M1.
**Dependências:** M3.

### M5 — Caderno de Erros ⬜
**Objetivo:** Diferencial de alto valor imediato.
**Entregas:** registro automático de erros; filtros (disciplina/assunto/tipo de erro/período); classificação manual de tipo de erro; “revisar como simulado”; marcar como compreendido.
**Critérios:** errar uma questão a registra automaticamente; revisão do caderno funciona como mini-quiz.
**Dependências:** M4.

### M6 — Flashcards & Decks ⬜
**Objetivo:** Memorização ativa.
**Entregas:** CRUD de decks e cards; organização por disciplina/assunto; modo de estudo (flip).
**Critérios:** criar deck, adicionar cards e estudar em modo flip.
**Dependências:** M2 (M1 schema).

### M7 — Revisão Espaçada (FSRS) ⬜
**Objetivo:** Motor científico que justifica a plataforma.
**Entregas:** integração `ts-fsrs`; `SpacedRepetitionProgress`; fila diária (pré-computada em Redis); avaliação (Errei/Difícil/Bom/Fácil); integração com flashcards e caderno de erros; estatísticas de retenção.
**Critérios:** card avaliado hoje reaparece na data correta; fila diária reflete o algoritmo.
**Riscos:** agendamento incorreto. **Mitigação:** ts-fsrs + testes determinísticos de intervalo.
**Dependências:** M6, M5.

### M8 — Dashboard Básico ⬜
**Objetivo:** Visibilidade e motivação.
**Entregas:** visão geral (streak, taxa de acerto, questões respondidas, horas); registro de sessão de estudo; gráficos básicos; heatmap de atividade.
**Critérios:** dashboard reflete corretamente a atividade dos últimos 30 dias.
**Dependências:** M4, M5, M7.

### M9 — Hardening & Deploy de Produção ⬜
**Objetivo:** Levar o MVP a produção com segurança e operação saudável.
**Entregas:** cobertura de testes em caminhos críticos (FSRS, auth, ownership, correção); logs estruturados + Sentry; security headers + rate limiting; OpenAPI publicado; pipeline de deploy; banco gerenciado + Redis gerenciado + domínio/HTTPS.
**Critérios:** MVP em produção, com backup automático, monitoramento de erros e CI/CD funcionando.
**Riscos:** custos e configuração de infra. **Mitigação:** começar em plano gerenciado simples (ADR pendente em M9).
**Dependências:** M2–M8.

---

## BLOCO B — Completude (Fase 2)
- **M10 — Simulados** (personalizado, cronometrado, modo oficial, resultado detalhado, histórico)
- **M11 — Simulado por Edital** (pesos por cargo via `CurriculumWeight`)
- **M12 — Dashboard de Desempenho pleno** (radar, evolução, prontidão, relatório semanal)
- **M13 — Planejamento de Estudos** (cronograma, sessões, planejado vs. realizado) + OAuth Google + e-mail (Resend/SES) + Playwright E2E
**Critério de bloco:** montar simulado de 30 questões de um cargo em < 1 min; planejamento operante.

## BLOCO C — Inteligência (Fase 3)
- **M14 — Plataforma de IA** (implementar `AIService`, cache de respostas, guardrails)
- **M15 — IA de Aprendizado** (flashcards automáticos de erros, padrões de erro, explicações alternativas)
- **M16 — IA Adaptativa** (diagnóstico inicial, simulado adaptativo por lacunas, chat de dúvidas)
**Critério de bloco:** flashcard gerado por IA aceito ≥ 70% sem edição; padrões condizem com histórico.

## BLOCO D — SaaS (Fase 4)
- **M17 — Multi-tenant & Planos** (RLS como defesa em profundidade, planos free/premium)
- **M18 — Pagamento & Onboarding** (Stripe/Pagar.me, onboarding guiado, referral)
- **M19 — Operação & LGPD** (admin robusto, política de privacidade, métricas de uso)
**Critério de bloco:** 10 usuários beta sem intervenção manual; pagamento end-to-end.

## BLOCO E — Escala (Fase 5)
- **M20 — Mobile** (React Native compartilhando `shared` + API)
- **M21 — Offline & Performance** (PWA/offline, views materializadas, read replicas)
- **M22 — Expansão & Comunidade** (outros estados, fórum, predição de aprovação, API pública)
**Critério de bloco:** MAU ≥ 500; churn ≤ 5%.

---

## Ordem Ideal de Implementação (resumo)
```
M0 → M1 → M2 → M3 → M4 → M5 → M6 → M7 → M8 → M9   (MVP)
        └────────────── fundação ──────────────┘
                 └── fatias verticais ──┘
→ M10..M13 → M14..M16 → M17..M19 → M20..M22
```

## Débitos Técnicos Conscientes (MVP)
| Débito | Resolver até |
|---|---|
| Sem E2E (Playwright) | Fase 2 (M13) |
| Observabilidade parcial | Fase 2 |
| Busca via FTS do Postgres (sem Meilisearch) | Fase 2/3 |
| IA apenas como interface (sem build) | Fase 3 (M14) |
| Rate limiting simples | Fase 3 |
