from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak, KeepTogether
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from datetime import date

OUTPUT = r"C:\Users\tr8500254es\Documents\TarsoConcursosDF\TarsoConcursosDF_Especificacao.pdf"

doc = SimpleDocTemplate(
    OUTPUT,
    pagesize=A4,
    leftMargin=2.5*cm, rightMargin=2.5*cm,
    topMargin=2.5*cm, bottomMargin=2.5*cm,
    title="TarsoConcursosDF — Especificação de Produto",
    author="Claude Code / Anthropic",
    subject="Documento de Descoberta, Arquitetura e Especificação Funcional"
)

W, H = A4
styles = getSampleStyleSheet()

# ── Custom styles ──────────────────────────────────────────────────────────
DARK   = colors.HexColor("#1a1a2e")
ACCENT = colors.HexColor("#4361ee")
LIGHT  = colors.HexColor("#f8f9fa")
BORDER = colors.HexColor("#dee2e6")
ERR    = colors.HexColor("#e63946")
WARN   = colors.HexColor("#f4a261")

def S(name, **kw):
    base = styles[kw.pop("base", "Normal")]
    return ParagraphStyle(name, parent=base, **kw)

sTitle    = S("sTitle",    base="Title",    fontSize=26, leading=32, textColor=DARK,   spaceAfter=6)
sSubtitle = S("sSubtitle", base="Normal",   fontSize=12, leading=16, textColor=ACCENT, spaceAfter=20, alignment=TA_CENTER)
sH1       = S("sH1",       base="Heading1", fontSize=16, leading=20, textColor=ACCENT, spaceBefore=18, spaceAfter=6)
sH2       = S("sH2",       base="Heading2", fontSize=13, leading=17, textColor=DARK,   spaceBefore=14, spaceAfter=4)
sH3       = S("sH3",       base="Heading3", fontSize=11, leading=15, textColor=DARK,   spaceBefore=10, spaceAfter=3, fontName="Helvetica-Bold")
sBody     = S("sBody",     base="Normal",   fontSize=9.5, leading=14, textColor=colors.HexColor("#333333"), spaceAfter=6, alignment=TA_JUSTIFY)
sBullet   = S("sBullet",   base="Normal",   fontSize=9.5, leading=14, textColor=colors.HexColor("#333333"), spaceAfter=3, leftIndent=14, bulletIndent=0)
sCode     = S("sCode",     base="Code",     fontSize=8,   leading=12, fontName="Courier", backColor=LIGHT, leftIndent=12, rightIndent=12, spaceBefore=4, spaceAfter=8)
sCaption  = S("sCaption",  base="Normal",   fontSize=8,   leading=11, textColor=colors.grey, alignment=TA_CENTER, spaceAfter=10)
sQuote    = S("sQuote",    base="Normal",   fontSize=10,  leading=14, textColor=colors.HexColor("#555555"), leftIndent=20, rightIndent=20, spaceBefore=8, spaceAfter=8, fontName="Helvetica-Oblique")

def hr():
    return HRFlowable(width="100%", thickness=0.5, color=BORDER, spaceAfter=8, spaceBefore=4)

def h1(t): return Paragraph(t, sH1)
def h2(t): return Paragraph(t, sH2)
def h3(t): return Paragraph(t, sH3)
def p(t):  return Paragraph(t, sBody)
def q(t):  return Paragraph(t, sQuote)
def sp(n=8): return Spacer(1, n)
def bullet(items):
    return [Paragraph(f"• {i}", sBullet) for i in items]
def code(t):
    return Paragraph(t.replace("\n","<br/>").replace(" ","&nbsp;"), sCode)

def tbl(data, col_widths=None, header=True):
    style = [
        ("BACKGROUND", (0,0), (-1,0), ACCENT if header else LIGHT),
        ("TEXTCOLOR",  (0,0), (-1,0), colors.white if header else DARK),
        ("FONTNAME",   (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTSIZE",   (0,0), (-1,-1), 8.5),
        ("LEADING",    (0,0), (-1,-1), 12),
        ("GRID",       (0,0), (-1,-1), 0.4, BORDER),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, LIGHT]),
        ("VALIGN",     (0,0), (-1,-1), "TOP"),
        ("LEFTPADDING",(0,0), (-1,-1), 6),
        ("RIGHTPADDING",(0,0),(-1,-1), 6),
        ("TOPPADDING", (0,0), (-1,-1), 4),
        ("BOTTOMPADDING",(0,0),(-1,-1), 4),
    ]
    rows = []
    for row in data:
        rows.append([Paragraph(str(c), ParagraphStyle("tc", parent=sBody, fontSize=8.5, leading=12, spaceAfter=0)) for c in row])
    t = Table(rows, colWidths=col_widths, repeatRows=1 if header else 0)
    t.setStyle(TableStyle(style))
    return t

# ═══════════════════════════════════════════════════════════════════════════
story = []

# ── Capa ──────────────────────────────────────────────────────────────────
story.append(Spacer(1, 3*cm))
story.append(Paragraph("TarsoConcursosDF", sTitle))
story.append(Paragraph("Documento de Especificação de Produto", sSubtitle))
story.append(Paragraph("Descoberta · Arquitetura · Especificação Funcional", sSubtitle))
story.append(Spacer(1, 0.5*cm))
story.append(HRFlowable(width="100%", thickness=2, color=ACCENT))
story.append(Spacer(1, 0.5*cm))
story.append(Paragraph(f"Versão 1.0 &nbsp;|&nbsp; {date.today().strftime('%d/%m/%Y')}", sCaption))
story.append(Paragraph("Produzido por: Claude Code / Anthropic — Time de Produto e Arquitetura", sCaption))
story.append(PageBreak())

# ═══════════════════════════════════════════════════════════════════════════
# ETAPA 1
# ═══════════════════════════════════════════════════════════════════════════
story.append(h1("ETAPA 1 — DESCOBERTA DO PRODUTO"))
story.append(hr())

story.append(h2("1.1 Proposta de Valor"))
story.append(q('"A única plataforma de estudos construída especificamente para quem presta concursos no Distrito Federal — combinando metodologia comprovada de aprendizado com inteligência artificial para maximizar aprovação no menor tempo possível."'))
story.append(p("O TarsoConcursosDF resolve um problema estrutural: plataformas genéricas como QConcursos, Gran Cursos e Estratégia oferecem enormes volumes de questões, mas carecem de especialização geográfica, personalização real e convergência de ferramentas dentro de um único ambiente coeso. O produto não compete em volume de questões — compete em <b>inteligência do aprendizado</b>."))

story.append(h2("1.2 Público-Alvo"))
story.append(tbl([
    ["Segmento","Perfil","Dor Principal"],
    ["Primário","Candidatos ativos a concursos do DF (PCDF, PMDF, CBMDF, TJDFT, GDF, CEB, Metrô-DF)","Falta de foco específico no DF, dispersão de ferramentas"],
    ["Secundário","Candidatos que já prestaram concursos federais e migraram para o DF","Curva de adaptação ao contexto local"],
    ["Terciário","Cursinheiros e estudantes pré-concurso no DF","Orientação sobre por onde começar"],
], col_widths=[3*cm, 8*cm, 6.5*cm]))
story.append(sp())
story.append(p("<b>Dor latente crítica:</b> O candidato médio usa 4 a 6 ferramentas diferentes (caderno físico, PDF, app de flashcard, planilha de controle, plataforma de questões, cronograma) sem integração entre elas. Isso gera perda de tempo, falta de visibilidade do progresso real e desestímulo."))

