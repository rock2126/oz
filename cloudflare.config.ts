export default {
  worker: {
    name: "onezero-docs",
    entrypoint: "./scripts/worker.mjs",
    compatibilityDate: "2026-12-22",
    domains: ["docs.vtstrade.com"],
    workersDev: false,
    previewUrls: false,
    assets: { htmlHandling: "none", runWorkerFirst: true },
    env: {
      ASSETS: { type: "assets" },
      DOCS_PASSWORD: { type: "secret" },
    },
    observability: { enabled: true },
  },
};
