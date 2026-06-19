import { APP_NAME } from '@tarso/shared';

export default function HomePage() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center gap-4 p-8 text-center">
      <h1 className="text-4xl font-bold tracking-tight">{APP_NAME}</h1>
      <p className="max-w-md text-gray-500">
        Plataforma de estudos para concursos públicos do Distrito Federal.
      </p>
      <span className="rounded-full bg-green-100 px-3 py-1 text-sm font-medium text-green-700">
        Fundação M0 — ambiente operacional
      </span>
    </main>
  );
}
