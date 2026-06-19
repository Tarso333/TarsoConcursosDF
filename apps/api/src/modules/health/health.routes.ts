import type { FastifyInstance } from 'fastify';
import type { ZodTypeProvider } from 'fastify-type-provider-zod';
import { healthResponseSchema, readinessResponseSchema } from '@tarso/shared';
import { prisma } from '@tarso/db';

/**
 * Rotas de sistema:
 * - GET /health: liveness (o processo está de pé).
 * - GET /ready:  readiness (dependências críticas — banco — respondem).
 */
export async function healthRoutes(app: FastifyInstance) {
  const server = app.withTypeProvider<ZodTypeProvider>();

  server.get(
    '/health',
    {
      schema: {
        tags: ['system'],
        summary: 'Liveness check',
        response: { 200: healthResponseSchema },
      },
    },
    async () => ({
      status: 'ok' as const,
      service: 'tarsoconcursos-api',
      timestamp: new Date().toISOString(),
    }),
  );

  server.get(
    '/ready',
    {
      schema: {
        tags: ['system'],
        summary: 'Readiness check',
        response: {
          200: readinessResponseSchema,
          503: readinessResponseSchema,
        },
      },
    },
    async (_request, reply) => {
      let database = false;
      try {
        await prisma.$queryRaw`SELECT 1`;
        database = true;
      } catch {
        database = false;
      }

      return reply.code(database ? 200 : 503).send({
        status: database ? 'ready' : 'unavailable',
        checks: { database },
      });
    },
  );
}
