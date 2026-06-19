/**
 * Contratos compartilhados entre a API (apps/api) e o cliente web (apps/web).
 * Esta é a fronteira de tipos do sistema: a única fonte de verdade para
 * validação de entrada/saída e tipos do cliente.
 */
export * from './health';
export * from './enums';
export * from './pagination';
export * from './question';
export * from './auth';
