/**
 * THE CONTRACT A CLIENT WAS MADE FROM: a 16-hex hash of
 * `clients/openapi.json`, the developer document every generated half comes from, stamped into the SDK's manifest
 * (`typescript/package.json` `vecsnap.contract`) by VecSnap's generator, so the PUBLISHED SDK says
 * which API it speaks (`npm view @vecsnap/sdk vecsnap.contract`). One reading, for its four readers:
 *
 *   - the generator writes it (`withContract`);
 *   - `check:clients-drift` holds the committed stamp to the committed document (a hand edit, or a regeneration that
 *     skipped the stamp, is red);
 *   - `release.mjs check` refuses to pack an SDK whose stamp is not its document's (`contractRefusal`);
 *   - VecSnap's release status says whether npm serves this tree's contract.
 *
 * A stamp, never a version: the API grows between releases of the clients, and the registry's stamp is how a maintainer
 * learns the clients fell behind their API.
 */
import { createHash } from "node:crypto";

/** The manifest field the stamp lives under: `{ "vecsnap": { "contract": "<16 hex>" } }`. */
export const CONTRACT_FIELD = "vecsnap";

/** The contract of a developer document's TEXT, as committed (its bytes: the generator writes it one way). */
export function contractOf(documentText) {
  return createHash("sha256").update(documentText).digest("hex").slice(0, 16);
}

/** The contract a manifest's text is stamped with, or null (an unstamped one: 0.1.0, published before the stamp). */
export function stampedContract(manifestText) {
  try {
    const contract = JSON.parse(manifestText)?.[CONTRACT_FIELD]?.contract;
    return typeof contract === "string" ? contract : null;
  } catch {
    return null;
  }
}

/** A manifest's text stamped with `contract`, every other field and its order kept (two-space JSON, a final newline). */
export function withContract(manifestText, contract) {
  const manifest = JSON.parse(manifestText);
  manifest[CONTRACT_FIELD] = { ...(manifest[CONTRACT_FIELD] ?? {}), contract };
  return `${JSON.stringify(manifest, null, 2)}\n`;
}

/** Why a manifest's stamp is not its document's, or null when it is. */
export function contractRefusal(manifestText, documentText) {
  const stamped = stampedContract(manifestText);
  const contract = contractOf(documentText);
  if (stamped === contract) return null;
  return `the SDK's manifest says contract ${stamped ?? "none"}, its openapi.json is ${contract}: run \`npm --prefix web run gen:clients\` and commit both`;
}
