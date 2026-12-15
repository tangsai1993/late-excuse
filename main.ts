// Entrypoint: the excuse lives in main.py; run it from beside this file
// so the grader's working directory does not matter.
import { execFileSync } from "node:child_process";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
execFileSync("python3", [join(here, "main.py")], { stdio: "inherit" });
console.log("excuse delivered, alarm undefeated");
