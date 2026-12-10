import { defineConfig } from "vitest/config";

export default defineConfig({ test: { setupFiles: ["@withturnstile/select/vitest-setup"] } });
