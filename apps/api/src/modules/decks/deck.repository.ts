import { prisma } from '@tarso/db';
import { UserOwnedRepository } from '../../lib/repository';

/**
 * Repositório de Decks — implementação de referência do padrão de ownership.
 * Servirá ao módulo de Flashcards (M6). Todo acesso é escopado por userId.
 */
export class DeckRepository extends UserOwnedRepository {
  list() {
    return prisma.deck.findMany({
      where: this.ownedWhere({ deletedAt: null }),
      orderBy: { createdAt: 'desc' },
    });
  }

  findById(id: string) {
    return prisma.deck.findFirst({
      where: this.ownedWhere({ id, deletedAt: null }),
    });
  }

  create(data: { nome: string; descricao?: string; subjectId?: string; topicId?: string }) {
    return prisma.deck.create({
      data: { ...data, userId: this.userId },
    });
  }

  /** Soft delete escopado: nunca apaga deck de outro usuário. */
  softDelete(id: string) {
    return prisma.deck.updateMany({
      where: this.ownedWhere({ id }),
      data: { deletedAt: new Date() },
    });
  }
}
