/**
 * Checking an event VecSnap sent your server — the Standard Webhooks scheme (https://www.standardwebhooks.com):
 *
 *     signed = `${webhook-id}.${webhook-timestamp}.${raw body}`
 *     webhook-signature: v1,<base64 HMAC-SHA256(base64-decode(secret after "whsec_"), signed)>  (space-separated, several
 *                        during a secret's roll — any one matching is enough)
 *
 * Web Crypto only: it runs in Node 18+, Deno, Bun, Cloudflare Workers and Vercel's edge alike. Pass the RAW body — the
 * bytes as they arrived, before any JSON parsing — or the signature cannot match.
 */
import type { WebhookEvent } from "./generated/types.gen.ts";

/** How far `webhook-timestamp` may be from now: the reference libraries' five minutes, either way. */
export const WEBHOOK_TOLERANCE_SECONDS = 5 * 60;

export class WebhookVerificationError extends Error {
  readonly name = "WebhookVerificationError";
  readonly reason: "missing_headers" | "malformed_timestamp" | "stale" | "bad_signature" | "bad_secret";
  constructor(reason: WebhookVerificationError["reason"], message: string) {
    super(message);
    this.reason = reason;
  }
}

type HeaderSource = Headers | Record<string, string | string[] | undefined>;

/** A header by its name, whatever case the framework kept it in (a `Headers`, or a plain object: `Webhook-Id`, `webhook-id`). */
function header(headers: HeaderSource, name: string): string | null {
  if (typeof (headers as Headers).get === "function") return (headers as Headers).get(name);
  const entry = Object.entries(headers as Record<string, string | string[] | undefined>).find(([key]) => key.toLowerCase() === name);
  const value = entry?.[1];
  return Array.isArray(value) ? (value[0] ?? null) : (value ?? null);
}

function base64ToBytes(text: string): Uint8Array {
  const binary = atob(text);
  return Uint8Array.from(binary, (c) => c.charCodeAt(0));
}

function bytesToBase64(bytes: Uint8Array): string {
  let binary = "";
  for (const byte of bytes) binary += String.fromCharCode(byte);
  return btoa(binary);
}

/** Equal in constant time for equal lengths: no early exit a timing could read. */
function same(a: string, b: string): boolean {
  if (a.length !== b.length) return false;
  let diff = 0;
  for (let i = 0; i < a.length; i++) diff |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return diff === 0;
}

/** `v1,<base64>` of the event, signed with `secret` — what we send; your tests can sign their own events with it. */
export async function signWebhook(body: string, secret: string, id: string, timestamp: number): Promise<string> {
  const match = /^(?:v1,)?whsec_([A-Za-z0-9+/]+={0,2})$/.exec(secret.trim());
  if (!match) throw new WebhookVerificationError("bad_secret", "a webhook secret is whsec_ followed by base64");
  const key = await crypto.subtle.importKey("raw", base64ToBytes(match[1]!) as BufferSource, { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const mac = await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(`${id}.${timestamp}.${body}`));
  return `v1,${bytesToBase64(new Uint8Array(mac))}`;
}

/**
 * The event, once its signature and timestamp are checked — or a `WebhookVerificationError` saying why not.
 *
 *     const event = await verifyWebhook(rawBody, request.headers, process.env.VECSNAP_WEBHOOK_SECRET!);
 *     if (event.type === "conversion.completed") …   // dedupe on event.id: an event may come more than once
 */
export async function verifyWebhook(body: string, headers: HeaderSource, secret: string, now: Date = new Date()): Promise<WebhookEvent> {
  const id = header(headers, "webhook-id");
  const timestamp = header(headers, "webhook-timestamp");
  const signatures = header(headers, "webhook-signature");
  if (!id || !timestamp || !signatures) throw new WebhookVerificationError("missing_headers", "webhook-id, webhook-timestamp and webhook-signature are required");
  if (!/^\d{1,12}$/.test(timestamp)) throw new WebhookVerificationError("malformed_timestamp", "webhook-timestamp is not a number of seconds");
  if (Math.abs(Math.floor(now.getTime() / 1000) - Number(timestamp)) > WEBHOOK_TOLERANCE_SECONDS) {
    throw new WebhookVerificationError("stale", "webhook-timestamp is more than 5 minutes from now: a replay, or a clock to set");
  }
  const expected = await signWebhook(body, secret, id, Number(timestamp));
  if (!signatures.split(" ").some((signature) => same(signature, expected))) {
    throw new WebhookVerificationError("bad_signature", "no webhook-signature matches this secret: a forged event, or another endpoint's secret");
  }
  return JSON.parse(body) as WebhookEvent;
}
