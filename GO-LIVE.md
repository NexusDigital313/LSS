<!--
  Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
  Proprietary and Confidential.

  Unauthorized reproduction, copying, modification, distribution,
  redistribution, publication, reverse engineering, decompilation, or
  disassembly of this file, in whole or in part, via any medium, is
  strictly prohibited without explicit prior written authorization.
-->

# LSS — Go Live Checklist

Everything in the product is done. These are the only steps left, and they all
need *your* accounts. Do them in order; ~30–45 min total.

---

## 1. Lemon Squeezy — create the store + 3 products

1. Sign up / log in at **app.lemonsqueezy.com** and create a **Store**.
2. Create **three products** (Products → New product):

   | Product | Price | License keys? | Activation limit |
   |---|---|---|---|
   | **LSS — Free Audit** | `$0` | **No** | — |
   | **LSS — Personal** | `$149` one-time | **Yes** | `3` (hosts) |
   | **LSS — Commercial** | `$499` one-time | **Yes** | `100` (effectively unlimited) |

   - Turn on **"Generate license keys"** for Personal + Commercial only
     (Product → *Settings* → License keys). Set the activation limit per the table.
   - Free needs **no** license key — `audit` is ungated.

3. **Attach the download** to every product (Product → Files):
   upload `Build/lss-1.0.1-py3-none-any.whl` **and** a short `INSTALL.txt`
   (copy the install steps from `Build/`/`RUN.md`). The buyer gets the wheel +
   their license key by email.

4. Copy each product's **checkout link**: Product → **Share** → *Copy checkout URL*.
   You'll have 3 URLs like `https://<yourstore>.lemonsqueezy.com/checkout/buy/<id>`.

---

## 2. Wire the links into the landing page

Edit `Landing-Page/lss-landing/index.html`, find the `CHECKOUT` block near the
bottom (`<!-- ═══ CHECKOUT (Lemon Squeezy) ... -->`), and paste your 3 URLs:

```js
var CHECKOUT = {
  free:       "https://<yourstore>.lemonsqueezy.com/checkout/buy/XXXX",
  personal:   "https://<yourstore>.lemonsqueezy.com/checkout/buy/YYYY",
  commercial: "https://<yourstore>.lemonsqueezy.com/checkout/buy/ZZZZ"
};
```

Save. The buttons flip from "Coming soon" to live automatically (they activate
once a URL contains `lemonsqueezy.com`). Open `index.html` locally to confirm.

---

## 3. Deploy the landing

```bash
cd Landing-Page/lss-landing
npx vercel --prod          # or: drag the folder into vercel.com, or any static host
```

It's a single static `index.html` — any host works (Vercel, Netlify, Cloudflare Pages, GitHub Pages).

---

## 4. Test the money path (before announcing)

1. In Lemon Squeezy, switch the store to **Test mode** and use a test card.
2. Buy **Personal** → you get a license key by email.
3. On a Debian box (or VM):
   ```bash
   sudo lss license activate <THE-KEY>
   sudo lss license status            # → license valid (Personal)
   sudo lss harden --confirm          # now allowed
   ```
4. Confirm a *bad* key is rejected: `sudo lss license activate NOPE` → "license_key not found".
5. Switch Lemon Squeezy back to **Live mode**.

---

## 5. Your own machines

You don't need to buy your own license. On any box you operate:

```bash
export LSS_ENFORCE_LICENSE=0     # harden --confirm works without a key
```

---

## Done = live

- [ ] 3 Lemon Squeezy products created (license keys on Personal + Commercial)
- [ ] Wheel + INSTALL attached to each product
- [ ] 3 checkout URLs pasted into `index.html` → buttons live
- [ ] Landing deployed
- [ ] Test purchase + activation verified, then store in Live mode

That's it — you're selling.
