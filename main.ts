// One-line excuse for the make.fun late-excuse bounty, pure Node:
// the grader's node image has no python3, so no shelling out.
// Writes entry.txt into the output directory and prints the line.
import { mkdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const excuse =
  "Sorry I'm late — my alarm went off, I negotiated with it, " +
  "and it won on a technicality.";

if (excuse.length < 1 || excuse.length > 140) {
  throw new Error("excuse must fit on one line of at most 140 chars");
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, "entry.txt"), excuse, "utf8");
console.log(excuse);
console.log("negotiation concluded: alarm 1, human 0");
