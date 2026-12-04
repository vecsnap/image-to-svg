#!/usr/bin/env node
/**
 * The packages' release (the maintainers' notes: VecSnap's own repository): each package BUILT, PACKED, and proven AS PUBLISHED —
 * the packed files installed into an empty folder and run there, never the sources beside them — then published.
 *
 *   node release.mjs check [npm|pypi]   build, pack and prove (both registries when none is named)
 *   node release.mjs live               is every operation and event the clients call served by the live API?
 *   node release.mjs publish npm        live, check npm, then each package as `npmRoute` decides: the SDK
 *                                               first, then the CLI that depends on it
 *   node release.mjs publish pypi       live, check pypi, then upload the Python files PyPI lacks
 *
 * A client is never published ahead of its API (`live`: the production API's own document must serve all it calls), and
 * the SDK never packed with a contract stamp unlike its document's (`contract.mjs`).
 * A version its registry SERVES is skipped — and refused when its files there differ from these (a change nobody
 * versioned; PyPI's `--check-url` refuses the same). A new version is a new `version`
 * in its own manifest (`typescript/package.json`, `cli/package.json`, `python/pyproject.toml`), and the CLI's dependency
 * on the SDK names the SDK's version.
 *
 * It runs in the PUBLIC repository `vecsnap/image-to-svg` (exported there from VecSnap's source with this folder), so
 * it reads nothing outside this folder: the workflow is that repository's
 * `.github/workflows/publish.yml`, and every path here is this folder's.
 *
 * npm's releases are STAGED: the workflow
 * (the public repository's `publish.yml`, trusted publishing — GitHub's identity token, its publisher allowing
 * `npm stage publish` alone) stages a new version, and it goes live only when a maintainer approves it on npmjs.com with
 * 2FA — a stolen workflow identity can stage, never ship. A re-run while a version waits is refused by npm (a version is
 * staged once; which ones wait, the run cannot ask — `npm stage list` needs a signed-in maintainer). The CLI is HELD
 * while the SDK version it depends on is not live: staged by the run after that approval, so npm never serves a CLI
 * whose SDK it cannot install. All of it is `npmRoute` (each package's decision) and `sendNpm` (the order: every refusal
 * and comparison before anything is sent). A maintainer's own machine does one thing: the FIRST upload of a package npm has never held (npm links a
 * package to its workflow only once it exists), direct, from a terminal they type in. PyPI only from the workflow, live on its run
 * (PyPI has no staging). The build's TypeScript is this folder's own (`package.json`, its lock beside it), so
 * `npm ci` in this folder comes first.
 */
import { execFileSync, spawnSync } from "node:child_process";
import { appendFileSync, chmodSync, existsSync, mkdirSync, mkdtempSync, readFileSync, readdirSync, realpathSync, rmSync, symlinkSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, relative } from "node:path";
import { fileURLToPath } from "node:url";

import { contractRefusal } from "./contract.mjs";

const CLIENTS = dirname(fileURLToPath(import.meta.url));
/** The production site whose API the clients call, unless `VECSNAP_APP_URL` names another — held equal to the site's
 * own value by a test in VecSnap's source (this file runs in the public repository, where the site's files are not). */
export const PRODUCTION_APP_URL = "https://vecsnap.com";
const TSC = join(CLIENTS, "node_modules", "typescript", "bin", "tsc");

/** The npm packages, in publishing order: the CLI depends on the SDK, so the SDK is on the registry first. */
const NPM = [
  { dir: "typescript", check: proveSdk },
  { dir: "cli", check: proveCli },
];
/** npm's first version that STAGES (`npm stage publish`; it also publishes with GitHub's identity token, from 11.5.1). */
export const NPM_STAGE_FROM = [11, 15, 0];
/** npm's own registry: the one every npm call here that reaches a registry asks and sends to. */
const NPM_REGISTRY = "https://registry.npmjs.org/";
/** What npm lists for a NEW package while it processes its first upload, or while its first version is staged: no version. */
const PLACEHOLDER = "0.0.0-stage";
/** What a published npm package may hold: its build, its README, its manifest — never its sources or tests. */
const PACKED = /^(dist\/.+\.(js|d\.ts)|README\.md|package\.json)$/;

