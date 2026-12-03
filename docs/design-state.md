# Design-Stand — Profil-README

Stand: 2026-12-03

## Zweck

Öffentliches GitHub-Profil von Bastian Frese. Zwei Leser: Menschen, die nach
Beruflichem suchen (Recruiter, Ausbildungsbetriebe), und technische Peers aus der
Sim-Racing-Community. Ziel: in zehn Sekunden zeigen, was gebaut wird und womit.

## Richtung

Technisches HUD, nicht Neon-Plakat: Nachtblau, ein Cyan-Akzent als Signal, Monospace
für Daten, Rasterlinien als Struktur. Bewegung nur dort, wo sie etwas bedeutet
(Wartemuster driftet, Cursor blinkt); `prefers-reduced-motion` schaltet beides ab.

## Tokens

| Rolle | dunkel | hell |
|---|---|---|
| Hintergrund | `#0b0f19` | `#f6f8fa` |
| Fläche | `#111827` | `#ffffff` |
| Rahmen | `#1e2a3d` | `#d3dce8` |
| Text | `#e8eef8` | `#0d1522` |
| Gedämpft | `#93a1b8` | `#5a6b82` |
| Akzent | `#22d3ee` | `#0e7490` |
| Zweitakzent (ein Punkt) | `#f472b6` | `#be185d` |

Schrift: System-Sans (Segoe UI/System-UI) für Text, System-Monospace für Daten.
Keine externen Schriften.

## Dateien

- `tools/gen_assets.py` — einzige Quelle für Farben und Inhalte der Bilder
- `assets/banner-{dark,light}.svg` — Kopf, 1280×300
- `assets/tile-<slug>-{dark,light}.svg` — Projektkacheln, 420×150
- `assets/social/<slug>.png` — Social-Previews 1280×640 (aus `social/*.svg` per Chrome)
- `assets/avatar.svg` / `avatar.png` — Profilbild, Monogramm 800×800
- `README.md` — Komposition, `<picture>` für Hell/Dunkel

## Entscheidungen

- Projektkacheln statt Standard-Statistikkarten: eigene Handschrift, keine Fremd-Dienste.
- `github-readme-stats` und Trophäen weggelassen — beide Dienste antworten aktuell mit
  503 bzw. 402. Eine kaputte Karte ist schlechter als keine.
- Commit-Serie (`streak-stats.demolab.com`) bleibt, in beiden Paletten gefärbt.
- Besucherzähler klein im Fuß; reiner Fremd-Dienst, ohne Funktion für den Leser.

## Offen

- Profilbild: Monogramm „BF“ gebaut (`assets/avatar.png`), muss von Hand unter
  github.com/settings/profile hochgeladen werden.
- Social-Previews müssen je Repo von Hand gesetzt werden (Settings → Social preview),
  die API bietet dafür keinen Weg. Die PNGs liegen in `assets/social/`.
