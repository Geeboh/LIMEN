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

This package includes `.github/workflows/pages.yml`. To deploy:

1. Use the commissioned [Geeboh/LIMEN](https://github.com/Geeboh/LIMEN) repository; ensure these files are at the repository root.
2. In GitHub repository Settings → Pages, under **Build and deployment**, set **Source: GitHub Actions**. This initial step is currently outstanding: the first Pages run failed at `actions/configure-pages@v5` because the site was not enabled.
3. Push a commit to `main` or rerun the existing **Publish reception to GitHub Pages** workflow after enabling Pages. It validates the project and publishes only `app/`.
4. Inspect the run result for the actual Pages URL; do not assume a URL exists until publication succeeds.

The workflow uses no custom secrets and no paid service. For private repositories, publication policies depend on GitHub plan/settings.

## Advanced browser APIs

AudioWorklet, microphone capture, and future WebXR often require secure contexts (HTTPS or localhost) and browser permissions. Future experiments can use those capabilities, but must provide an explicit compatibility banner and preserve baseline local demos. Do not pretend they work under file:// when they do not.

## Verification checklist

- Open in Chrome and Firefox from local file; confirm home, atlas filters, both linked experiments, loading and STOP.
- Check stereo headphones, mono routing controls, low-volume startup and audio context suspension behavior.
- Verify no unexpected network requests or data uploads.
- Deploy Pages and verify relative paths under a repository prefix.
- Audit mobile layout, keyboard focus, reduced-motion settings and readable signage.