const manifest = (dir) => JSON.parse(readFileSync(join(CLIENTS, dir, "package.json"), "utf8"));
/**
 * The flags that pin npm to `NPM_REGISTRY`, whatever a machine's `.npmrc` maps: `--registry`, and each of our scopes —
 * a scope's own mapping (`@vecsnap:registry=…`) wins over `--registry` alone, and a mirror's 404 would read as "a new
 * package" and send a version past staging.
 */
export const REGISTRY = [
  "--registry", NPM_REGISTRY,
  ...[...new Set(NPM.map(({ dir }) => manifest(dir).name).filter((name) => name.startsWith("@")).map((name) => name.split("/")[0]))]
    .map((scope) => `--${scope}:registry=${NPM_REGISTRY}`), // one word: npm parses no other form
];
const say = (line) => console.log(line);

function sh(command, args, options = {}) {
  return execFileSync(command, args, { encoding: "utf8", stdio: ["ignore", "pipe", "inherit"], ...options });
}

/** The two npm packages, compiled from their sources into `dist/`; the CLI against the SDK just built, as it will be installed. */
function buildNpm() {
  if (!existsSync(TSC)) throw new Error(`no TypeScript at ${relative(process.cwd(), TSC)}: run \`npm ci\` in this folder first`);
  const sdk = manifest("typescript");
  const cli = manifest("cli");
  // The CLI is built (and published) against THIS SDK: its range must name the SDK's version, or the CLI on the
  // registry would install an SDK it was never built with.
  if (cli.dependencies?.[sdk.name] !== `^${sdk.version}`) {
    throw new Error(`cli/package.json depends on ${sdk.name} ${cli.dependencies?.[sdk.name]}; the SDK is ${sdk.version} — make it ^${sdk.version}`);
  }
  for (const { dir } of NPM) rmSync(join(CLIENTS, dir, "dist"), { recursive: true, force: true });
  sh(process.execPath, [TSC, "-p", "tsconfig.json"], { cwd: join(CLIENTS, "typescript") });
  // The SDK where the CLI's build looks for it, as an install would put it — that link alone removed after, whatever
  // happens (a `node_modules` someone installed there stays).
  const link = join(CLIENTS, "cli", "node_modules", ...sdk.name.split("/"));
  mkdirSync(dirname(link), { recursive: true });
  rmSync(link, { recursive: true, force: true });
  symlinkSync(relative(dirname(link), join(CLIENTS, "typescript")), link, "dir");
  try {
    sh(process.execPath, [TSC, "-p", "tsconfig.json"], { cwd: join(CLIENTS, "cli") });
  } finally {
    rmSync(link, { force: true });
    for (const dir of [dirname(link), join(CLIENTS, "cli", "node_modules")]) if (readdirSync(dir).length === 0) rmSync(dir, { recursive: true });
  }
  chmodSync(join(CLIENTS, "cli", "dist", "main.js"), 0o755);
}

/** Each package packed as npm will publish it; its files held to `PACKED`. Returns the tarballs, in publishing order. */
function packNpm(out) {
  return NPM.map(({ dir }) => {
    const [packed] = JSON.parse(sh("npm", ["pack", "--json", "--pack-destination", out], { cwd: join(CLIENTS, dir) }));
    const stray = packed.files.map((file) => file.path).filter((path) => !PACKED.test(path));
    if (stray.length > 0) throw new Error(`${packed.name} would publish ${stray.join(", ")}`);
    if (!packed.files.some((file) => file.path === "dist/index.d.ts" || file.path === "dist/main.js")) throw new Error(`${packed.name} packs no build`);
    return { dir, name: packed.name, version: packed.version, tarball: join(out, packed.filename) };
  });
}

/** The SDK as installed: its entry point loads in plain Node and exports what the docs import, its types beside it. */
function proveSdk(home) {
  const probe = join(home, "probe.mjs");
  writeFileSync(
    probe,
    [
      `import { VecSnap, VecSnapError, verifyWebhook, signWebhook, WebhookVerificationError } from "${manifest("typescript").name}";`,
      `for (const [name, value] of Object.entries({ VecSnap, VecSnapError, verifyWebhook, signWebhook, WebhookVerificationError }))`,
      `  if (typeof value !== "function") throw new Error(name + " is not exported");`,
      `new VecSnap({ apiKey: "vs_test_probe" });`,
    ].join("\n"),
  );
  sh(process.execPath, [probe], { cwd: home });
  const types = join(home, "node_modules", ...manifest("typescript").name.split("/"), "dist", "index.d.ts");
  if (!existsSync(types)) throw new Error("the installed SDK has no types");
}

