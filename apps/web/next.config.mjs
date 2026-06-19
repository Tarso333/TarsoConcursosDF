/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  // Pacotes internos que shipam TypeScript source precisam ser transpilados.
  transpilePackages: ['@tarso/shared'],
  // Lint é uma etapa dedicada do pipeline (turbo lint / CI), não acoplada ao build.
  eslint: { ignoreDuringBuilds: true },
};

export default nextConfig;
