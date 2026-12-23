# Public Access Permit — Local, LAN and GitHub Pages

## Immediate access

Open `app/index.html` as a file. The portal, Boundary Lab and the older PHONOMA experiment are constructed as directly openable pages with no dependencies. The app's initial atlas is embedded as classic JS because browsers frequently block local `fetch()` against file:// URLs.

## Run an ordinary local HTTP server

From repo root:

```sh
python3 -m http.server 8765 --directory app --bind 127.0.0.1
# Open http://127.0.0.1:8765
```

This is a foreground process: Ctrl+C stops it. To make it LAN-visible, intentionally choose a LAN-accessible bind and firewall controls:

```sh
python3 -m http.server 8765 --directory app --bind 0.0.0.0
# From another LAN machine: http://SERVER_LAN_IP:8765/
```

**Warning:** This is a static unauthenticated server. Do not put confidential participant data inside `app/`; bind only within a trusted network. A LAN server must be operated and monitored by its owner; it is not a remote administrative system and requires no SSH proxy tricks.

## GitHub Pages

This package includes `.github/workflows/pages.yml`. The workflow validates the repository and publishes only `app/`.

1. Use the commissioned [Geeboh/LIMEN](https://github.com/Geeboh/LIMEN) repository; ensure these files are at the repository root.
2. In GitHub repository Settings → Pages, under **Build and deployment**, set **Source: GitHub Actions**. Pages is enabled for this repository as verified on 2026-12-13. The earlier setup failure is retained in [OBS-0002](../reports/observations/OBS-0002.md).
3. Push a commit to `main` or rerun the existing **Publish reception to GitHub Pages** workflow. Verify each run; an enabled setting does not guarantee later deployments.
4. Current verified URL: [`https://geeboh.github.io/LIMEN/`](https://geeboh.github.io/LIMEN/). Run [48974958003](https://github.com/Geeboh/LIMEN/actions/runs/48974958003) succeeded for assessed revision `470cdec50df5cbc38bf0ac6ef00347c7adc8c951`; the public root returned HTTP 200. The workflow publishes `app/` under the `/LIMEN/` path.

The workflow uses no custom secrets and no paid service. For private repositories, publication policies depend on GitHub plan/settings.

## Update and remove

No installer is needed or supplied. For hosted Pages use, refresh after a verified deployment. To update a local copy, replace it with files from a reviewed release. To stop using it, remove the local copy and bookmark.

Updating or removing the local copy does not clear browser-stored responses or exported files. They remain unless their owner explicitly clears the responses or deletes the exports.

## Advanced browser APIs

AudioWorklet, microphone capture, and future WebXR often require secure contexts (HTTPS or localhost) and browser permissions. Future experiments can use those capabilities, but must provide an explicit compatibility banner and preserve baseline local demos. Do not pretend they work under file:// when they do not.

## Verification checklist

- Open in Chrome and Firefox from local file; confirm home, atlas filters, both linked experiments, loading and STOP.
- Check stereo headphones, mono routing controls, low-volume startup and audio context suspension behavior.
- Verify no unexpected network requests or data uploads.
- Deploy Pages and verify relative paths under a repository prefix.
- Audit mobile layout, keyboard focus, reduced-motion settings and readable signage.
