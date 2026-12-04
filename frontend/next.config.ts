import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  output: "standalone",
  eslint: {
    // Ignore lint during docker/production build (run in dedicated CI lint stage instead)
    ignoreDuringBuilds: true,
  },
};

export default nextConfig;