story.append(h2("1.3 Principais Problemas que o Sistema Resolve"))
story += bullet([
    "Dispersão de ferramentas — tudo em uma plataforma integrada",
    "Falta de personalização — estudo genérico sem diagnóstico de lacunas reais",
    "Ausência de foco regional — bancas do DF têm padrões, estilos e tópicos específicos",
    "Revisão ineficiente — estudo linear sem espaçamento baseado em ciência",
    "Falta de visibilidade — candidato não sabe exatamente onde está e o que falta",
    "Baixa retenção — sem flashcards, sem revisão ativa, conteúdo esquecido rapidamente",
    "Planejamento desconexo — cronograma não adaptativo à realidade do candidato",
])

story.append(h2("1.4 Diferenciais Competitivos"))
story.append(tbl([
    ["Diferencial","Justificativa"],
    ["Especialização em bancas do DF","Filtros, padrões e análise de histórico específicos para PCDF, TJDFT, GDF etc."],
    ["IA adaptativa de aprendizado","Identificação de lacunas, geração de simulados personalizados, flashcards automáticos"],
    ["Revisão espaçada integrada","Algoritmo SM-2/FSRS nativo, não como app separado"],
    ["Caderno de erros inteligente","Não apenas lista erros — classifica padrões, sugere reforço e reagenda revisão"],
    ["Dashboard real de desempenho","Curva de evolução, predição de prontidão, comparativo por banca"],
    ["Planejamento adaptativo","Cronograma que se ajusta ao ritmo real do candidato"],
], col_widths=[6*cm, 11.5*cm]))

story.append(h2("1.5 Possíveis Limitações"))
story.append(tbl([
    ["Limitação","Risco","Mitigação"],
    ["Base de questões inicial pequena","Baixo engajamento","Curadoria manual inicial + importação gradual"],
    ["IA dependente de volume de dados","Recomendações fracas no início","Regras heurísticas como fallback antes de ML"],
    ["Uso pessoal inicial","Sem network effect","Arquitetura multi-tenant desde o início"],
    ["Manutenção de edital atualizado","Esforço manual elevado","Módulo de gestão de bancas simplificado"],
    ["Competição com players consolidados","Dificuldade de aquisição","Especialização extrema como vantagem de nicho"],
], col_widths=[5*cm, 5*cm, 7.5*cm]))

story.append(h2("1.6 Estratégia de Evolução do Produto"))
story.append(code("Fase pessoal  →  Plataforma pública beta  →  SaaS freemium  →  Expansão para outros estados"))
story.append(p("<b>Princípio arquitetural:</b> construir como se fosse multi-tenant desde o dia um — mesmo que o primeiro usuário seja o próprio criador. Isso evita reescrita dispendiosa futura."))

story.append(PageBreak())

# ═══════════════════════════════════════════════════════════════════════════
# ETAPA 2
# ═══════════════════════════════════════════════════════════════════════════
story.append(h1("ETAPA 2 — LEVANTAMENTO DE REQUISITOS"))
story.append(hr())

story.append(h2("2.1 Requisitos Funcionais por Módulo"))

modulos = [
    ("Módulo 1 — Autenticação e Perfil", [
        "RF01 — Cadastro de usuário com e-mail e senha",
        "RF02 — Login com e-mail/senha e OAuth (Google)",
        "RF03 — Recuperação de senha por e-mail",
        "RF04 — Perfil: nome, foto, concursos-alvo, horas disponíveis por dia",
        "RF05 — Configuração de metas de estudo (por matéria, período, concurso)",
        "RF06 — Histórico de atividade do usuário",
    ]),
    ("Módulo 2 — Banco de Questões", [
        "RF07 — Cadastro de questão com: enunciado, alternativas, gabarito, explicação, banca, cargo, ano, disciplina, assunto, subtópico",
        "RF08 — Filtros avançados: banca, cargo, ano, disciplina, assunto, dificuldade, status do usuário",
        "RF09 — Resolução individual de questão com feedback imediato",
        "RF10 — Marcação de questões como favorita, dúvida, ignorar",
        "RF11 — Comentários pessoais por questão",
        "RF12 — Visualização do gabarito e explicação após resposta",
        "RF13 — Estatísticas por questão (taxa de acerto geral, taxa de acerto do usuário)",
        "RF14 — Importação de questões (formato estruturado)",
        "RF15 — Marcação de questões anuladas ou com gabarito alterado",
    ]),
    ("Módulo 3 — Simulados", [
        "RF16 — Criação de simulado personalizado (filtros livres)",
        "RF17 — Simulado por edital (baseado em peso de disciplinas)",
        "RF18 — Simulado cronometrado com tempo configurável",
        "RF19 — Simulado com modo oficial (sem feedback durante a prova)",
        "RF20 — Resultado detalhado pós-simulado: acertos por disciplina, tempo médio, comparativo anterior",
        "RF21 — Revisão do simulado questão a questão após conclusão",
        "RF22 — Histórico completo de simulados realizados",
        "RF23 — Simulado gerado por IA com base nas maiores lacunas do candidato",
    ]),
    ("Módulo 4 — Caderno de Erros", [
        "RF24 — Registro automático de toda questão respondida incorretamente",
        "RF25 — Classificação dos erros por: disciplina, assunto, tipo de erro (distração, desconhecimento, interpretação)",
        "RF26 — Revisão do caderno de erros como mini-simulado",
        "RF27 — Padrões de erro identificados por IA",
        "RF28 — Marcação de erro como 'revisado e compreendido'",
        "RF29 — Reagendamento automático de revisão dos erros",
    ]),
    ("Módulo 5 — Revisão Espaçada", [
        "RF30 — Algoritmo de repetição espaçada (FSRS como padrão)",
        "RF31 — Fila diária de revisão baseada no algoritmo",
        "RF32 — Avaliação de qualidade da revisão (0 a 5)",
        "RF33 — Estatísticas de retenção: cards em aprendizado, revisão, consolidados",
        "RF34 — Integração automática com caderno de erros e flashcards",
        "RF35 — Notificação de fila pendente (push/e-mail)",
    ]),
    ("Módulo 6 — Flashcards", [
        "RF36 — Criação manual de flashcard (frente/verso, com formatação básica)",
        "RF37 — Geração automática de flashcard por IA a partir de questões erradas",
        "RF38 — Geração de flashcard a partir de texto colado pelo usuário",
        "RF39 — Organização em decks por disciplina/assunto",
        "RF40 — Modo de estudo de flashcard (flip card)",
        "RF41 — Integração com sistema de revisão espaçada",
        "RF42 — Importação/exportação de decks (formato Anki compatível)",
    ]),
    ("Módulo 7 — Planejamento de Estudos", [
        "RF43 — Cadastro de edital com distribuição de pesos por disciplina",
        "RF44 — Configuração de disponibilidade semanal de horas por dia",
        "RF45 — Geração automática de cronograma baseado no edital e disponibilidade",
        "RF46 — Registro diário de horas estudadas por disciplina",
        "RF47 — Comparativo entre planejado vs. realizado",
        "RF48 — Ajuste automático do cronograma com base no progresso real",
        "RF49 — Alertas de disciplinas negligenciadas",
        "RF50 — Contador de dias até o concurso",
    ]),
    ("Módulo 8 — Dashboard de Desempenho", [
        "RF51 — Visão geral: horas estudadas, questões respondidas, taxa de acerto geral, streak de dias",
        "RF52 — Desempenho por disciplina: taxa de acerto, evolução histórica, questões pendentes",
        "RF53 — Heatmap de atividade (similar ao GitHub)",
        "RF54 — Gráfico de evolução de desempenho ao longo do tempo",
        "RF55 — Radar de disciplinas (pontos fortes e fracos)",
        "RF56 — Estimativa de prontidão por concurso",
        "RF57 — Relatório semanal de progresso",
    ]),
    ("Módulo 9 — Inteligência Artificial", [
        "RF58 — Diagnóstico inicial de conhecimento (quiz de posicionamento)",
        "RF59 — Recomendação diária de estudo baseada em lacunas e agenda",
        "RF60 — Geração de explicações alternativas para questões",
        "RF61 — Geração automática de flashcards",
        "RF62 — Identificação de padrões de erro",
        "RF63 — Predição de aprovação baseada em curva de evolução",
        "RF64 — Chat de dúvidas com IA contextualizada ao conteúdo do concurso",
        "RF65 — Geração de simulados personalizados por lacunas",
    ]),
    ("Módulo 10 — Gestão de Conteúdo (Admin)", [
        "RF66 — Painel de cadastro e edição de questões",
        "RF67 — Gestão de bancas, cargos, disciplinas e assuntos",
        "RF68 — Importação em lote de questões",
        "RF69 — Moderação de erros reportados pelos usuários",
        "RF70 — Gestão de editais cadastrados",
    ]),
]

