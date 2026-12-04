/**
 * `vecsnap` — the CLI's whole behaviour, the SDK handed in (`main.ts` gives it `@vecsnap/sdk`; the tests a fake), so it is
 * tested without a network (https://vecsnap.com/docs/sdks/cli):
 *
 *     vecsnap logo.png                     → logo.svg beside it
 *     vecsnap logo.png -o out/mark.svg --max-colors 4 --format design
 *     vecsnap https://example.com/a.png    → a.svg
 *     vecsnap logo.png --json              → the conversion, as the API answered it
 *
 * The key comes from `VECSNAP_API_KEY` (a `vs_test_` key converts every image into a free sample). The exit code says
 * what went wrong: 0 done · 1 the API refused (its code printed) · 2 a wrong command · 3 the image ended without a result.
 */
export interface Sdk {
  vectorize(input: { file?: Uint8Array; url?: string; filename?: string; options?: { maxColors?: number } }, wait?: { timeoutMs?: number }): Promise<{
    id: string;
    status: string;
    files: Record<string, string>;
    result?: { anchorPoints?: number | null } | null;
    failure?: { message?: string } | null;
  }>;
  download(result: { files: Record<string, string> }, format?: string): Promise<Uint8Array>;
}

export interface Io {
  readFile(path: string): Promise<Uint8Array>;
  writeFile(path: string, bytes: Uint8Array): Promise<void>;
  out(line: string): void;
  err(line: string): void;
}

export const USAGE = `Usage: vecsnap <image or https URL> [-o <file.svg>] [--max-colors <2-24>] [--format web|design] [--json]

Turns an image into a clean SVG. Set VECSNAP_API_KEY first (vecsnap.com/app/developers): a vs_test_ key is free.`;

/** The formats `--format` may name: what every result offers (https://vecsnap.com/docs/formats-and-downloads). A typo is refused BEFORE a credit is spent. */
export const FORMATS = ["web", "design"] as const;

export interface Parsed {
  input: string;
  output: string | null;
  maxColors: number | null;
  format: string;
  json: boolean;
}

/** The command line, or the sentence that says what is wrong with it. */
export function parse(args: readonly string[]): Parsed | { error: string } {
  const parsed: Parsed = { input: "", output: null, maxColors: null, format: "web", json: false };
  for (let i = 0; i < args.length; i++) {
    const arg = args[i]!;
    // An option's value: the next word, never another option (`-o --json` is a mistake, not a file named "--json").
    const value = () => {
      const next = args[i + 1];
      if (next === undefined || next.startsWith("-")) return null;
      i += 1;
      return next;
    };
    if (arg === "-o" || arg === "--output" || arg === "--max-colors" || arg === "--format") {
      const given = value();
      if (given === null) return { error: `${arg} needs a value` };
      if (arg === "--max-colors") parsed.maxColors = Number(given);
      else if (arg === "--format") parsed.format = given;
      else parsed.output = given;
    }
    else if (arg === "--json") parsed.json = true;
    else if (arg === "-h" || arg === "--help") return { error: "" };
    else if (arg.startsWith("-")) return { error: `unknown option ${arg}` };
    else if (parsed.input) return { error: "one image at a time" };
    else parsed.input = arg;
  }
  if (!parsed.input) return { error: "which image?" };
  if (!(FORMATS as readonly string[]).includes(parsed.format)) return { error: `--format is ${FORMATS.join(" or ")}` };
  if (parsed.maxColors !== null && !(Number.isInteger(parsed.maxColors) && parsed.maxColors >= 2 && parsed.maxColors <= 24)) {
    return { error: "--max-colors is a whole number from 2 to 24" };
  }
  if (!parsed.output && parsed.json) return parsed;
  if (!parsed.output) parsed.output = svgNameFor(parsed.input);
  return parsed;
}

/** `logo.png` → `logo.svg`; a URL's last segment the same way. */
export function svgNameFor(input: string): string {
  const name = /^https?:\/\//.test(input) ? (new URL(input).pathname.split("/").pop() || "image") : input;
  return name.replace(/\.[A-Za-z0-9]+$/, "") + ".svg";
}

export async function run(args: readonly string[], sdk: () => Sdk, io: Io): Promise<number> {
  const parsed = parse(args);
  if ("error" in parsed) {
    if (parsed.error) io.err(`vecsnap: ${parsed.error}`);
    io.err(USAGE);
    return parsed.error ? 2 : 0;
  }
  try {
    const client = sdk();
    const remote = /^https?:\/\//.test(parsed.input);
    const result = await client.vectorize({
      ...(remote ? { url: parsed.input } : { file: await io.readFile(parsed.input), filename: parsed.input.split("/").pop()! }),
      ...(parsed.maxColors !== null ? { options: { maxColors: parsed.maxColors } } : {}),
    });
    if (parsed.json) io.out(JSON.stringify(result, null, 2));
    if (result.status !== "completed") {
      io.err(`vecsnap: ${parsed.input} ended without a result: ${result.failure?.message ?? result.status}`);
      return 3;
    }
    if (parsed.output) {
      await io.writeFile(parsed.output, await client.download(result, parsed.format));
      if (!parsed.json) io.out(`${parsed.output}  ${result.result?.anchorPoints ?? "?"} anchor points  (conversion ${result.id})`);
    }
    return 0;
  } catch (error) {
    const coded = error as { code?: string; message?: string; requestId?: string | null };
    io.err(`vecsnap: ${coded.code ? `${coded.code}: ` : ""}${coded.message ?? String(error)}${coded.requestId ? ` (request ${coded.requestId})` : ""}`);
    return coded.code === "missing_api_key" ? 2 : 1;
  }
}
