# CASA for Kids — Advocate vCards

This repository starter publishes static advocate contact cards on GitHub Pages. It does not require a server, database, paid hosting, or DNS changes.

## Current example

- Molly Brown: `https://casaforkidsinc.github.io/casa-volunteer-vcards/vcard/molly-brown/`
- Her downloadable contact file is generated as `molly-brown.vcf`.
- The QR code is generated in the browser and points to the current card URL.

## Publish this starter

1. Download and unzip this folder.
2. In your GitHub repository `casaforkidsinc/casa-volunteer-vcards`, choose **Add file → Upload files**.
3. Upload the *contents* of this folder (including `assets`, `advocates`, `template`, `generate.py`, `index.html`, and `README.md`) into the repository root.
4. Commit the upload to the `main` branch.
5. GitHub Pages will publish the files. The initial Molly page is generated in `vcard/molly-brown/`.

GitHub Pages serves static files only. The Python generator runs on your computer, not on the GitHub Pages server.

## Add another advocate

1. Add the approved portrait to `assets/` (for example `jane-doe-photo.webp`).
2. Add a JSON file in `advocates/` by copying `molly-brown.json` and updating every field. Set `slug` to a lowercase URL-safe value such as `jane-doe`; set `photo` to the new filename; `cover` can stay `casa-cover.webp`.
3. Run `python generate.py` from this folder.
4. Upload/commit the newly generated `vcard/<slug>/` folder and the updated root `index.html` to GitHub.

## Important privacy check

Everything in a public GitHub repository and its published Pages site can be viewed by anyone. Publish an advocate's photo, direct email, and other contact details only after the advocate and CASA have approved that public use. Do not add confidential case, child, family, or court information.

## Future custom domain

You can later add `cards.casaforkidsinc.org` under repository **Settings → Pages → Custom domain**, then add the corresponding `cards` CNAME record wherever your domain's DNS is managed. No rebuild is required just to change the Pages custom domain, but QR codes printed before the change will continue to point to the GitHub Pages URL unless regenerated.