for titulo, rfs in modulos:
    story.append(KeepTogether([h3(titulo)] + bullet(rfs) + [sp(4)]))

story.append(h2("2.2 Requisitos Não Funcionais"))
story.append(tbl([
    ["Categoria","Requisito","Critério de Aceitação"],
    ["Segurança","Autenticação com JWT + refresh token","Tokens com expiração, rotação automática"],
    ["Segurança","Senhas com hash bcrypt (custo ≥ 12)","Nunca armazenar senha em texto plano"],
    ["Segurança","Rate limiting em endpoints críticos","Máx. 10 tentativas de login por IP/5 min"],
    ["Segurança","HTTPS obrigatório em produção","TLS 1.2+"],
    ["Segurança","Proteção contra XSS, CSRF, SQL Injection","Headers de segurança, ORM parametrizado"],
    ["Escalabilidade","Arquitetura stateless no backend","Horizontal scaling sem estado de sessão"],
    ["Escalabilidade","Banco de dados com suporte a read replicas","Separação de leitura/escrita"],
    ["Escalabilidade","Cache para dados frequentes","Redis para sessões e dados quentes"],
    ["Performance","Tempo de resposta < 300ms (p95)","Para endpoints de questões e simulados"],
    ["Performance","Time to Interactive < 3s na web","Core Web Vitals no verde"],
    ["Performance","Paginação em todas as listagens","Cursor-based para feeds de questões"],
    ["Observabilidade","Logs estruturados (JSON)","Com request_id rastreável"],
    ["Observabilidade","Métricas de aplicação","CPU, memória, latência, taxa de erro"],
    ["Observabilidade","Health checks nos endpoints","/health e /ready expostos"],
    ["Manutenibilidade","Migrations versionadas","Rollback sem perda de dados"],
    ["Manutenibilidade","Testes automatizados","Cobertura mínima de 70% em unidades críticas"],
    ["Manutenibilidade","API documentada","OpenAPI/Swagger atualizado"],
    ["UX","Design responsivo (mobile-first)","Funcional em telas a partir de 360px"],
    ["UX","Modo offline parcial","Fila de revisão espaçada disponível offline"],
    ["UX","Acessibilidade WCAG 2.1 AA","Contraste, navegação por teclado"],
], col_widths=[3.8*cm, 6.5*cm, 7.2*cm]))

story.append(PageBreak())

# ═══════════════════════════════════════════════════════════════════════════
# ETAPA 3
# ═══════════════════════════════════════════════════════════════════════════
story.append(h1("ETAPA 3 — MODELAGEM DO NEGÓCIO"))
story.append(hr())
story.append(p("Modelagem conceitual completa das entidades do domínio. Sem SQL — foco em objetivo, atributos e relacionamentos."))

