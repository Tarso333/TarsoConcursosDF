import { PrismaClient } from '@prisma/client';

/**
 * Cliente Prisma singleton.
 *
 * Em desenvolvimento o cliente é memorizado em `globalThis` para evitar
 * múltiplas instâncias durante o hot-reload (o que esgotaria o pool de conexões).
 */
const globalForPrisma = globalThis as unknown as { prisma?: PrismaClient };

export const prisma =
  globalForPrisma.prisma ??
  new PrismaClient({
    log: process.env.NODE_ENV === 'development' ? ['warn', 'error'] : ['error'],
  });

if (process.env.NODE_ENV !== 'production') {
  globalForPrisma.prisma = prisma;
}

export * from '@prisma/client';
