import { describe, it, expect } from 'vitest';
import { cn } from '../lib/utils';

describe('cn', () => {
  it('combina classes', () => {
    expect(cn('a', 'b')).toBe('a b');
  });

  it('resolve conflitos do tailwind (última vence)', () => {
    expect(cn('p-2', 'p-4')).toBe('p-4');
  });

  it('ignora valores falsy', () => {
    expect(cn('a', false, undefined, null, 'b')).toBe('a b');
  });
});
