# Bhagya Darpan phone app

astronumerologybydhruv · Dhruv Chaauhan. Fill birth details, pick questions, pay, and save the report as PDF. Everything runs in the phone browser (Pyodide); no client data is sent to any server.

## Automatic payment (Razorpay + Cloudflare, free)

The app can take payment by itself: client taps "Create report" → Razorpay opens (UPI / card / netbanking) →
our free Cloudflare function checks the payment and signs an unlock code → the report is made at once.

Setup (one time, by Dhruv):
1. Razorpay: sign up, finish KYC (PAN + bank account). Settings → API Keys → Generate Live Key. Keep the secret private.
2. Cloudflare (free): Workers & Pages → Create → connect this repo. Works as a Worker (wrangler.jsonc + worker.js, deploy command `npx wrangler deploy`) or as Pages (functions/).
   Build command: (leave empty). Build output directory: `/`. Deploy.
3. In that Cloudflare project → Settings → Variables and Secrets, add as **Secret**:
   `RAZORPAY_KEY_ID`, `RAZORPAY_KEY_SECRET`, `SIGNING_KEY` (the backup text from admin.html). Then redeploy.
4. Put the Key ID (rzp_live_…, this one is public) in `config.js` → `RAZORPAY_KEY_ID`.
   Share the `*.pages.dev` link with clients. (On GitHub Pages, also set `API_BASE` to the pages.dev link.)

The API is in `functions/api/` (order.js, verify.js) with helpers in `paylib/shared.js`. No secret is in this repo.
