import { defineConfig } from 'tsup';

export default defineConfig({
  entry: ['src/server.ts'],
  format: ['esm'],
  target: 'node20',
  clean: true,
  sourcemap: true,
  // Pacotes internos shipam TS source -> precisam ser empacotados no bundle.
  // @prisma/client é dependência runtime e permanece externo (engine nativo).
  noExternal: ['@tarso/shared', '@tarso/db'],
});