/** The CLI as installed: `npx vecsnap --help` prints its usage and exits 0, with the SDK it installed. On any other exit,
 * what it printed is the error (a missing module, a bad shebang), never only "Command failed". */
function proveCli(home) {
  const help = spawnSync(join(home, "node_modules", ".bin", "vecsnap"), ["--help"], { cwd: home, encoding: "utf8" });
  if (help.status !== 0) throw new Error(`the installed vecsnap --help exited ${help.status ?? help.error}:\n${help.stdout}${help.stderr}`);
}

/** Both npm packages built, packed into `out` and proven; returns their tarballs, in publishing order. */
function checkNpm(out) {
  // The SDK says the contract it was made from (`contract.mjs`): never packed with a stamp unlike its document's, so npm
  // never serves an SDK that misnames its API.
  const refused = contractRefusal(readFileSync(join(CLIENTS, "typescript", "package.json"), "utf8"), readFileSync(join(CLIENTS, "openapi.json"), "utf8"));
  if (refused) throw new Error(refused);
  buildNpm();
  const packages = packNpm(out);
  // An empty folder installs the TARBALLS, offline: what a developer's `npm install` gets, never the sources.
  const home = join(out, "home");
  mkdirSync(home);
  writeFileSync(join(home, "package.json"), JSON.stringify({ name: "probe", private: true, type: "module" }));
  sh("npm", ["install", "--offline", "--no-audit", "--no-fund", "--no-package-lock", ...packages.map((p) => p.tarball)], { cwd: home });
  for (const { name, version, dir } of packages) {
    NPM.find((p) => p.dir === dir).check(home);
    say(`✓ ${name}@${version}: packed, installed and run`);
  }
  return packages;
}

/** The Python package built into `out` (wheel and sdist), its wheel installed alone into a fresh environment and imported; returns its files. */
function checkPypi(out) {
  const python = join(CLIENTS, "python");
  sh("uv", ["build", "--quiet", "--out-dir", out], { cwd: python });
  const files = readdirSync(out).map((file) => join(out, file));
  const wheel = files.find((file) => file.endsWith(".whl"));
  if (!wheel || !files.some((file) => file.endsWith(".tar.gz"))) throw new Error(`uv build made ${readdirSync(out).join(", ")}`);
  const probe = "import vecsnap; vecsnap.VecSnap(api_key='vs_test_probe'); assert callable(vecsnap.verify_webhook)";
  sh("uv", ["run", "--isolated", "--no-project", "--with", wheel, "python", "-c", probe], { cwd: out });
  say(`✓ vecsnap ${pyprojectVersion()} (PyPI): built, installed and imported`);
  return files;
}

function pyprojectVersion() {
  return /^version = "([^"]+)"/m.exec(readFileSync(join(CLIENTS, "python", "pyproject.toml"), "utf8"))?.[1];
}

/**
 * Every version npm SERVES of a package, in one call (`REGISTRY`) — `[]` when it holds none (`npm view`'s 404); any
 * other failure stops the run. A version still staged is not served, and npm's `PLACEHOLDER` is no version.
 */
function npmServes(name) {
  try {
    // Nothing printed: a package with no version left (all unpublished, or its first still processing) serves none.
    const printed = sh("npm", ["view", name, "versions", "--json", ...REGISTRY], { stdio: ["ignore", "pipe", "pipe"] }).trim();
    if (printed === "") return [];
    const versions = JSON.parse(printed);
    return (Array.isArray(versions) ? versions : [versions]).filter((version) => version !== PLACEHOLDER);
  } catch (error) {
    if (/E404/.test(String(error.stderr))) return [];
    throw error;
  }
}

/** Every file of a tarball, by its path inside the package, as bytes. */
function unpacked(tarball, into) {
  mkdirSync(into, { recursive: true });
  sh("tar", ["-xzf", tarball, "-C", into]);
  const files = new Map();
  const walk = (dir) => {
    for (const entry of readdirSync(dir, { withFileTypes: true })) {
      const path = join(dir, entry.name);
      if (entry.isDirectory()) walk(path);
      else files.set(relative(into, path), readFileSync(path));
    }
  };
  walk(into);
  return files;
}

