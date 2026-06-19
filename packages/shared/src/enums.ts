import { z } from 'zod';

/**
 * Enums de domínio espelhados como Zod enums.
 * Mantidos em sincronia com os enums do Prisma em `packages/db/prisma/schema.prisma`.
 */

export const roleSchema = z.enum(['USER', 'ADMIN']);
export type Role = z.infer<typeof roleSchema>;

export const planSchema = z.enum(['FREE', 'PREMIUM']);
export type Plan = z.infer<typeof planSchema>;

export const subjectCategorySchema = z.enum([
  'JURIDICA',
  'EXATAS',
  'HUMANIDADES',
  'LINGUAGENS',
  'ESPECIFICA',
  'GERAL',
]);
export type SubjectCategory = z.infer<typeof subjectCategorySchema>;

export const orgaoSchema = z.enum([
  'PCDF',
  'PMDF',
  'CBMDF',
  'TJDFT',
  'MPDFT',
  'CLDF',
  'TCDF',
  'GDF',
  'SEEDF',
  'SESDF',
  'DETRAN_DF',
  'DFTRANS',
  'CAESB',
  'CEB',
  'METRO_DF',
  'OUTRO',
]);
export type Orgao = z.infer<typeof orgaoSchema>;

export const questionTypeSchema = z.enum(['MULTIPLA_ESCOLHA', 'CERTO_ERRADO', 'DISCURSIVA']);
export type QuestionType = z.infer<typeof questionTypeSchema>;

export const difficultySchema = z.enum(['FACIL', 'MEDIO', 'DIFICIL']);
export type Difficulty = z.infer<typeof difficultySchema>;

export const questionStatusSchema = z.enum(['ATIVA', 'ANULADA', 'DESATUALIZADA']);
export type QuestionStatus = z.infer<typeof questionStatusSchema>;

export const errorTypeSchema = z.enum(['DISTRACAO', 'DESCONHECIMENTO', 'INTERPRETACAO']);
export type ErrorType = z.infer<typeof errorTypeSchema>;

export const flashcardOriginSchema = z.enum(['MANUAL', 'IA_QUESTAO', 'IA_TEXTO']);
export type FlashcardOrigin = z.infer<typeof flashcardOriginSchema>;

/** Avaliação do usuário na revisão (mapeada para os ratings do FSRS no M7). */
export const srsRatingSchema = z.enum(['ERREI', 'DIFICIL', 'BOM', 'FACIL']);
export type SrsRating = z.infer<typeof srsRatingSchema>;
