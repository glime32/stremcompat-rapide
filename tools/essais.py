#!/usr/bin/env python3
from __future__ import annotations
import subprocess, sys, tempfile, xml.etree.ElementTree as ET, zipfile
from pathlib import Path

if len(sys.argv) < 2:
    print("Usage : python3 tools/essais.py construit/StremCompat-opti.wgt")
    raise SystemExit(0)
p = Path(sys.argv[1])
with zipfile.ZipFile(p, "r") as z:
    assert z.testzip() is None
    cfg = z.read("config.xml").decode("utf-8")
    ET.fromstring(cfg)
    assert 'background-support="disable"' in cfg
    assert "service/lang/ru.json" not in z.namelist()
    px = z.read("service/server/proxy.js").decode("utf-8")
    assert "PROXY_AGENTS" in px and "setNoDelay" in px
    with tempfile.TemporaryDirectory() as td:
        for name in z.namelist():
            if name.endswith(".js"):
                f = Path(td) / Path(name).name
                f.write_bytes(z.read(name))
                subprocess.run(["node", "--check", str(f)], check=True)
    with tempfile.TemporaryDirectory() as td:
        z.extractall(td, [n for n in z.namelist() if n.startswith("service/")])
        subprocess.run(["node", str(Path(__file__).with_name("essai-abandons.js")),
                        str(Path(td) / "service/server/proxy.js")], check=True)
print(f"OK .wgt StremCompat ({p.stat().st_size:,} o)")
