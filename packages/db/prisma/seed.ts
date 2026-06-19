import {
  Difficulty,
  EducationLevel,
  Orgao,
  QuestionType,
  SubjectCategory,
} from '@prisma/client';
import { prisma } from '../src/index';

/**
 * Seed do banco de dados — dados reais do contexto de concursos do DF +
 * questões de amostra (sintéticas, autorais). Idempotente: pode ser
 * reexecutado com segurança (upsert por chaves únicas / externalId).
 */

// ----------------------------------------------------------------------------
// Dados
// ----------------------------------------------------------------------------

const BANCAS = [
  { sigla: 'CEBRASPE', nome: 'CEBRASPE (Cespe)', caracteristicas: 'Itens do tipo Certo/Errado; cobra interpretação e "pegadinhas".' },
  { sigla: 'FGV', nome: 'Fundação Getulio Vargas', caracteristicas: 'Múltipla escolha; enunciados longos e analíticos.' },
  { sigla: 'QUADRIX', nome: 'Instituto Quadrix', caracteristicas: 'Comum em conselhos de classe; múltipla escolha.' },
  { sigla: 'IADES', nome: 'IADES', caracteristicas: 'Recorrente em órgãos do DF.' },
  { sigla: 'FCC', nome: 'Fundação Carlos Chagas', caracteristicas: 'Múltipla escolha; literalidade da lei.' },
  { sigla: 'IBFC', nome: 'Instituto Brasileiro de Formação e Capacitação', caracteristicas: 'Múltipla escolha.' },
] as const;

const SUBJECTS = [
  { nome: 'Língua Portuguesa', categoria: SubjectCategory.LINGUAGENS, cor: '#2563eb' },
  { nome: 'Raciocínio Lógico-Matemático', categoria: SubjectCategory.EXATAS, cor: '#16a34a' },
  { nome: 'Direito Constitucional', categoria: SubjectCategory.JURIDICA, cor: '#9333ea' },
  { nome: 'Direito Administrativo', categoria: SubjectCategory.JURIDICA, cor: '#c026d3' },
  { nome: 'Direito Penal', categoria: SubjectCategory.JURIDICA, cor: '#dc2626' },
  { nome: 'Direito Processual Penal', categoria: SubjectCategory.JURIDICA, cor: '#ea580c' },
  { nome: 'Informática', categoria: SubjectCategory.EXATAS, cor: '#0891b2' },
  { nome: 'Atualidades', categoria: SubjectCategory.GERAL, cor: '#ca8a04' },
  { nome: 'Direitos Humanos', categoria: SubjectCategory.HUMANIDADES, cor: '#db2777' },
  { nome: 'Legislação do DF', categoria: SubjectCategory.ESPECIFICA, cor: '#0d9488' },
  { nome: 'Legislação PCDF', categoria: SubjectCategory.ESPECIFICA, cor: '#4f46e5' },
  { nome: 'Administração Pública', categoria: SubjectCategory.HUMANIDADES, cor: '#65a30d' },
] as const;

const TOPICS: Record<string, string[]> = {
  'Língua Portuguesa': [
    'Crase',
    'Concordância Verbal',
    'Concordância Nominal',
    'Regência',
    'Pontuação',
    'Interpretação de Texto',
    'Ortografia',
  ],
  'Direito Constitucional': [
    'Direitos e Garantias Fundamentais',
    'Organização do Estado',
    'Organização dos Poderes',
    'Controle de Constitucionalidade',
    'Administração Pública (art. 37)',
  ],
  'Direito Administrativo': [
    'Atos Administrativos',
    'Licitações e Contratos',
    'Poderes Administrativos',
    'Improbidade Administrativa',
    'Servidores Públicos',
  ],
  'Direito Penal': ['Crimes contra a Administração Pública', 'Teoria do Crime', 'Das Penas'],
  Informática: ['Segurança da Informação', 'Redes de Computadores', 'Pacote Office', 'Sistemas Operacionais'],
  'Raciocínio Lógico-Matemático': [
    'Lógica Proposicional',
    'Análise Combinatória',
    'Probabilidade',
    'Sequências',
  ],
};

interface SeedQuestion {
  externalId: string;
  subject: string;
  topic?: string;
  banca: string;
  tipo: QuestionType;
  dificuldade: Difficulty;
  ano: number;
  enunciado: string;
  explicacao: string;
  options: { letra: string; texto: string; correta: boolean }[];
}

const CE = (correta: boolean) => [
  { letra: 'C', texto: 'Certo', correta },
  { letra: 'E', texto: 'Errado', correta: !correta },
];