/**
 * A version npm holds is never published again — but it must hold THESE files: the same version with different files
 * is a change nobody versioned, refused by name (PyPI's `--check-url` refuses the same). Files, not the tarball's hash:
 * two npm versions may compress the same files differently.
 */
function sameAsNpm({ name, version, tarball }, out) {
  const theirs = join(out, "registry", name);
  mkdirSync(theirs, { recursive: true });
  const [fetched] = JSON.parse(sh("npm", ["pack", `${name}@${version}`, "--json", "--pack-destination", theirs, ...REGISTRY]));
  const a = unpacked(tarball, join(out, "mine", name));
  const b = unpacked(join(theirs, fetched.filename), join(out, "theirs", name));
  const differ = [...new Set([...a.keys(), ...b.keys()])].filter((path) => !(a.has(path) && b.has(path) && a.get(path).equals(b.get(path))));
  if (differ.length > 0) {
    throw new Error(`${name}@${version} is on npm with other files (${differ.slice(0, 5).join(", ")}): raise its version to publish the change`);
  }
}

/**
 * The API these clients call is LIVE: every operation in their document (`openapi.json`, method and path) and
 * every webhook event is in the document the production API serves now (`GET /api/v1/openapi`). A client published
 * ahead of its API's release would call what answers 404 — the release goes first (`product-deploy`).
 */
async function apiIsLive() {
  const url = new URL("/api/v1/openapi", process.env.VECSNAP_APP_URL || PRODUCTION_APP_URL).href;
  const res = await fetch(url, { signal: AbortSignal.timeout(20_000), headers: { "cache-control": "no-store" } });
  if (!res.ok) throw new Error(`${url} answered ${res.status}: the live API's document is needed before publishing`);
  const live = await res.json();
  const ours = JSON.parse(readFileSync(join(CLIENTS, "openapi.json"), "utf8"));
  const METHODS = ["get", "put", "post", "patch", "delete"];
  const missing = [
    ...Object.entries(ours.paths ?? {}).flatMap(([path, item]) =>
      METHODS.filter((m) => item[m] && !live.paths?.[path]?.[m]).map((m) => `${m.toUpperCase()} ${path}`),
    ),
    ...Object.keys(ours.webhooks ?? {}).filter((event) => !live.webhooks?.[event]).map((event) => `the event ${event}`),
  ];
  if (missing.length > 0) throw new Error(`the live API (${url}) does not serve ${missing.join(", ")} yet: release it first (product-deploy)`);
  say(`✓ every operation and event the clients call is live (${url})`);
}

/** Whether version `a` comes before `b` (both `[major, minor, patch]`). */
function before(a, b) {
  const i = a.findIndex((part, j) => part !== b[j]);
  return i >= 0 && a[i] < b[i];
}

/**
 * Why this npm (`npm --version`, e.g. `11.19.0`) cannot stage — or null when it can. A prerelease comes BEFORE its
 * release (`11.15.0-rc.0` < `11.15.0`, semver), so the floor's own prerelease cannot. Asked first, before any build.
 */
export function stageRefusal(npm) {
  const [release, prerelease] = npm.trim().split("-");
  const parts = release.split(".").map(Number);
  const atFloor = parts.every((part, i) => part === NPM_STAGE_FROM[i]);
  if (!before(parts, NPM_STAGE_FROM) && !(atFloor && prerelease !== undefined)) return null;
  return `npm ${npm.trim()} cannot stage (npm stage publish): ${NPM_STAGE_FROM.join(".")} or later — the workflow's node (gate-setup) brings it`;
}

/** @typedef {{ action?: "compare" | "stage" | "hold" | "publish", waitsFor?: string[], refuse?: string }} Route */

/**
 * What `publish npm` does with one package — the ONE decision, pure (a test in VecSnap's source holds every
 * case). `ci`: the workflow (its npm can stage: `stageRefusal`, asked first); `versionOnNpm` / `packageOnNpm`: whether npm serves
 * this version / any version of the package; `keyboard`: a person can answer npm's prompts (an interactive
 * terminal, never a script's shell — npm's browser sign-in and 2FA wait there for a key nobody can press); `waitsFor`: the packages of
 * this run it depends on at a version npm does not serve yet (the CLI on a new SDK).
 *
 * Returns `{ action: "compare" }` (on npm: the same files, or refused), `{ action: "stage" }` (the workflow: live once
 * a maintainer approves), `{ action: "hold", waitsFor }` (the workflow: staged by the run after its dependencies are
 * approved — never live before them), `{ action: "publish" }` (a maintainer's machine: a package's FIRST upload), or
 * `{ refuse: "<why>" }`.
 *
 * @param {{ name: string, version: string, ci: boolean, versionOnNpm: boolean,
 *   packageOnNpm: boolean, keyboard: boolean, waitsFor?: string[] }} facts
 * @returns {Route}
 */
