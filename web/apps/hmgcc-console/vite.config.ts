import { resolve } from "node:path";
import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

export default defineConfig({
  plugins: [react()],
  resolve: {
    alias: {
      "@hmgcc/ic-ui-theme": resolve(__dirname, "../../packages/ic-ui-theme/src/index.ts"),
    },
  },
  server: {
    host: "127.0.0.1",
    port: 3088,
    proxy: {
      "/api": {
        target: "http://127.0.0.1:8788",
        changeOrigin: false,
      },
    },
  },
});
