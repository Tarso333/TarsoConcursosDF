import { z } from 'zod';
import { difficultySchema, questionStatusSchema, questionTypeSchema } from './enums';
import { paginationQuerySchema } from './pagination';

/** Filtros do banco de questões (M4). */
export const questionFilterSchema = paginationQuerySchema.extend({
  subjectId: z.string().optional(),
  topicId: z.string().optional(),
  bancaId: z.string().optional(),
  contestId: z.string().optional(),
  positionId: z.string().optional(),
  ano: z.coerce.number().int().optional(),
  dificuldade: difficultySchema.optional(),
  tipo: questionTypeSchema.optional(),
  status: questionStatusSchema.default('ATIVA'),
  search: z.string().trim().min(1).optional(),
  /** Status da questão para o usuário autenticado (M4). */
  userStatus: z.enum(['NAO_RESPONDIDA', 'RESPONDIDA', 'ACERTADA', 'ERRADA']).optional(),
});
export type QuestionFilter = z.infer<typeof questionFilterSchema>;

/** Alternativa exposta ao cliente (sem revelar o gabarito antes da resposta). */
export const optionDtoSchema = z.object({
  id: z.string(),
  letra: z.string(),
  texto: z.string(),
  ordem: z.number().int(),
});
export type OptionDto = z.infer<typeof optionDtoSchema>;

/** Questão exposta ao cliente para resolução. */
export const questionDtoSchema = z.object({
  id: z.string(),
  enunciado: z.string(),
  tipo: questionTypeSchema,
  dificuldade: difficultySchema,
  ano: z.number().int().nullable(),
  subjectId: z.string(),
  options: z.array(optionDtoSchema),
});
export type QuestionDto = z.infer<typeof questionDtoSchema>;

/** Resultado da submissão de uma resposta (M4). */
export const answerResultSchema = z.object({
  correta: z.boolean(),
  optionCorretaId: z.string(),
  explicacaoOficial: z.string().nullable(),
});
export type AnswerResult = z.infer<typeof answerResultSchema>;
