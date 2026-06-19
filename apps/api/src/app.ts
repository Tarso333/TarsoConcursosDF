import Fastify, { type FastifyInstance } from 'fastify';
import helmet from '@fastify/helmet';
import cors from '@fastify/cors';
import rateLimit from '@fastify/rate-limit';
import sensible from '@fastify/sensible';
import swagger from '@fastify/swagger';
import swaggerUI from '@fastify/swagger-ui';
import {
  serializerCompiler,
  validatorCompiler,
  jsonSchemaTransform,
  type ZodTypeProvider,
} from 'fastify-type-provider-zod';
import { env, isDev } from './lib/config';
import { healthRoutes } from './modules/health/health.routes';

/**
 * Fábrica da aplicação Fastify.
 * Separada do `server.ts` para permitir testes via `app.inject()` sem
 * abrir uma porta de rede.
 */
export async function buildApp(): Promise<FastifyInstance> {
  const app = Fastify({
    logger: isDev
      ? {
          transport: {
            target: 'pino-pretty',
            options: { translateTime: 'HH:MM:ss', ignore: 'pid,hostname' },
          },
        }
      : true,
  }).withTypeProvider<ZodTypeProvider>();

  // Zod como validador e serializador de schemas das rotas.
  app.setValidatorCompiler(validatorCompiler);
  app.setSerializerCompiler(serializerCompiler);

  // Plugins de infraestrutura.
  await app.register(helmet);
  await app.register(cors, {
    origin: env.CORS_ORIGIN.split(',').map((origin) => origin.trim()),
    credentials: true,
  });
  await app.register(rateLimit, { max: 100, timeWindow: '1 minute' });
  await app.register(sensible);

  // Documentação OpenAPI gerada a partir dos schemas Zod.
  await app.register(swagger, {
    openapi: {
      info: {
        title: 'TarsoConcursosDF API',
        description: 'API da plataforma de estudos para concursos do DF.',
        version: '0.1.0',
      },
    },
    transform: jsonSchemaTransform,
  });
  await app.register(swaggerUI, { routePrefix: '/docs' });

  // Rotas.
  await app.register(healthRoutes);

  return app;
}