entidades = [
    ("Usuário (User)", "Representa o candidato que utiliza a plataforma.", [
        ("id","Identificador único"),("nome","Nome completo"),("email","E-mail único"),
        ("senha_hash","Hash da senha"),("avatar_url","URL da foto de perfil"),
        ("concursos_alvo","Lista de concursos-alvo"),("horas_diarias_meta","Meta diária de horas"),
        ("created_at","Data de cadastro"),("ultimo_acesso","Timestamp do último acesso"),
        ("plano","Tipo de plano (free, premium)"),
    ], "1:N com Sessão de Estudo, Resposta, Flashcard, Simulado, Planejamento"),

    ("Banca (ExamBoard)", "Representa a organizadora do concurso (CESPE, FCC, IADES, QUADRIX, FUNRIO etc.)", [
        ("id","Identificador único"),("nome","Nome da banca"),("sigla","Sigla (ex: CESPE)"),
        ("caracteristicas","Texto descritivo do estilo da banca"),("ativa","Flag de banca ativa"),
    ], "1:N com Edital, Questão"),

    ("Concurso (Contest)", "Representa um concurso público específico.", [
        ("id","Identificador único"),("nome","Nome do concurso"),("orgao","Órgão (PCDF, TJDFT, GDF, PMDF, CBMDF)"),
        ("banca_id","Banca responsável"),("ano","Ano de realização"),("status","aberto / encerrado / em_andamento"),
        ("data_prova","Data da prova"),("vagas","Número de vagas"),("edital_url","Link do edital oficial"),
    ], "N:M com Cargo, 1:N com Questão, N:M com Disciplina (via Edital)"),

    ("Cargo (Position)", "Representa o cargo específico dentro de um concurso.", [
        ("id","Identificador único"),("concurso_id","Concurso ao qual pertence"),
        ("nome","Nome do cargo"),("nivel","Nível de escolaridade exigido"),("remuneracao","Remuneração inicial"),
    ], "N:M com Disciplina (via PesoEdital), 1:N com Questão"),

    ("Disciplina (Subject)", "Representa a matéria de estudo (Direito Constitucional, Português, Raciocínio Lógico).", [
        ("id","Identificador único"),("nome","Nome da disciplina"),
        ("categoria","Categoria (Jurídica, Exatas, Humanidades, Específica)"),("cor","Cor de identificação visual"),
    ], "1:N com Assunto, N:M com Cargo (via PesoEdital)"),

    ("Assunto (Topic)", "Subdivide a disciplina em tópicos específicos.", [
        ("id","Identificador único"),("disciplina_id","Disciplina pai"),("nome","Nome do assunto"),
        ("subtopico_de","ID do assunto pai (hierarquia)"),("ordem","Ordem de exibição"),
    ], "N:M com Questão, 1:N com Flashcard"),

    ("Questão (Question)", "Unidade fundamental de conteúdo da plataforma.", [
        ("id","Identificador único"),("enunciado","Texto da questão"),
        ("tipo","multipla_escolha / certo_errado / discursiva"),("dificuldade","facil / medio / dificil"),
        ("banca_id","Banca que elaborou"),("concurso_id","Concurso de origem"),("cargo_id","Cargo de origem"),
        ("ano","Ano da questão"),("gabarito","Alternativa correta"),("explicacao_oficial","Justificativa oficial"),
        ("anulada","Flag de questão anulada"),("status","ativa / anulada / desatualizada"),
    ], "1:N com Alternativa, N:M com Assunto, 1:N com Resposta"),

    ("Alternativa (Option)", "Opções de resposta de uma questão.", [
        ("id","Identificador único"),("questao_id","Questão ao qual pertence"),
        ("letra","A, B, C, D, E"),("texto","Texto da alternativa"),("correta","Flag indicando se é o gabarito"),
    ], "N:1 com Questão"),

    ("Resposta (Answer)", "Registro de cada vez que um usuário responde a uma questão.", [
        ("id","Identificador único"),("usuario_id","Usuário que respondeu"),("questao_id","Questão respondida"),
        ("alternativa_escolhida","Resposta do usuário"),("correta","Boolean"),
        ("tempo_resposta_segundos","Tempo gasto"),("simulado_id","Simulado ao qual pertence (nullable)"),
        ("tipo_erro","distração / desconhecimento / interpretação (nullable)"),("created_at","Timestamp"),
    ], "N:1 com Usuário, N:1 com Questão, N:1 com Simulado"),

    ("Simulado (MockExam)", "Conjunto estruturado de questões para prática em formato de prova.", [
        ("id","Identificador único"),("usuario_id","Usuário que criou"),("nome","Nome do simulado"),
        ("tipo","personalizado / por_edital / ia_adaptativo"),("tempo_limite_minutos","Tempo total configurado"),
        ("status","criado / em_andamento / finalizado"),("total_questoes","Quantidade de questões"),
        ("acertos","Quantidade de acertos"),("tempo_total_segundos","Tempo total utilizado"),
        ("created_at","Data de criação"),("finalizado_at","Data de conclusão"),
    ], "N:1 com Usuário, N:M com Questão"),

    ("Flashcard", "Card de revisão para memorização ativa.", [
        ("id","Identificador único"),("usuario_id","Dono do flashcard"),("deck_id","Deck ao qual pertence"),
        ("frente","Texto da frente"),("verso","Texto do verso"),
        ("origem","manual / ia_questao / ia_texto"),("questao_origem_id","Questão que gerou (se aplicável)"),
        ("created_at","Data de criação"),
    ], "N:1 com Deck, N:1 com ProgressoRevisaoEspacada"),

    ("Deck", "Agrupamento de flashcards por tema.", [
        ("id","Identificador único"),("usuario_id","Dono do deck"),("nome","Nome do deck"),
        ("disciplina_id","Disciplina associada (nullable)"),("assunto_id","Assunto associado (nullable)"),
        ("total_cards","Contador de cards"),("created_at","Data de criação"),
    ], "1:N com Flashcard"),

    ("ProgressoRevisaoEspacada", "Registra o estado atual de cada flashcard no algoritmo FSRS.", [
        ("id","Identificador único"),("flashcard_id","Card referenciado"),("usuario_id","Usuário dono"),
        ("intervalo_dias","Intervalo atual em dias"),("facilidade","Fator de facilidade"),
        ("repeticoes","Número de repetições bem-sucedidas"),("proxima_revisao","Data da próxima revisão"),
        ("ultima_revisao","Data da última revisão"),("estado","novo / aprendendo / revisao / consolidado"),
    ], "N:1 com Flashcard, N:1 com Usuário"),

    ("PesoEdital (CurriculumWeight)", "Registra o peso de cada disciplina em um cargo específico.", [
        ("id","Identificador único"),("cargo_id","Cargo ao qual pertence"),
        ("disciplina_id","Disciplina pesada"),("peso_percentual","Percentual do edital"),
        ("questoes_prova","Número de questões na prova"),
    ], "N:1 com Cargo, N:1 com Disciplina"),

    ("PlanoEstudo (StudyPlan)", "Planejamento estruturado de estudo do candidato.", [
        ("id","Identificador único"),("usuario_id","Usuário dono"),("cargo_id","Cargo alvo"),
        ("data_inicio","Início do plano"),("data_prova","Data da prova"),
        ("horas_semana","Horas semanais disponíveis"),("status","ativo / pausado / concluido"),
    ], "1:N com SessaoEstudo, 1:N com MetaDisciplina"),

    ("SessaoEstudo (StudySession)", "Registro de uma sessão de estudo realizada.", [
        ("id","Identificador único"),("usuario_id","Usuário"),("disciplina_id","Disciplina estudada"),
        ("assunto_id","Assunto estudado (nullable)"),("duracao_minutos","Tempo real de estudo"),
        ("tipo","questoes / revisao / leitura / flashcards"),("data","Data da sessão"),("created_at","Timestamp"),
    ], "N:1 com Usuário, N:1 com PlanoEstudo"),
]

for nome, obj, attrs, rels in entidades:
    block = [h3(nome), p(f"<b>Objetivo:</b> {obj}")]
    rows = [["Atributo","Descrição"]] + [[a, d] for a, d in attrs]
    block.append(tbl(rows, col_widths=[5*cm, 12.5*cm]))
    block.append(p(f"<b>Relacionamentos:</b> {rels}"))
    block.append(sp(6))
    story.append(KeepTogether(block))

story.append(PageBreak())

