// Cloudflare Worker entry (Workers + static assets). Serves the app's files and the payment API.
// Same handlers as the Pages Functions in functions/api/, so either Cloudflare setup works.
import * as order from "./functions/api/order.js";
import * as verify from "./functions/api/verify.js";

const API = { "/api/order": order, "/api/verify": verify };

export default {
  async fetch(request, env) {
    const h = API[new URL(request.url).pathname];
    if (h) {
      if (request.method === "OPTIONS") return h.onRequestOptions();
      if (request.method === "POST") return h.onRequestPost({ request, env });
      return new Response("Method not allowed", { status: 405 });
    }
    return env.ASSETS.fetch(request);
  },
};
