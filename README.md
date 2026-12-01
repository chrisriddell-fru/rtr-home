# Room to Read home page demo

A static copy of the Room to Read home page (www.roomtoread.org), running Fundraise Up in **test mode** on the
ASCUTZCB test account. It's the test bed for the currency picker (campaign matrix version), which is developed on
the `feature/campaign-matrix` branch of
[roomtoread-currency-demo](https://github.com/Sean-Staggs/roomtoread-currency-demo).

## What's on the page
- **Fundraise Up Elements** as hidden anchors that the Fundraise Up loader renders:
  - `#XVBCNAVC`: Donation Form (embedded in the hero section)
  - `#XZLXZAXW`: Donation Activity Popup
- **Header Donate buttons:** `?form=FUNBKPYBFEE` (USD campaign).
- **Footer links**, left as Room to Read has them: Donate (`donorsupport.co/-/XCHPSGGB`) and Give Monthly (`donorsupport.co/-/XTWQFHMG`).
- **Element outlines:** hold the **E** key (about 1 second), or add `?elements` to the address.
- **Search engines:** `_headers` tells them not to index the site.

## Adding the currency picker
Once the picker is built, copy its config and `currency-picker.js` into `assets/`. Load both from the marked
comment in `index.html`, **above** the Fundraise Up snippet, as plain (not `async` or `defer`) scripts.

## Re-capturing the page
1. Save the page with the SingleFile browser extension.
2. Put the saved file in `captures/` (this folder isn't committed).
3. Run:
   ```bash
   python3 scripts/prep-capture.py captures/<file>.html index.html
   ```

The script uses the clone-demo skill's `prep_demo.py`, so the skill must be installed locally. It does three things:
- turns each rendered Element iframe back into its hidden anchor;
- removes SingleFile and browser-extension artifacts;
- adds the Fundraise Up loader in test mode.

After it runs, redo these three edits by hand:
- point the header Donate links at `?form=FUNBKPYBFEE`;
- remove the cookie notice (its script isn't captured, so it can't be closed);
- add `<script src="assets/show-elements.js" defer></script>` at the end of the page.

## Deploying
Live at **https://rtr-home.pages.dev** (Cloudflare Pages project `rtr-home`). To publish, run:

```bash
scripts/deploy.sh
```

The script uploads only `index.html`, `_headers` and `assets/`. You need to be signed in with `wrangler login`.
Keep `window.fundraiseup_livemode = false`.
