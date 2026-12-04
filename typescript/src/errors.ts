/**
 * Every refusal the API answers, as one error: its `code` (branch on it — every code is on vecsnap.com/docs/errors), its
 * HTTP `status`, the `message` for a person, and the `requestId` to quote if you write to us.
 */
export class VecSnapError extends Error {
  readonly name = "VecSnapError";
  readonly code: string;
  readonly status: number;
  readonly requestId: string | null;
  /** For 429 `rate_limited`: how many seconds to wait. */
  readonly retryAfter: number | null;
  /**
   * For a `vectorize` that stopped part way (`timeout`, a refusal while it waited): the conversion it made and the
   * idempotency key it sent. Call `vectorize` again with that key to pick the same conversion up — never a second charge.
   */
  conversionId: string | null = null;
  idempotencyKey: string | null = null;

  constructor(code: string, message: string, status: number, requestId: string | null = null, retryAfter: number | null = null) {
    super(message);
    this.code = code;
    this.status = status;
    this.requestId = requestId;
    this.retryAfter = retryAfter;
  }

  /** The error an API answer carries (`{ error: { code, message, requestId } }`), read from its status, body and headers. */
  static fromBody(status: number, body: unknown, headers: Headers | null): VecSnapError {
    const retry = Number(headers?.get("retry-after"));
    const retryAfter = Number.isFinite(retry) && retry > 0 ? retry : null;
    const error = (body as { error?: { code?: unknown; message?: unknown; requestId?: unknown } } | null)?.error;
    const requestId = typeof error?.requestId === "string" ? error.requestId : (headers?.get("x-request-id") ?? null);
    if (error && typeof error.code === "string") return new VecSnapError(error.code, String(error.message ?? error.code), status, requestId, retryAfter);
    return new VecSnapError("unexpected_response", `the API answered ${status} without an error body`, status, requestId, retryAfter);
  }

  /** The error of an answer not yet read. */
  static async from(response: Response): Promise<VecSnapError> {
    let body: unknown = null;
    try {
      body = await response.json();
    } catch {
      // not JSON: `fromBody` says so
    }
    return VecSnapError.fromBody(response.status, body, response.headers);
  }

  /** Worth asking again after a pause: a 429, or the API's own trouble (5xx, 503 `auth_unavailable`). */
  get transient(): boolean {
    return this.status === 429 || this.status >= 500;
  }
}
