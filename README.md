# MDF: Lead Farmer Kit (public)

The offline, visual-and-audio-first training kit for PROMAS lead farmers in northern Mozambique (from *Digital Extension 101*, Nov 2026).
Back office: `matokipedo/MDFBO`. Database: Supabase project `osbwuklsslvuaqhbezzc`.

- Open on an Android phone in Chrome → menu → **Add to Home screen**. Open each lesson once with signal; after that it works offline.
- Lessons are saved on the phone and sent when there is signal (outbox, 14 days).
- All curriculum text in `content.js` is **SAMPLE** until the PROMAS content team validates it.
- Videos/audio: see `media/README.md`.

Hosting: GitHub Pages → Settings → Pages → Deploy from branch `main`, folder `/`.

## Languages
English is the default. Tap 🌐 to switch instantly (offline): English, Português (complete), Emakhuwa (Macua), Ciyao (Yao), Cinyanja (Nyanja).
Local languages fall back to English phrase by phrase until translated. To add translations:
1. `node i18n/export.js` → `i18n/translations.csv` (146 phrases, columns vmw / yao / nya).
2. Native speakers fill the columns (Google Sheets or LibreOffice is fine).
3. `python3 i18n/import.py` → rebuilds `translations.js`. Commit and push.
Audio: `media/<name>-<lang>.mp3` (e.g. `m1-explain-vmw.mp3`); the player falls back to Portuguese, then English.

## Photos and videos
Each lesson step and the Demo plot tab have Photo / Video buttons. Photos are shrunk on the phone (≈100–250 KB); videos are capped at 60 s and 20 MB. Everything waits on the phone until there is signal, then uploads to the private `step-media` bucket. Phones can add files but can never list or view them.
