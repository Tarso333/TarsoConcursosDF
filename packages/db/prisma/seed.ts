import { prisma } from '../src/index';

/**
 * Seed do banco de dados.
 * Placeholder no M0 — o seed real (bancas, disciplinas, assuntos e questões
 * de amostra do DF) será implementado no M1.
 */
async function main() {
  console.log('[seed] Placeholder do M0 — o seed de dados será implementado no M1.');
}

main()
  .catch((error) => {
    console.error('[seed] Falha ao executar o seed:', error);
    process.exitCode = 1;
  })
  .finally(async () => {
    await prisma.$disconnect();
  });
