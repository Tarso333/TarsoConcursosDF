import { z } from 'zod';
import { planSchema, roleSchema } from './enums';

/** Cadastro de novo usuário (M2). */
export const registerSchema = z.object({
  nome: z.string().trim().min(2).max(120),
  email: z.string().email().toLowerCase(),
  senha: z.string().min(8).max(100),
});
export type RegisterInput = z.infer<typeof registerSchema>;

/** Login (M2). */
export const loginSchema = z.object({
  email: z.string().email().toLowerCase(),
  senha: z.string().min(1),
});
export type LoginInput = z.infer<typeof loginSchema>;

/** Usuário autenticado exposto ao cliente (nunca inclui hash de senha). */
export const authUserSchema = z.object({
  id: z.string(),
  nome: z.string(),
  email: z.string().email(),
  role: roleSchema,
  plano: planSchema,
});
export type AuthUser = z.infer<typeof authUserSchema>;

/** Resposta de autenticação: access token + usuário (refresh vai em cookie httpOnly). */
export const authResponseSchema = z.object({
  accessToken: z.string(),
  user: authUserSchema,
});
export type AuthResponse = z.infer<typeof authResponseSchema>;
