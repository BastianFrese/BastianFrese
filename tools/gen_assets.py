#!/usr/bin/env python3
"""Erzeugt Banner, Projektkacheln und Social-Previews fuer das Profil-README.

Quelle der Wahrheit fuer Farben und Inhalte. Nach Aenderungen hier neu laufen lassen:

    python tools/gen_assets.py
"""
from __future__ import annotations

import html
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
SOCIAL = ASSETS / "social"

FONT = "Segoe UI, system-ui, -apple-system, Helvetica, sans-serif"
MONO = "ui-monospace, 'Cascadia Mono', Consolas, monospace"

THEMES = {
    "dark": dict(
        bg="#0b0f19", panel="#111827", border="#1e2a3d", text="#e8eef8",
        muted="#93a1b8", faint="#46566f", accent="#22d3ee", accent2="#f472b6",
        grid="rgba(34,211,238,0.06)", code="#c9d5e6",
    ),
    "light": dict(
        bg="#f6f8fa", panel="#ffffff", border="#d3dce8", text="#0d1522",
        muted="#5a6b82", faint="#94a3b8", accent="#0e7490", accent2="#be185d",
        grid="rgba(14,116,144,0.08)", code="#334155",
    ),
}

PROJECTS = [
    dict(slug="erdi-erc", name="Erdi-ERC",
         tile="Liga-Plattform: Fahrer, Rennen, Transfers",
         stack="C# · ASP.NET Core · MySQL",
         lines=["Liga-Plattform für eine Sim-Racing-Community",
                "Fahrer, Rennen, Transfers und Live-Auswertung"],
         social_stack="C# · ASP.NET Core MVC · EF Core · MySQL · GitHub Actions",
         url="github.com/BastianFrese/Erdi-ERC"),
    dict(slug="erctelemetry", name="ERCTelemetry",
         tile="Live-Telemetrie: Klassement, Clips, Overlays",
         stack="C# · WPF · .NET 10",
         lines=["Live-Telemetrie für F1 25",
                "Klassement, Cockpit, Kollisions-Clips, OBS-Overlays"],
         social_stack="C# · WPF · .NET 10 · SQLite",
         url="github.com/BastianFrese/ERCTelemetry"),
    dict(slug="erc-launcher", name="ERC Launcher",
         tile="Launcher, Mod-Verwaltung, Raum-Server",
         stack="Rust · C++",
         lines=["Launcher, Mod-Verwaltung, Raum-Server und Relay",
                "für die ERC-Liga in F1 25"],
         social_stack="Rust · C++ · Launcher · Relay",
         url="github.com/BastianFrese/erc-launcher-1918"),
    dict(slug="lorenflowersshop", name="lorenflowersshop",
         tile="Shop mit Checkout und PDF-Rechnungen",
         stack="C# · ASP.NET Core · MySQL",
         lines=["Online-Shop für ein Blumenfachgeschäft",
                "Warenkorb, Checkout, PDF-Rechnungen, Admin"],
         social_stack="C# · ASP.NET Core MVC · Identity · MySQL",
         url="github.com/BastianFrese/lorenflowersshop"),
    dict(slug="nexus-vault", name="nexus-vault",
         tile="Obsidian-Vault als eigenes Fenster",
         stack="Electron · HTML",
         lines=["Das Obsidian-Vault als eigenes Fenster",
                "echte Notizen, Live-Vorschau, Roh-Editor"],
         social_stack="Electron · HTML · Markdown",
         url="github.com/BastianFrese/nexus-vault"),
    dict(slug="portfolio-website", name="portfolio-website",
         tile="Persönliche Seite, live im Netz",
         stack="C# · ASP.NET Core MVC",
         lines=["Persönliche Portfolioseite",
                "live auf bastian-frese.de"],
         social_stack="C# · ASP.NET Core MVC",
         url="bastian-frese.de"),
]

CSS = """
  text { font-family: FONT; }
  .mono { font-family: MONO; }
  .grid { animation: drift 40s linear infinite; }
  .cursor { animation: blink 1.2s steps(1) infinite; }
  @keyframes drift { from { transform: translate(0,0); } to { transform: translate(40px,40px); } }
  @keyframes blink { 0%,49% { opacity:1; } 50%,100% { opacity:0; } }
  @media (prefers-reduced-motion: reduce) { .grid, .cursor { animation: none; } }
"""


def e(value: str) -> str:
    return html.escape(value, quote=False)


def head(width: int, height: int, c: dict, label: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{html.escape(label)}">\n'
        f"<style>{CSS.replace('FONT', FONT).replace('MONO', MONO)}</style>\n"
        f'<defs><pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">'
        f'<path d="M40 0H0V40" fill="none" stroke="{c["grid"]}" stroke-width="1"/></pattern></defs>\n'
        f'<rect width="{width}" height="{height}" fill="{c["bg"]}"/>\n'
        f'<rect class="grid" x="-80" y="-80" width="{width + 160}" height="{height + 160}" fill="url(#grid)"/>\n'
    )


