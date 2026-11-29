# MDF: Lead Farmer Kit (public)

The offline, visual-and-audio-first training kit for PROMAS lead farmers in northern Mozambique (from *Digital Extension 101*, Nov 2026).
Back office: `matokipedo/MDFBO`. Database: Supabase project `osbwuklsslvuaqhbezzc`.

- Open on an Android phone in Chrome → menu → **Add to Home screen**. Open each lesson once with signal; after that it works offline.
- Lessons are saved on the phone and sent when there is signal (outbox, 14 days).
- All curriculum text in `content.js` is **SAMPLE** until the PROMAS content team validates it.
- Videos/audio: see `media/README.md`.
- Every crop has a 6-step **SOP** (step-by-step guide) with a photo and short video per step. These media are **mock placeholders** until real field media arrive: shot list and one-file swap in `media/sop/README.md`.

Hosting: GitHub Pages → Settings → Pages → Deploy from branch `main`, folder `/`.

## Languages
English is the default. Tap 🌐 to switch instantly (offline): English, Português (complete), Emakhuwa (Macua), Ciyao (Yao), Cinyanja (Nyanja).
Local languages fall back to English phrase by phrase until translated.

**Open-source baseline** (always the same, pinned in `i18n/sources.json`):

| Language | Source | From | Notes |
|---|---|---|---|
| Emakhuwa `vmw` | `felerminoali/nllb200_pt_vmw_bilingual_ver1` (NLLB-200 fine-tuned on Emakhuwa–Portuguese news, Ali et al. 2024) | Portuguese | news-trained, not farming |
| Cinyanja `nya` | `facebook/nllb-200-distilled-600M` (Meta NLLB-200) | English | Malawian Chichewa spelling dominates |
| Ciyao `yao` | no open model exists yet | – | glossary terms + native speakers only |

Both models are free and open, but the NLLB base is CC-BY-NC-4.0: fine for a non-commercial pilot, check before any paid use.

**How it runs.** The GitHub Action *Translate* (`.github/workflows/translate.yml`) runs on GitHub's free runners whenever `content.js` or `index.html` change, or by hand (Actions → Translate → Run workflow):
1. `node i18n/export.js` refreshes `i18n/translations.csv` (keeps every existing translation and status).
2. `python i18n/fill.py` fills empty or out-of-date lines from the models, checks each one (numbers, brand names, empty/copied/runaway output) and checks the farming glossary (`i18n/glossary.csv`). Failing lines stay empty, so the app shows English. Report: `i18n/fill-report.md`.
3. `python i18n/import.py` rebuilds `translations.js` and bumps the offline cache so phones update.

**Native review.** Open `i18n/translations.csv` in Google Sheets or LibreOffice. Each language has three columns: text, `_status`, `_src` (leave `_src` alone). Fix the text, set status to `reviewed`. The machine never overwrites `reviewed` or `human` lines; if the English/Portuguese later changes, the status turns to `check`. Confirmed glossary terms (`status=confirmed`) are enforced everywhere. In the app, a language with machine lines shows **draft**.

Audio: `media/<name>-<lang>.mp3` (e.g. `m1-explain-vmw.mp3`); the player falls back to Portuguese, then English.

## Photos and videos
Each lesson step and the Demo plot tab have Photo / Video buttons. Photos are shrunk on the phone (≈100–250 KB); videos are capped at 60 s and 20 MB. Everything waits on the phone until there is signal, then uploads to the private `step-media` bucket. Phones can add files but can never list or view them.
