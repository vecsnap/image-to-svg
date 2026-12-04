// A server that receives VecSnap's webhooks and checks each one before it trusts it.
//
//   npm install @vecsnap/sdk
//   export VECSNAP_WEBHOOK_SECRET=whsec_...   # shown once when you add the endpoint
//   node webhook-server.mjs                     # listens on PORT, default 3000
//
// `verifyWebhook` checks the signature and the timestamp on the RAW body, as it arrived: parse it only after.
// A forged or stale event is refused with 400; an event may come more than once, so act on each `id` once. Anything
// else that goes wrong answers 500 and the server keeps running: we send the event again later.
import { createServer } from "node:http";
import { verifyWebhook, WebhookVerificationError } from "@vecsnap/sdk";

const secret = process.env.VECSNAP_WEBHOOK_SECRET;
if (!secret) throw new Error("set VECSNAP_WEBHOOK_SECRET");
const seen = new Set();

const server = createServer(async (request, response) => {
  const chunks = [];
  for await (const chunk of request) chunks.push(chunk);
  try {
    const event = await verifyWebhook(Buffer.concat(chunks).toString("utf8"), request.headers, secret);
    if (!seen.has(event.id)) {
      seen.add(event.id);
      console.log(`${event.type}: ${event.data?.id ?? ""}`); // conversion.completed, conversion.failed, …
    }
    response.writeHead(204).end();
  } catch (error) {
    if (error instanceof WebhookVerificationError) {
      console.log(`refused: ${error.reason}`);
      response.writeHead(400).end();
    } else {
      console.error(error);
      response.writeHead(500).end();
    }
  }
});

server.listen(Number(process.env.PORT ?? 3000), () => console.log(`listening on ${server.address().port}`));