# ═══════════════════════════════════════════════════════════════════════════
# ETAPA 4
# ═══════════════════════════════════════════════════════════════════════════
story.append(h1("ETAPA 4 — MAPEAMENTO DE FUNCIONALIDADES"))
story.append(hr())
story.append(tbl([
    ["#","Funcionalidade","Prioridade","Complexidade","Dependências"],
    ["1","Autenticação (cadastro, login, recuperação)","Crítica","Baixa","—"],
    ["2","Banco de questões com filtros","Crítica","Média","Questões cadastradas"],
    ["3","Resolução de questão com feedback","Crítica","Baixa","Banco de questões"],
    ["4","Caderno de erros automático","Crítica","Baixa","Resolução de questão"],
    ["5","Dashboard básico (acertos, horas, streak)","Crítica","Média","Respostas, Sessões"],
    ["6","Simulado personalizado","Alta","Média","Banco de questões"],
    ["7","Flashcards manuais + decks","Alta","Média","—"],
    ["8","Revisão espaçada (FSRS)","Alta","Alta","Flashcards"],
    ["9","Planejamento de estudos com edital","Alta","Alta","Bancas, Disciplinas, Cargos"],
    ["10","Registro de sessão de estudo","Alta","Baixa","Plano de estudos"],
    ["11","Perfil e configuração de concurso-alvo","Alta","Baixa","Concursos cadastrados"],
    ["12","Geração de flashcard por IA (questão errada)","Média","Alta","IA integrada, Caderno de erros"],
    ["13","Simulado por edital (pesos)","Média","Alta","PesoEdital, Banco de questões"],
    ["14","Diagnóstico inicial por IA","Média","Alta","IA, Banco de questões"],
    ["15","Padrões de erro por IA","Média","Alta","Volume de respostas"],
    ["16","Relatório semanal de progresso","Média","Média","Dashboard completo"],
    ["17","Radar de disciplinas","Média","Média","Volume de respostas"],
    ["18","Heatmap de atividade","Média","Baixa","Sessões de estudo"],
    ["19","Simulado adaptativo por IA (lacunas)","Média","Muito Alta","IA, Volume de dados"],
    ["20","Chat de dúvidas com IA","Média","Alta","IA integrada"],
    ["21","Predição de aprovação","Baixa","Muito Alta","Volume histórico, IA"],
    ["22","Importação/exportação de decks (Anki)","Baixa","Média","Flashcards"],
    ["23","Notificações push/e-mail","Baixa","Média","Revisão espaçada"],
    ["24","Modo offline (fila de revisão)","Baixa","Muito Alta","PWA/Service Worker"],
    ["25","Painel admin de questões","Crítica","Média","— (operacional)"],
], col_widths=[0.7*cm, 6.3*cm, 2.2*cm, 2.5*cm, 5.8*cm]))

story.append(PageBreak())

# ═══════════════════════════════════════════════════════════════════════════
# ETAPA 5
# ═══════════════════════════════════════════════════════════════════════════
story.append(h1("ETAPA 5 — DEFINIÇÃO DO MVP"))
story.append(hr())
story.append(q("O MVP deve ser utilizável diariamente, não apenas demonstrável. Um sistema que resolve apenas um problema real de forma excelente vale mais do que dez features mediocres."))

story.append(h2("5.1 O Que Entra no MVP"))
story.append(tbl([
    ["Módulo","Funcionalidade","Justificativa"],
    ["Autenticação","Cadastro + login (email/senha)","Gate obrigatório"],
    ["Banco de questões","Cadastro manual + filtros básicos","Núcleo do produto"],
    ["Resolução","Resolução com feedback imediato","Uso diário primário"],
    ["Caderno de erros","Registro automático + revisão","Diferencial imediato de alto valor"],
    ["Flashcards","Criação manual + decks","Alta demanda + complementa estudo"],
    ["Revisão espaçada","Algoritmo FSRS + fila diária","Justifica toda a plataforma"],
    ["Dashboard básico","Taxa de acerto, questões respondidas, streak","Motivação e acompanhamento"],
    ["Admin básico","CRUD de questões e assuntos","Necessidade operacional"],
], col_widths=[4*cm, 6*cm, 7.5*cm]))

story.append(h2("5.2 O Que Fica Fora do MVP"))
story.append(tbl([
    ["Funcionalidade","Motivo de Exclusão"],
    ["IA (geração de flashcards, diagnóstico, chat)","Alto custo de implementação; regras heurísticas substituem no início"],
    ["Simulado por edital (pesos)","Depende de volume de questões suficiente"],
    ["Planejamento com cronograma automático","Complexidade alta; substituível por registro manual"],
    ["Predição de aprovação","Requer volume histórico significativo"],
    ["Modo offline","Alta complexidade de implementação"],
    ["Notificações push","Pode esperar; e-mail básico substitui"],
    ["Relatório semanal automático","Dashboard manual resolve no início"],
    ["OAuth Google","Cadastro email/senha suficiente inicialmente"],
], col_widths=[6*cm, 11.5*cm]))

story.append(h2("5.3 Sequência de Construção Recomendada"))
story += bullet([
    "1. Infraestrutura base (auth, banco de dados, API)",
    "2. Painel admin (cadastrar questões é pré-requisito de tudo)",
    "3. Banco de questões + resolução",
    "4. Caderno de erros",
    "5. Flashcards + decks",
    "6. Revisão espaçada (FSRS)",
    "7. Dashboard básico",
])
story.append(p("<b>Risco identificado:</b> começar pela interface bonita antes de ter conteúdo suficiente. O painel admin e a curadoria de questões devem ser prioridade operacional paralela ao desenvolvimento técnico."))

story.append(PageBreak())

# ═══════════════════════════════════════════════════════════════════════════
# ETAPA 6
# ═══════════════════════════════════════════════════════════════════════════
story.append(h1("ETAPA 6 — UX E NAVEGAÇÃO"))
story.append(hr())

story.append(h2("6.1 Sitemap"))
story.append(code(
    "TarsoConcursosDF\n"
    "│\n"
    "├── Público\n"
    "│   ├── /                    (Landing Page)\n"
    "│   ├── /login\n"
    "│   ├── /cadastro\n"
    "│   └── /recuperar-senha\n"
    "│\n"
    "├── App Autenticado\n"
    "│   ├── /dashboard           (Home — visão geral do dia)\n"
    "│   ├── /questoes\n"
    "│   │   ├── /questoes/resolver/:id\n"
    "│   │   └── /questoes/favoritas\n"
    "│   ├── /simulados\n"
    "│   │   ├── /simulados/novo\n"
    "│   │   ├── /simulados/:id/prova\n"
    "│   │   └── /simulados/:id/resultado\n"
    "│   ├── /caderno-de-erros\n"
    "│   │   └── /caderno-de-erros/revisar\n"
    "│   ├── /flashcards\n"
    "│   │   ├── /flashcards/decks\n"
    "│   │   ├── /flashcards/decks/:id\n"
    "│   │   └── /flashcards/estudar/:deckId\n"
    "│   ├── /revisao             (Fila diária de revisão espaçada)\n"
    "│   ├── /planejamento\n"
    "│   │   ├── /planejamento/cronograma\n"
    "│   │   └── /planejamento/registrar-sessao\n"
    "│   ├── /desempenho\n"
    "│   │   ├── /desempenho/disciplinas\n"
    "│   │   ├── /desempenho/simulados\n"
    "│   │   └── /desempenho/evolucao\n"
    "│   └── /perfil\n"
    "│       ├── /perfil/concursos\n"
    "│       └── /perfil/configuracoes\n"
    "│\n"
    "└── Admin\n"
    "    ├── /admin/questoes\n"
    "    ├── /admin/questoes/nova\n"
    "    ├── /admin/questoes/:id/editar\n"
    "    ├── /admin/bancas\n"
    "    ├── /admin/concursos\n"
    "    ├── /admin/disciplinas\n"
    "    └── /admin/assuntos"
))

