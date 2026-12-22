// Build Output v1 for cf deploy --prebuilt. No bundler is needed for a single ES module.
import { cp, mkdir, rm, writeFile, access } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import config from "../cloudflare.config.ts";

process.chdir(fileURLToPath(new URL("../", import.meta.url)));
const { entrypoint, ...worker } = config.worker;
const root = ".cloudflare/output/v1";
const dest = root + "/workers/default";
await access("dist/site/index.html");
await access(entrypoint);
await rm(root, { recursive: true, force: true });
await mkdir(dest + "/bundle", { recursive: true });
await cp(entrypoint, dest + "/bundle/worker.mjs");
await cp("dist/site", dest + "/assets", { recursive: true });
await writeFile(root + "/config.json", JSON.stringify({
  producer: { name: "onezero-docs", version: "1.0.0" },
  buildContext: { isPreview: false },
}));
await writeFile(dest + "/worker.config.json", JSON.stringify({
  ...worker,
  manifest: { type: "complete", mainModule: "worker.mjs", modules: { "worker.mjs": { type: "esm" } } },
}));
