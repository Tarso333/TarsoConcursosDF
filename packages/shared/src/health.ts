import { z } from 'zod';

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