const QUESTIONS: SeedQuestion[] = [
  {
    externalId: 'seed-pt-001',
    subject: 'Língua Portuguesa',
    topic: 'Crase',
    banca: 'CEBRASPE',
    tipo: QuestionType.CERTO_ERRADO,
    dificuldade: Difficulty.FACIL,
    ano: 2023,
    enunciado: 'Na oração "Refiro-me àquela decisão", o emprego do acento grave indicativo de crase é correto.',
    explicacao:
      'Há fusão da preposição "a" (exigida por "referir-se a") com o pronome demonstrativo "aquela", justificando a crase.',
    options: CE(true),
  },
  {
    externalId: 'seed-pt-002',
    subject: 'Língua Portuguesa',
    topic: 'Concordância Verbal',
    banca: 'CEBRASPE',
    tipo: QuestionType.CERTO_ERRADO,
    dificuldade: Difficulty.MEDIO,
    ano: 2022,
    enunciado: 'Na frase "Fazem dez anos que ele saiu", o verbo "fazer" está corretamente flexionado.',
    explicacao:
      'O verbo "fazer" indicando tempo decorrido é impessoal e deve permanecer no singular: "Faz dez anos". O item está, portanto, incorreto.',
    options: CE(false),
  },
  {
    externalId: 'seed-const-001',
    subject: 'Direito Constitucional',
    topic: 'Direitos e Garantias Fundamentais',
    banca: 'FGV',
    tipo: QuestionType.MULTIPLA_ESCOLHA,
    dificuldade: Difficulty.MEDIO,
    ano: 2023,
    enunciado:
      'Segundo a CF/88, é direito social expressamente previsto no art. 6º, EXCETO:',
    explicacao:
      'Propriedade é direito individual (art. 5º), não social. Os demais constam do rol do art. 6º.',
    options: [
      { letra: 'A', texto: 'Educação', correta: false },
      { letra: 'B', texto: 'Saúde', correta: false },
      { letra: 'C', texto: 'Propriedade privada', correta: true },
      { letra: 'D', texto: 'Moradia', correta: false },
      { letra: 'E', texto: 'Segurança', correta: false },
    ],
  },
  {
    externalId: 'seed-adm-001',
    subject: 'Direito Administrativo',
    topic: 'Atos Administrativos',
    banca: 'FGV',
    tipo: QuestionType.MULTIPLA_ESCOLHA,
    dificuldade: Difficulty.MEDIO,
    ano: 2022,
    enunciado: 'São atributos do ato administrativo, segundo a doutrina majoritária:',
    explicacao:
      'Presunção de legitimidade, imperatividade, autoexecutoriedade e tipicidade são os atributos clássicos do ato administrativo.',
    options: [
      { letra: 'A', texto: 'Onerosidade, bilateralidade e comutatividade', correta: false },
      { letra: 'B', texto: 'Presunção de legitimidade, imperatividade e autoexecutoriedade', correta: true },
      { letra: 'C', texto: 'Pessoalidade, eventualidade e subordinação', correta: false },
      { letra: 'D', texto: 'Liquidez, certeza e exigibilidade', correta: false },
      { letra: 'E', texto: 'Anterioridade, anualidade e legalidade', correta: false },
    ],
  },
  {
    externalId: 'seed-info-001',
    subject: 'Informática',
    topic: 'Segurança da Informação',
    banca: 'CEBRASPE',
    tipo: QuestionType.CERTO_ERRADO,
    dificuldade: Difficulty.FACIL,
    ano: 2023,
    enunciado:
      'O princípio da confidencialidade, na segurança da informação, garante que a informação esteja disponível sempre que requisitada.',
    explicacao:
      'A descrição corresponde à disponibilidade. Confidencialidade trata do acesso restrito a quem é autorizado. Item incorreto.',
    options: CE(false),
  },
  {
    externalId: 'seed-rlm-001',
    subject: 'Raciocínio Lógico-Matemático',
    topic: 'Lógica Proposicional',
    banca: 'FCC',
    tipo: QuestionType.MULTIPLA_ESCOLHA,
    dificuldade: Difficulty.MEDIO,
    ano: 2021,
    enunciado: 'A negação da proposição "Todo concurseiro estuda" é:',
    explicacao:
      'A negação de "todo A é B" é "existe A que não é B": "Algum concurseiro não estuda".',
    options: [
      { letra: 'A', texto: 'Nenhum concurseiro estuda', correta: false },
      { letra: 'B', texto: 'Algum concurseiro não estuda', correta: true },
      { letra: 'C', texto: 'Todo concurseiro não estuda', correta: false },
      { letra: 'D', texto: 'Nenhum concurseiro deixa de estudar', correta: false },
      { letra: 'E', texto: 'Todo concurseiro estuda muito', correta: false },
    ],
  },
];

// ----------------------------------------------------------------------------
// Execução
// ----------------------------------------------------------------------------

