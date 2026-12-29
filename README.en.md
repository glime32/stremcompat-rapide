# stremcompat-rapide

Patches a [StremCompat](https://github.com/Alexesmm/stremcompat-lg-webos) (v4.9.3) Samsung Tizen `.wgt` package for low-RAM TVs: `1.49 MB → 1.35 MB`. [Version française](README.md)

## What `tools/fabriquer.py` changes

- **Faster video/seek proxy (`service/server/proxy.js`):** adds persistent `keepAlive` HTTP/HTTPS agents to `readRange()` and `follow()` plus `setNoDelay(true)` on response sockets — avoiding fresh TLS handshakes on every seek or MKV header probe.
- **0 MB RAM when closed:** sets `background-support="disable"` in `config.xml` and tightens idle Node shutdown from 90 s to 30 s.
- **Lighter defaults:** sets `uiLook` to `light` and `discoverMax` to `80` (still changeable in app settings).
- **Cleanup:** drops 8 unused server locale files (`fr.json` kept) and `-96 KB` of comments in `service/*.js` (every file verified with `node --check`).

## Usage

**Download:** [latest release](https://github.com/glime32/stremcompat-rapide/releases/latest), ready to use.

```sh
python3 tools/fabriquer.py StremCompat-v4.9.3-Samsung.wgt -o construit/StremCompat-opti.wgt
python3 tools/essais.py construit/StremCompat-opti.wgt
aerotizen --tv 192.168.1.X install construit/StremCompat-opti.wgt
```

The full set of TV optimization scripts lives in [tele-samsung-opti](https://github.com/glime32/tele-samsung-opti). MIT for these scripts; StremCompat keeps its own license and is not redistributed here.
