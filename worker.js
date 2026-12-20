// Cloudflare Worker entry (Workers + static assets). Serves the app's files and the payment API.
// Handlers live in paylib/.
import * as order from "./paylib/order.js";
import * as verify from "./paylib/verify.js";
import * as chat from "./paylib/chat.js";
import * as lead from "./paylib/lead.js";

const API = { "/api/order": order, "/api/verify": verify, "/api/chat": chat, "/api/lead": lead };

export default {
  async fetch(request, env, ctx) {
    const h = API[new URL(request.url).pathname];
    if (h) {
      if (request.method === "OPTIONS") return h.onRequestOptions();
      if (request.method === "POST") return h.onRequestPost({ request, env, ctx });
      return new Response("Method not allowed", { status: 405 });
    }
    return env.ASSETS.fetch(request);
  },
};
