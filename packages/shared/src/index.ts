import { z } from 'zod';

/**
 * Contratos compartilhados entre a API (apps/api) e o cliente web (apps/web).
 * Esta é a fronteira de tipos do sistema: o que for definido aqui é a única
 * fonte de verdade para validação de entrada/saída e tipos do cliente.
 *
 * A partir do M1/M2 este pacote crescerá com os schemas de domínio
 * (autenticação, questões, flashcards, etc.).
 */

export const APP_NAME = 'TarsoConcursosDF';

/** Resposta do healthcheck de liveness (`GET /health`). */
export const healthResponseSchema = z.object({
  status: z.literal('ok'),
  service: z.string(),
  timestamp: z.string(),
});
export type HealthResponse = z.infer<typeof healthResponseSchema>;

/** Resposta do readiness check (`GET /ready`). */
export const readinessResponseSchema = z.object({
  status: z.enum(['ready', 'unavailable']),
  checks: z.object({
    database: z.boolean(),
  }),
});
export type ReadinessResponse = z.infer<typeof readinessResponseSchema>;