story.append(h2("6.2 Jornada do Usuário — Dia Típico de Estudo"))
story.append(code(
    "Abertura do App\n"
    "     |\n"
    "     v\n"
    "Dashboard -> Fila de revisão espaçada pendente? --Sim--> /revisao -> Completar revisão\n"
    "     |\n"
    "     | Não\n"
    "     v\n"
    "Verificar recomendação do dia\n"
    "     |\n"
    "     v\n"
    "Resolver questões filtradas por disciplina fraca\n"
    "     |\n"
    "     v\n"
    "Errou questão -> Caderno de erros registrado automaticamente\n"
    "     |\n"
    "     v\n"
    "Flashcard sugerido? --Sim--> Criar flashcard -> Deck da disciplina\n"
    "     |\n"
    "     v\n"
    "Registrar sessão de estudo (disciplina + tempo)\n"
    "     |\n"
    "     v\n"
    "Dashboard atualizado com progresso do dia"
))

story.append(h2("6.3 Descrição das Telas Principais"))
telas = [
    ("Dashboard (Home)", "Ponto de entrada diário. O usuário deve saber em 5 segundos o que estudar.", [
        "Saudação + data e dias até o concurso-alvo",
        "Card de revisão espaçada (N cards pendentes hoje)",
        "Streak de dias consecutivos",
        "Progresso do dia (questões respondidas, horas estudadas)",
        "Recomendação de disciplina para estudar hoje",
        "Atalhos rápidos: Resolver questões / Revisar erros / Estudar flashcards",
    ]),
    ("Banco de Questões", "Resolver questões com filtros precisos.", [
        "Painel de filtros lateral (banca, concurso, disciplina, assunto, dificuldade, status)",
        "Listagem de questões com preview",
        "Contador de questões filtradas",
        "Botão 'Resolver seleção' ou 'Criar simulado com esses filtros'",
        "Indicadores visuais de status por questão (respondida corretamente, errada, favorita)",
    ]),
    ("Resolução de Questão", "Foco total na questão. Sem distrações.", [
        "Enunciado formatado com suporte a imagem",
        "Alternativas clicáveis",
        "Timer (opcional)",
        "Após resposta: feedback visual (verde/vermelho), explicação, botões de ação",
        "Navegação para próxima questão",
    ]),
    ("Simulado em Andamento", "Simular ambiente de prova real.", [
        "Timer global visível",
        "Navegação entre questões (painel lateral de números)",
        "Indicadores de questões respondidas / não respondidas / marcadas para revisar",
        "Botão 'Finalizar prova'",
        "Sem feedback durante a prova (modo oficial)",
    ]),
    ("Resultado do Simulado", "Análise profunda após a prova.", [
        "Score geral (X de Y acertos, percentual)",
        "Tempo total e tempo médio por questão",
        "Breakdown por disciplina (gráfico de barras)",
        "Lista de questões erradas com link para revisão",
        "Comparativo com simulado anterior",
        "Botão 'Revisar erros' e 'Criar flashcards dos erros'",
    ]),
    ("Caderno de Erros", "Visualizar e revisar padrões de erro.", [
        "Filtros por disciplina, assunto, tipo de erro, período",
        "Lista de questões erradas com contexto",
        "Marcação de 'revisado e compreendido'",
        "Botão 'Revisar como simulado'",
        "Card de padrão identificado pela IA",
    ]),
    ("Flashcards / Estudo", "Revisão ativa em formato flip card.", [
        "Card central com animação de flip",
        "Frente (pergunta) → clique → Verso (resposta)",
        "Botões de avaliação pós-flip: Errei / Difícil / Bom / Fácil",
        "Contador de progresso (X de Y cards)",
        "Próxima revisão calculada exibida após avaliação",
    ]),
    ("Dashboard de Desempenho", "Visão macro do progresso do candidato.", [
        "Heatmap de atividade (12 meses)",
        "Gráfico de evolução de taxa de acerto (linha do tempo)",
        "Radar de disciplinas (hexagonal — pontos fortes vs. fracos)",
        "Ranking pessoal por disciplina",
        "Estimativa de prontidão para o concurso-alvo",
        "Total acumulado: questões, horas, simulados, flashcards",
    ]),
]
for nome, prop, comps in telas:
    story.append(KeepTogether([
        h3(nome),
        p(f"<b>Propósito:</b> {prop}"),
        p("<b>Componentes:</b>"),
    ] + bullet(comps) + [sp(4)]))

story.append(PageBreak())

# ═══════════════════════════════════════════════════════════════════════════
# ETAPA 7
# ═══════════════════════════════════════════════════════════════════════════
story.append(h1("ETAPA 7 — ARQUITETURA DE SOFTWARE"))
story.append(hr())

story.append(h2("7.1 Visão Geral da Arquitetura"))
story.append(code(
    "┌──────────────────────────────────────────────────────┐\n"
    "│                    CLIENTE                            │\n"
    "│         Next.js (App Router) + TypeScript             │\n"
    "│              Tailwind CSS + Shadcn/UI                 │\n"
    "└──────────────────────┬───────────────────────────────┘\n"
    "                       │ HTTPS / REST + WebSocket\n"
    "┌──────────────────────▼───────────────────────────────┐\n"
    "│                   API GATEWAY                         │\n"
    "│                  (Nginx / Caddy)                      │\n"
    "│             Rate limiting, TLS termination            │\n"
    "└──────────────────────┬───────────────────────────────┘\n"
    "                       │\n"
    "┌──────────────────────▼───────────────────────────────┐\n"
    "│                  BACKEND (API)                        │\n"
    "│           Node.js + Fastify + TypeScript              │\n"
    "│          Prisma ORM + Zod (validação)                 │\n"
    "└────┬──────────────┬──────────────┬────────────────────┘\n"
    "     │              │              │\n"
    "┌────▼────┐   ┌─────▼────┐  ┌─────▼──────┐\n"
    "│PostgreSQL│   │  Redis   │  │  AI Layer  │\n"
    "│(primário)│   │(cache +  │  │(Claude API │\n"
    "│+ replica │   │ sessões) │  │ ou OpenAI) │\n"
    "└──────────┘   └──────────┘  └────────────┘"
))

story.append(h2("7.2 Frontend"))
story.append(p("<b>Escolha:</b> Next.js 14+ com App Router + TypeScript"))
story += bullet([
    "Server Components reduzem JavaScript no cliente (performance)",
    "SSR nativo para SEO da landing page",
    "File-based routing facilita manutenção",
    "Ecossistema maduro e amplamente adotado",
    "TypeScript elimina classe inteira de bugs em runtime",
])
story.append(p("<b>UI:</b> Tailwind CSS + Shadcn/UI — componentes acessíveis, customizáveis, sem CSS spaghetti"))
story.append(p("<b>Estado:</b> Zustand (global leve) + TanStack Query (cache de servidor)"))
story.append(p("<b>Gráficos:</b> Recharts (nativo React, customizável)"))

story.append(h2("7.3 Backend"))
story.append(p("<b>Escolha:</b> Node.js + Fastify + TypeScript"))
story += bullet([
    "Fastify é 2-3x mais rápido que Express para endpoints simples",
    "TypeScript unifica a linguagem com o frontend (menor overhead cognitivo)",
    "Prisma ORM oferece type-safety end-to-end com geração automática de tipos",
    "Zod para validação de schemas — compartilhável entre frontend e backend",
])
story.append(p("<b>NestJS rejeitado:</b> poderoso, mas excessivamente complexo para o estágio atual do produto. Pode ser adotado em refatoração futura."))