def banner(theme: str) -> str:
    c = THEMES[theme]
    w, h = 1280, 300
    px, py, pw, ph = 872, 68, 344, 164
    parts = [head(w, h, c, "Bastian Frese — Anwendungsentwicklung, .NET/C#, Sim-Racing")]

    # Terminal-Panel rechts
    parts.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12" '
                 f'fill="{c["panel"]}" stroke="{c["border"]}"/>')
    for i, col in enumerate((c["accent"], c["muted"], c["accent2"])):
        parts.append(f'<circle cx="{px + 26 + i * 16}" cy="{py + 24}" r="4" fill="{col}"/>')
    y = py + 62
    for text, col in (("$ dotnet build -c Release", c["code"]),
                      ("$ cargo build --release", c["code"]),
                      ("> ready", c["text"])):
        parts.append(f'<text class="mono" x="{px + 26}" y="{y}" font-size="14" fill="{col}">{e(text)}</text>')
        y += 30
    parts.append(f'<rect class="cursor" x="{px + 82}" y="{py + 110}" width="9" height="15" fill="{c["accent"]}"/>')

    # Text links
    parts.append(f'<text x="64" y="140" font-size="54" font-weight="700" '
                 f'letter-spacing="-1" fill="{c["text"]}">Bastian Frese</text>')
    parts.append(f'<rect x="64" y="160" width="112" height="4" rx="2" fill="{c["accent"]}"/>')
    parts.append(f'<text x="64" y="198" font-size="19" fill="{c["muted"]}">'
                 f'Anwendungsentwicklung · .NET/C# · Sim-Racing</text>')
    parts.append(f'<text class="mono" x="64" y="230" font-size="14" fill="{c["muted"]}">'
                 f'bastian-frese.de  ·  github.com/BastianFrese</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def tile(theme: str, p: dict, index: int) -> str:
    c = THEMES[theme]
    w, h = 420, 150
    parts = [head(w, h, c, f'{p["name"]} — {p["tile"]}')]
    parts.append(f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" '
                 f'fill="{c["panel"]}" stroke="{c["border"]}"/>')
    parts.append(f'<text x="24" y="46" font-size="20" font-weight="600" fill="{c["text"]}">{e(p["name"])}</text>')
    parts.append(f'<text class="mono" x="{w - 24}" y="44" font-size="12" fill="{c["faint"]}" '
                 f'text-anchor="end">{index:02d}</text>')
    parts.append(f'<text x="24" y="76" font-size="13" fill="{c["muted"]}">{e(p["tile"])}</text>')
    parts.append(f'<line x1="24" y1="94" x2="{w - 24}" y2="94" stroke="{c["border"]}"/>')
    parts.append(f'<text class="mono" x="24" y="120" font-size="12" fill="{c["accent"]}">{e(p["stack"])}</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def social(theme: str, p: dict, index: int) -> str:
    c = THEMES[theme]
    w, h = 1280, 640
    parts = [head(w, h, c, f'{p["name"]} — {p["lines"][0]}')]
    parts.append(f'<text x="{w - 64}" y="{h - 175}" font-size="220" font-weight="700" '
                 f'fill="{c["border"]}" text-anchor="end">{index:02d}</text>')
    parts.append(f'<text class="mono" x="72" y="72" font-size="15" fill="{c["muted"]}">'
                 f'github.com/BastianFrese</text>')
    parts.append(f'<text x="72" y="212" font-size="64" font-weight="700" '
                 f'letter-spacing="-1.5" fill="{c["text"]}">{e(p["name"])}</text>')
    parts.append(f'<rect x="72" y="234" width="120" height="4" rx="2" fill="{c["accent"]}"/>')
    for i, line in enumerate(p["lines"]):
        parts.append(f'<text x="72" y="{302 + i * 42}" font-size="24" fill="{c["muted"]}">{e(line)}</text>')
    parts.append(f'<text class="mono" x="72" y="430" font-size="16" fill="{c["accent"]}">'
                 f'{e(p["social_stack"])}</text>')
    parts.append(f'<line x1="72" y1="540" x2="{w - 72}" y2="540" stroke="{c["border"]}"/>')
    parts.append(f'<text class="mono" x="72" y="586" font-size="15" fill="{c["muted"]}">{e(p["url"])}</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def avatar(theme: str = "dark") -> str:
    """Profilbild: Monogramm auf demselben Raster wie Banner und Kacheln."""
    c = THEMES[theme]
    w = h = 800
    parts = [head(w, h, c, "Bastian Frese — Monogramm")]
    parts.append(f'<text x="400" y="520" font-size="420" font-weight="700" '
                 f'letter-spacing="-6" text-anchor="middle" fill="{c["text"]}">BF</text>')
    parts.append(f'<rect x="328" y="568" width="170" height="12" rx="6" fill="{c["accent"]}"/>')
    parts.append("</svg>")
    return "\n".join(parts)


def main() -> None:
    ASSETS.mkdir(exist_ok=True)
    SOCIAL.mkdir(exist_ok=True)
    written: list[Path] = []

    for theme in THEMES:
        path = ASSETS / f"banner-{theme}.svg"
        path.write_text(banner(theme), encoding="utf-8")
        written.append(path)
        for i, p in enumerate(PROJECTS, start=1):
            path = ASSETS / f"tile-{p['slug']}-{theme}.svg"
            path.write_text(tile(theme, p, i), encoding="utf-8")
            written.append(path)

    path = ASSETS / "avatar.svg"
    path.write_text(avatar(), encoding="utf-8")
    written.append(path)

    for i, p in enumerate(PROJECTS, start=1):
        path = SOCIAL / f"{p['slug']}.svg"
        path.write_text(social("dark", p, i), encoding="utf-8")
        written.append(path)

    # Selbstpruefung: jede Datei muss gueltiges XML sein und die erwartete Groesse tragen.
    for path in written:
        root = ET.parse(path).getroot()
        assert root.tag.endswith("svg"), path
        assert root.get("width") and root.get("height"), path
    print(f"{len(written)} SVGs geschrieben, alle XML-gueltig.")


if __name__ == "__main__":
    main()
