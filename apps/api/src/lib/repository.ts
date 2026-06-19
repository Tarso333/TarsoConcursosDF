/**
 * Base de repositório para entidades de propriedade do usuário.
 *
 * Centraliza o escopo obrigatório por `userId` (ADR-007): qualquer filtro
 * construído por aqui carrega o `userId` do dono, e ele **sobrescreve** qualquer
 * `userId` que venha nos filtros adicionais — impossível um usuário acessar
 * dados de outro por engano ou por entrada maliciosa.
 *
 * Repositórios concretos (ex.: DeckRepository) estendem esta classe e são o
 * único ponto do sistema autorizado a tocar o Prisma para dados de usuário.
 */
export abstract class UserOwnedRepository {
  constructor(protected readonly userId: string) {}

  /** Mescla filtros adicionais com o escopo de propriedade (userId tem prioridade). */
  protected ownedWhere<T extends Record<string, unknown>>(
    where?: T,
  ): T & { userId: string } {
    return { ...(where ?? ({} as T)), userId: this.userId };
  }
}