story.append(h2("7.4 Banco de Dados"))
story.append(p("<b>Escolha primária:</b> PostgreSQL"))
story += bullet([
    "ACID compliance para dados de progresso do usuário (nunca perder uma resposta)",
    "Suporte nativo a JSON para atributos flexíveis (configurações, metadados)",
    "Full-text search nativo (tsvector) — evita dependência de Elasticsearch no início",
    "Extensão pg_vector para busca semântica futura com embeddings de IA",
    "Amplamente suportado em todos os provedores cloud",
])
story.append(p("<b>Cache:</b> Redis — sessões de usuário, filas de revisão espaçada, dados quentes"))
story.append(p("<b>ORM:</b> Prisma — migrations versionadas, type safety completo"))

story.append(h2("7.5 Autenticação"))
story.append(p("<b>Escolha:</b> JWT com refresh token rotation"))
story.append(code(
    "Login -> Access Token (15 min) + Refresh Token (7 dias, httpOnly cookie)\n"
    "Requisição -> Bearer Access Token no header Authorization\n"
    "Expiração -> Refresh Token renova ambos automaticamente\n"
    "Logout -> Revogação do Refresh Token no banco"
))
story += bullet([
    "Stateless facilita horizontal scaling",
    "Refresh token em httpOnly cookie previne XSS",
    "Rotation garante que tokens roubados expirem rapidamente",
])

story.append(h2("7.6 Busca"))
story.append(tbl([
    ["Fase","Tecnologia","Justificativa"],
    ["MVP","PostgreSQL Full-Text Search (tsvector)","Zero infraestrutura adicional, suficiente para início"],
    ["Fase 2","Meilisearch (self-hosted) ou Typesense","Busca facetada, tolerância a erros, ranking por relevância"],
    ["Fase 3","pg_vector + embeddings","Busca semântica para questões similares conceptualmente"],
], col_widths=[2.5*cm, 6.5*cm, 8.5*cm]))

story.append(h2("7.7 Integrações de IA"))
story.append(p("<b>Estratégia:</b> Provider-agnostic via abstração de AI Service"))
story.append(code(
    "AI Service (interface interna)\n"
    "    ├── Adapter: Claude API (Anthropic) — padrão\n"
    "    └── Adapter: OpenAI API — fallback / alternativa"
))
story += bullet([
    "Geração de flashcards a partir de questão errada → prompt estruturado + JSON response",
    "Identificação de padrão de erro → análise de histórico de respostas",
    "Explicação alternativa de questão → RAG com conteúdo da questão",
])
story.append(p("<b>Modelo recomendado:</b> Claude Sonnet 4.6 — custo-benefício superior para explicações e análise de padrões pedagógicos."))

story.append(h2("7.8 Infraestrutura e Deploy"))
story.append(tbl([
    ["Componente","Escolha","Justificativa"],
    ["Hospedagem App","Railway / Render (MVP) → AWS/GCP (escala)","Simplicidade inicial, migração suave"],
    ["Banco de dados","PostgreSQL gerenciado (Supabase ou Neon)","Backups automáticos, sem DBA dedicado"],
    ["Redis","Upstash (serverless Redis)","Sem custo de instância ociosa"],
    ["CDN/Assets","Cloudflare","Performance global, DDoS mitigation gratuita"],
    ["E-mail","Resend ou Amazon SES","Confiabilidade, custo baixo"],
    ["Monitoramento","Sentry (erros) + Posthog (analytics)","Open-source friendly, planos gratuitos"],
], col_widths=[4*cm, 6.5*cm, 7*cm]))

story.append(PageBreak())

# ═══════════════════════════════════════════════════════════════════════════
# ETAPA 8
# ═══════════════════════════════════════════════════════════════════════════
story.append(h1("ETAPA 8 — ROADMAP"))
story.append(hr())

fases = [
    ("FASE 1 — Fundação (Semanas 1–6)",
     "Ter um sistema funcional e utilizável diariamente pelo usuário inicial.",
     ["Setup do projeto (monorepo, CI/CD básico, ambientes)",
      "Schema do banco de dados + migrations iniciais",
      "Autenticação completa (cadastro, login, JWT)",
      "Painel admin: CRUD de questões, bancas, disciplinas, assuntos",
      "Banco de questões: listagem com filtros, resolução individual",
      "Registro automático de respostas e caderno de erros",
      "Flashcards: criação manual, decks, modo de estudo",
      "Algoritmo FSRS integrado + fila diária de revisão",
      "Dashboard básico: streak, taxa de acerto, questões respondidas"],
     ["Usuário consegue resolver 20 questões filtrando por disciplina",
      "Flashcards criados aparecem na fila de revisão no dia seguinte",
      "Caderno de erros registra automaticamente questões erradas"],
     ["Subestimação do tempo de curadoria de questões (risco operacional)",
      "Algoritmo FSRS com bugs sutis de agendamento"]),

    ("FASE 2 — Completude do Produto (Semanas 7–14)",
     "Atingir paridade funcional com plataformas concorrentes no que é essencial.",
     ["Simulados personalizados (criação, execução cronometrada, resultado)",
      "Simulado por edital (configuração de pesos por cargo)",
      "Dashboard de desempenho completo (radar, heatmap, evolução)",
      "Planejamento de estudos com cronograma e registro de sessões",
      "Perfil completo com configuração de concurso-alvo e metas",
      "OAuth Google",
      "Notificações por e-mail (revisão pendente, progresso semanal)",
      "Relatório semanal automático"],
     ["Simulado de 30 questões de um cargo montado em menos de 1 minuto",
      "Dashboard mostra evolução correta dos últimos 30 dias"],
     ["Simulado por edital requer volume mínimo de questões por disciplina",
      "Cronograma automático complexo de validar (edge cases de disponibilidade)"]),

    ("FASE 3 — Inteligência (Semanas 15–22)",
     "Diferenciação real com IA aplicada ao aprendizado.",
     ["Diagnóstico inicial de conhecimento por IA",
      "Geração automática de flashcards a partir de questões erradas",
      "Identificação e exibição de padrões de erro por IA",
      "Simulado adaptativo gerado por IA (baseado em lacunas)",
      "Explicações alternativas por IA para questões difíceis",
      "Chat de dúvidas com IA contextualizado ao concurso"],
     ["Flashcard gerado por IA tem taxa de aceitação >= 70% pelo usuário",
      "Padrão de erro identificado condiz com histórico real do candidato"],
     ["Custo de API de IA pode escalar inesperadamente sem cache adequado",
      "Qualidade das respostas depende de prompts bem calibrados (iteração necessária)",
      "Alucinações da IA em explicações pedagógicas — requer validação humana"]),

    ("FASE 4 — Expansão Multi-usuário (Semanas 23–32)",
     "Abrir a plataforma para outros usuários com modelo freemium.",
     ["Arquitetura multi-tenant completa (isolamento de dados por usuário)",
      "Sistema de planos (free com limites, premium ilimitado)",
      "Integração de pagamento (Stripe ou Pagar.me)",
      "Landing page pública com SEO",
      "Onboarding guiado para novos usuários",
      "Sistema de referral",
      "Painel de administração robusto (moderação, métricas de uso)"],
     ["10 usuários beta utilizando sem intervenção manual do criador",
      "Pagamento processado com sucesso end-to-end"],
     ["Isolamento de dados entre usuários (bug crítico de segurança se mal implementado)",
      "Suporte ao usuário demanda tempo operacional",
      "LGPD: política de privacidade e tratamento de dados pessoais"]),

    ("FASE 5 — Escala e Expansão Geográfica (Semanas 33+)",
     "Crescimento sustentável e expansão para outros estados.",
     ["Suporte a concursos de outros estados (SP, RJ, MG como prioridade)",
      "App mobile (React Native com código compartilhado com web)",
      "Modo offline no mobile (Service Worker / SQLite local)",
      "Predição de aprovação com ML próprio",
      "Comunidade (fórum de discussão de questões)",
      "Parcerias com cursinhos e professores (conteúdo exclusivo)",
      "API pública para integrações"],
     ["MAU (Monthly Active Users) >= 500", "Churn mensal <= 5%"],
     ["Fragmentação de codebase mobile/web",
      "Custo de infra escala de forma não-linear",
      "Competição de players maiores ao perceber o nicho"]),
]

