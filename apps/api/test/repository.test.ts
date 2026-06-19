import { describe, it, expect } from 'vitest';
import { UserOwnedRepository } from '../src/lib/repository';

class TestRepo extends UserOwnedRepository {
  build(where?: Record<string, unknown>) {
    return this.ownedWhere(where);
  }
}

describe('UserOwnedRepository.ownedWhere', () => {
  it('injeta o userId do dono', () => {
    const repo = new TestRepo('user-1');
    expect(repo.build()).toEqual({ userId: 'user-1' });
    expect(repo.build({ id: 'deck-1' })).toEqual({ id: 'deck-1', userId: 'user-1' });
  });

  it('o userId do dono sobrescreve qualquer userId injetado nos filtros', () => {
    const repo = new TestRepo('user-1');
    expect(repo.build({ userId: 'atacante' })).toEqual({ userId: 'user-1' });
  });
});