async function main() {
  console.log('[seed] Iniciando...');

  // 1) Bancas
  for (const b of BANCAS) {
    await prisma.examBoard.upsert({
      where: { sigla: b.sigla },
      update: { nome: b.nome, caracteristicas: b.caracteristicas },
      create: { sigla: b.sigla, nome: b.nome, caracteristicas: b.caracteristicas },
    });
  }

  // 2) Disciplinas
  for (const s of SUBJECTS) {
    await prisma.subject.upsert({
      where: { nome: s.nome },
      update: { categoria: s.categoria, cor: s.cor },
      create: { nome: s.nome, categoria: s.categoria, cor: s.cor },
    });
  }

  const subjectByName = new Map((await prisma.subject.findMany()).map((s) => [s.nome, s.id]));
  const bancaBySigla = new Map((await prisma.examBoard.findMany()).map((b) => [b.sigla, b.id]));

  // 3) Assuntos
  for (const [subjectName, topicNames] of Object.entries(TOPICS)) {
    const subjectId = subjectByName.get(subjectName);
    if (!subjectId) continue;
    for (const [ordem, nome] of topicNames.entries()) {
      await prisma.topic.upsert({
        where: { subjectId_nome: { subjectId, nome } },
        update: { ordem },
        create: { subjectId, nome, ordem },
      });
    }
  }

  const topicByKey = new Map(
    (await prisma.topic.findMany({ include: { subject: true } })).map((t) => [
      `${t.subject.nome}::${t.nome}`,
      t.id,
    ]),
  );

  // 4) Concursos + cargos
  const pcdf = await prisma.contest.upsert({
    where: { orgao_ano_nome: { orgao: Orgao.PCDF, ano: 2024, nome: 'PCDF — Agente e Escrivão 2024' } },
    update: { status: 'ENCERRADO' },
    create: {
      orgao: Orgao.PCDF,
      ano: 2024,
      nome: 'PCDF — Agente e Escrivão 2024',
      status: 'ENCERRADO',
      bancaId: bancaBySigla.get('CEBRASPE')!,
    },
  });

  await prisma.contest.upsert({
    where: { orgao_ano_nome: { orgao: Orgao.TJDFT, ano: 2023, nome: 'TJDFT — Analista e Técnico 2023' } },
    update: { status: 'ENCERRADO' },
    create: {
      orgao: Orgao.TJDFT,
      ano: 2023,
      nome: 'TJDFT — Analista e Técnico 2023',
      status: 'ENCERRADO',
      bancaId: bancaBySigla.get('CEBRASPE')!,
    },
  });

  const agente = await prisma.position.upsert({
    where: { contestId_nome: { contestId: pcdf.id, nome: 'Agente de Polícia' } },
    update: {},
    create: { contestId: pcdf.id, nome: 'Agente de Polícia', nivel: EducationLevel.SUPERIOR },
  });

  // 5) Pesos do edital (cargo Agente PCDF)
  const pesos: { subject: string; peso: number; questoes: number }[] = [
    { subject: 'Língua Portuguesa', peso: 12, questoes: 12 },
    { subject: 'Direito Constitucional', peso: 15, questoes: 15 },
    { subject: 'Direito Administrativo', peso: 10, questoes: 10 },
    { subject: 'Direito Penal', peso: 18, questoes: 18 },
    { subject: 'Direito Processual Penal', peso: 15, questoes: 15 },
    { subject: 'Informática', peso: 10, questoes: 10 },
    { subject: 'Raciocínio Lógico-Matemático', peso: 10, questoes: 10 },
    { subject: 'Legislação PCDF', peso: 10, questoes: 10 },
  ];
  for (const p of pesos) {
    const subjectId = subjectByName.get(p.subject);
    if (!subjectId) continue;
    await prisma.curriculumWeight.upsert({
      where: { positionId_subjectId: { positionId: agente.id, subjectId } },
      update: { pesoPercentual: p.peso, questoesProva: p.questoes },
      create: { positionId: agente.id, subjectId, pesoPercentual: p.peso, questoesProva: p.questoes },
    });
  }

  // 6) Questões de amostra (idempotente por externalId)
  let novas = 0;
  for (const q of QUESTIONS) {
    const exists = await prisma.question.findUnique({ where: { externalId: q.externalId } });
    if (exists) continue;

    const subjectId = subjectByName.get(q.subject);
    if (!subjectId) continue;
    const topicId = q.topic ? topicByKey.get(`${q.subject}::${q.topic}`) : undefined;

    await prisma.question.create({
      data: {
        externalId: q.externalId,
        enunciado: q.enunciado,
        explicacaoOficial: q.explicacao,
        tipo: q.tipo,
        dificuldade: q.dificuldade,
        ano: q.ano,
        subject: { connect: { id: subjectId } },
        banca: { connect: { id: bancaBySigla.get(q.banca)! } },
        options: {
          create: q.options.map((o, i) => ({
            letra: o.letra,
            texto: o.texto,
            correta: o.correta,
            ordem: i,
          })),
        },
        ...(topicId ? { topics: { create: [{ topic: { connect: { id: topicId } } }] } } : {}),
      },
    });
    novas++;
  }

  const totals = {
    bancas: await prisma.examBoard.count(),
    disciplinas: await prisma.subject.count(),
    assuntos: await prisma.topic.count(),
    concursos: await prisma.contest.count(),
    cargos: await prisma.position.count(),
    questoes: await prisma.question.count(),
  };
  console.log(`[seed] Concluído. Novas questões: ${novas}.`, totals);
}

main()
  .catch((error) => {
    console.error('[seed] Falha:', error);
    process.exitCode = 1;
  })
  .finally(async () => {
    await prisma.$disconnect();
  });