for titulo, obj, entregas, criterios, riscos in fases:
    block = [h2(titulo), p(f"<b>Objetivo:</b> {obj}"), p("<b>Entregas:</b>")]
    block += bullet(["[ ] " + e for e in entregas])
    block.append(p("<b>Critérios de conclusão:</b>"))
    block += bullet(criterios)
    block.append(p("<b>Riscos:</b>"))
    block += bullet(riscos)
    block.append(sp(6))
    story.append(KeepTogether(block[:6]))
    story += block[6:]

story.append(PageBreak())

# ═══════════════════════════════════════════════════════════════════════════
# ETAPA 9
# ═══════════════════════════════════════════════════════════════════════════
story.append(h1("ETAPA 9 — DÍVIDAS TÉCNICAS PREVISÍVEIS"))
story.append(hr())

story.append(h2("9.1 Gargalos Previsíveis"))
story.append(tbl([
    ["Gargalo","Quando Aparece","Impacto","Mitigação"],
    ["Full-text search no PostgreSQL","> 50k questões ou busca complexa","Lentidão em listagens","Migrar para Meilisearch na Fase 2"],
    ["Cálculo de dashboard em tempo real","> 10k respostas por usuário","Timeout em queries analíticas","Views materializadas com cron job noturno"],
    ["Processamento de revisão espaçada","Muitos usuários com filas grandes","Latência na abertura do dashboard","Fila pré-computada no Redis, atualizada assincronamente"],
    ["Geração de simulados com filtros complexos","Grande volume de questões","Query lenta","Índices compostos + cache de filtros comuns"],
], col_widths=[4.5*cm, 4*cm, 3.5*cm, 5.5*cm]))

story.append(h2("9.2 Riscos Arquiteturais"))
story.append(tbl([
    ["Risco","Probabilidade","Severidade","Mitigação"],
    ["Algoritmo FSRS mal implementado","Média","Alta","Usar biblioteca open-source validada (ts-fsrs)"],
    ["Perda de progresso de usuário","Baixa","Crítica","Transações ACID, backups diários, soft delete"],
    ["Vazamento de dados entre usuários","Baixa","Crítica","Row-Level Security no PostgreSQL + testes de isolamento"],
    ["Custo de IA sem controle","Alta","Média","Rate limiting por usuário, cache de respostas, budget alert"],
    ["Lock-in em provedor de AI","Média","Média","Abstração de AI Service desde o início"],
    ["Schema inflexível para novos tipos de questão","Alta","Média","Campo metadata JSONB para extensões futuras"],
], col_widths=[5*cm, 2.8*cm, 2.5*cm, 7.2*cm]))

story.append(h2("9.3 Problemas de Crescimento"))
story.append(tbl([
    ["Problema","Threshold","Solução"],
    ["Banco de dados único saturado","> 100k usuários ativos","Read replicas + connection pooling (PgBouncer)"],
    ["Uploads de imagens em questões","> 10GB de assets","CDN + Object Storage (S3/R2) desde o início"],
    ["Sessões de usuário no Redis","> 50k sessões simultâneas","Redis Cluster ou Upstash serverless"],
    ["API com endpoints monolíticos lentos","> 1000 RPS","Extração de módulos críticos como workers assíncronos"],
    ["Migrations sem downtime","Qualquer escala","Expand-contract pattern (nunca DROP em produção direto)"],
], col_widths=[5.5*cm, 4*cm, 8*cm]))

story.append(h2("9.4 Débitos Intencionais do MVP (Aceitáveis)"))
story.append(p("Estas decisões são tomadas conscientemente para acelerar a entrega — devem ser resolvidas antes da Fase 4:"))
story.append(tbl([
    ["Débito","Aceitável até","Consequência se não resolvido"],
    ["Sem testes E2E","Fase 2","Regressões manuais difíceis de detectar"],
    ["Sem observabilidade estruturada","Fase 2","Difícil diagnosticar problemas em produção"],
    ["Busca sem Meilisearch","Fase 3","Experiência de busca abaixo do esperado"],
    ["Sem documentação de API","Fase 2","Onboarding difícil para contribuidores futuros"],
    ["Rate limiting simples","Fase 3","Vulnerável a abuso em escala"],
], col_widths=[5.5*cm, 3*cm, 9*cm]))

story.append(PageBreak())

# ═══════════════════════════════════════════════════════════════════════════
# RESUMO EXECUTIVO
# ═══════════════════════════════════════════════════════════════════════════
story.append(h1("RESUMO EXECUTIVO"))
story.append(hr())
story.append(tbl([
    ["Dimensão","Decisão"],
    ["Produto","Plataforma especializada em concursos do DF com IA pedagógica integrada"],
    ["Arquitetura","Next.js + Fastify + PostgreSQL + Redis + Claude API"],
    ["Diferencial","Especialização regional + revisão espaçada nativa + diagnóstico por IA"],
    ["MVP","7 módulos core em ~6 semanas (sem IA ainda)"],
    ["Risco crítico","Volume mínimo de questões curadas para o produto funcionar"],
    ["Dívida aceitável","Testes E2E, observabilidade completa e busca avançada pós-MVP"],
    ["Caminho para escala","Multi-tenant desde o início; IA na Fase 3; mobile na Fase 5"],
], col_widths=[4.5*cm, 13*cm]))

story.append(sp(20))
story.append(HRFlowable(width="100%", thickness=1, color=ACCENT))
story.append(sp(8))
story.append(Paragraph("Este documento constitui a base completa de especificação para início do desenvolvimento.", sCaption))
story.append(Paragraph("A próxima etapa recomendada é a criação do schema Prisma, seguida do setup do monorepo e da implementação do painel administrativo para curadoria de questões.", sCaption))
story.append(sp(4))
story.append(Paragraph(f"TarsoConcursosDF — Especificação v1.0 — {date.today().strftime('%d/%m/%Y')} — Gerado por Claude Code / Anthropic", sCaption))

# ── Build ──────────────────────────────────────────────────────────────────
doc.build(story)
print(f"PDF gerado em: {OUTPUT}")
