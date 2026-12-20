# Leads to Google Sheet

Who used the app (free summary, mobile check, opened payment, paid, report created) and the website
(enquiries, orders) is saved as one row in Dhruv's Google Sheet, with an email alert for each new lead.

Flow: app / website -> `POST https://bhagya-darpan-app.dpc-chauhan3.workers.dev/api/lead` (paylib/lead.js)
-> Cloudflare secret `LEAD_HOOK` (Apps Script web-app link) -> `Code.gs` in the sheet appends the row and emails.
Paid orders are also logged by the server itself after the payment is verified (paylib/verify.js).

Setup (once):
1. Open the "Bhagya Darpan Leads" sheet, Extensions > Apps Script, replace the code with `Code.gs`, Save.
2. Pick `setup` in the function list, Run, allow access (Advanced > Go to project).
3. Deploy > New deployment > type Web app, Execute as Me, Who has access Anyone > Deploy, copy the `/exec` link.
4. Cloudflare > Workers > bhagya-darpan-app > Settings > Variables and Secrets > Add, type Secret,
   name `LEAD_HOOK`, value = the link. Deploy.

Without `LEAD_HOOK` the app works as before and simply saves nothing. `LEADS: false` in config.js stops the app sending.
Sources: free_summary, mobile_check, checkout, paid, report, website_enquiry, website_order, website_paid, chat.