export function npmRoute({ name, version, ci, versionOnNpm, packageOnNpm, keyboard, waitsFor = [] }) {
  if (versionOnNpm) return { action: "compare" };
  if (ci) {
    if (!packageOnNpm) {
      return { refuse: `${name} is new to npm: its first upload is a maintainer's, from their own machine — the workflow can only stage a package whose trusted publisher names it` };
    }
    if (waitsFor.length > 0) return { action: "hold", waitsFor };
    return { action: "stage" };
  }
  if (packageOnNpm) {
    return { refuse: `${name}@${version} is a new version of a package npm holds: the workflow stages it (vecsnap/image-to-svg → Actions → publish → Run workflow, from main), never from a local machine` };
  }
  if (!keyboard) {
    return { refuse: `${name} is new to npm: its first upload is a maintainer's, from a terminal they type in (npm signs in and asks for 2FA there) — run \`node release.mjs publish npm\` in Terminal` };
  }
  return { action: "publish" };
}

/**
 * Every package's route from what npm serves — the facts `npmRoute` decides on, pure (`served`: each package's served
 * versions; `dependencies`: each package's dependency names, from its manifest). `waitsFor`: the packages of this run a
 * package depends on at a version npm does not serve yet — the CLI on a new SDK.
 *
 * @template {{ name: string, version: string }} Package
 * @param {{ packages: Package[], served: Record<string, string[]>, dependencies: Record<string, string[]>, ci: boolean,
 *   keyboard: boolean }} facts
 * @returns {(Route & { pkg: Package })[]}
 */
export function npmRoutes({ packages, served, dependencies, ci, keyboard }) {
  return packages.map((pkg) => {
    const versions = served[pkg.name] ?? [];
    const waitsFor = (dependencies[pkg.name] ?? [])
      .map((name) => packages.find((other) => other.name === name))
      .filter((other) => other && !(served[other.name] ?? []).includes(other.version))
      .map((other) => `${other.name}@${other.version}`);
    const facts = { ...pkg, ci, versionOnNpm: versions.includes(pkg.version), packageOnNpm: versions.length > 0, keyboard, waitsFor };
    return { pkg, ...npmRoute(facts) };
  });
}

/**
 * Carries out the routes, in publishing order, through `io` (`compare`, `stage`, `publish`, `say`, `note` — the run
 * page's summary; injected, so its tests see the order): any refusal before ANYTHING is sent, then every version npm
 * holds compared before anything is sent — no refusal or mismatch is found after a package was sent. A SEND that fails
 * midway (a network error, a 2FA timeout) can leave the first package out and the next not: the run fails naming it,
 * and a re-run finishes — the one sent is then served (compared, skipped).
 * Every package is noted the moment it is staged, held or refused by npm — a stage npm refuses (already waiting for
 * approval) does not stop the others being noted; the run then fails with it. An action it does not know is refused,
 * never published.
 */
export function sendNpm(routes, io) {
  const refused = routes.filter((route) => route.refuse);
  if (refused.length > 0) throw new Error(refused.map((route) => route.refuse).join("\n"));
  const unknown = routes.filter((route) => !["compare", "hold", "stage", "publish"].includes(route.action));
  if (unknown.length > 0) throw new Error(`no route for ${unknown.map((route) => `${route.pkg.name} (${route.action})`).join(", ")}`);
  for (const route of routes) if (route.action === "compare") io.compare(route.pkg);
  const failed = [];
  for (const { pkg, action, waitsFor } of routes) {
    const spec = `${pkg.name}@${pkg.version}`;
    if (action === "compare") {
      io.say(`– ${spec} is on npm already, the same files: skipped`);
      io.note(`- \`${spec}\` live already, the same files — skipped.`);
    } else if (action === "hold") {
      io.say(`… ${spec} held: it depends on ${waitsFor.join(", ")}, not live yet`);
      io.note(`- \`${spec}\` HELD — it depends on \`${waitsFor.join("`, `")}\`, not live yet: approve that, then run the workflow again.`);
    } else if (action === "stage") {
      try {
        io.stage(pkg);
      } catch (error) {
        failed.push(`${spec}: ${error.message}`);
        io.note(`- \`${spec}\` NOT STAGED — npm refused it (the log says why): if it is already waiting for your approval, approve it, then run again.`);
        continue;
      }
      io.say(`✓ ${spec} staged: live once approved on npmjs.com (Staged Packages)`);
      io.note(`- \`${spec}\` STAGED — live once you approve it: npmjs.com → the package → **Staged Packages** → **Approve** (2FA). Until then a re-run is refused by npm (a version is staged once).`);
    } else {
      io.publish(pkg);
      io.say(`✓ ${spec} published (a new package: npm shows a ${PLACEHOLDER} placeholder for a minute or two)`);
    }
  }
  if (failed.length > 0) throw new Error(`npm refused to stage ${failed.join("; ")}`);
}

async function publishNpm(out) {
  const ci = Boolean(process.env.GITHUB_ACTIONS);
  // The workflow's npm first: an npm that cannot stage refuses in the first second, before the API is asked or anything built.
  const cannot = ci && stageRefusal(sh("npm", ["--version"]));
  if (cannot) throw new Error(cannot);
  const keyboard = Boolean(process.stdin.isTTY && process.stdout.isTTY);
  await apiIsLive();
  const packages = checkNpm(out);
  const routes = npmRoutes({
    packages,
    served: Object.fromEntries(packages.map((pkg) => [pkg.name, npmServes(pkg.name)])),
    dependencies: Object.fromEntries(packages.map((pkg) => [pkg.name, Object.keys(manifest(pkg.dir).dependencies ?? {})])),
    ci,
    keyboard,
  });
  let noted = false;
  sendNpm(routes, {
    compare: (pkg) => sameAsNpm(pkg, out),
    stage: ({ tarball }) => sh("npm", ["stage", "publish", tarball, "--access", "public", ...REGISTRY], { stdio: "inherit" }),
    publish: ({ name, tarball }) => {
      // `npmRoute` never routes the workflow here; this refuses even if a later edit did.
      if (ci) throw new Error(`the workflow never publishes ${name} directly: it stages`);
      sh("npm", ["publish", tarball, "--access", "public", ...REGISTRY], { stdio: "inherit" });
    },
    say,
    note: (line) => {
      if (!process.env.GITHUB_STEP_SUMMARY) return;
      appendFileSync(process.env.GITHUB_STEP_SUMMARY, `${noted ? "" : "### npm\n\n"}${line}\n`);
      noted = true;
    },
  });
}

async function publishPypi(out) {
  if (!process.env.GITHUB_ACTIONS) throw new Error("PyPI is published from the workflow only (publish.yml): no token is ever typed for it");
  await apiIsLive();
  const files = checkPypi(out);
  // `--check-url`: a file the index already holds is skipped, so a repeated run uploads nothing twice.
  sh("uv", ["publish", "--trusted-publishing", "always", "--check-url", "https://pypi.org/simple/", ...files], { stdio: "inherit" });
}

const COMMANDS = {
  check: { "": (out) => (checkNpm(join(out, "npm")), checkPypi(join(out, "pypi"))), npm: checkNpm, pypi: checkPypi },
  live: { "": apiIsLive },
  publish: { npm: publishNpm, pypi: publishPypi },
};
// Run as a command only — imported (its tests), it does nothing. Real paths: a command run through a symlink still runs.
if (process.argv[1] && realpathSync(fileURLToPath(import.meta.url)) === realpathSync(process.argv[1])) {
  const [command, target = ""] = process.argv.slice(2);
  const run = COMMANDS[command]?.[target];
  if (!run) {
    console.error("usage: node release.mjs check [npm|pypi] | live | publish npm|pypi");
    process.exit(2);
  }
  // Every tarball, wheel and probe in one temporary folder, removed however the run ends.
  const out = mkdtempSync(join(tmpdir(), "vecsnap-clients-"));
  try {
    for (const dir of ["npm", "pypi"]) mkdirSync(join(out, dir));
    await run(target ? join(out, target) : out);
  } finally {
    rmSync(out, { recursive: true, force: true });
  }
}
