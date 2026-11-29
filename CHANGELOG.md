# Changelog

## 1.0.0 (2026-11-25)
- First draft of the DFLES Twin Deck pair: offline Lead Farmer Kit (maize, 5 modules, 6-step flow, PT/EN), back office (indicators, sessions, plots, questions, partners, settings), Supabase schema with RLS, rate limit and sample flags.

## 1.1.0 (2026-11-26)
- English is now the default language; 🌐 picker with Português, Emakhuwa, Ciyao and Cinyanja that switches instantly offline.
- Local languages fall back to English per phrase; translator sheet (i18n/translations.csv) with export/import scripts.
- Audio slots per language with fallback to Portuguese, then English.

## 1.2.0 (2026-11-26)
- Photo and video per lesson step and for the demo plot. Photos shrink to 1280px JPEG on the phone; videos up to 60 s / 20 MB. Queued offline in IndexedDB and uploaded to a private Supabase bucket when there is signal.
- Demo plot code in "Me", attached to every upload.
- Fixed +/− counters wrapping on narrow phones.

## 1.2.1 (2026-11-28)
- Version footer (kit version, content version, offline-ready) now shows at the bottom of every screen, not only Me.

## 1.3.0 (2026-11-28)
- Local languages filled from a fixed open-source baseline: Emakhuwa from the Emakhuwa–Portuguese NLLB model (Ali et al. 2024), Cinyanja from Meta NLLB-200. Ciyao has no open model yet: glossary terms and native speakers only.
- Repeatable pipeline: `i18n/sources.json` (pinned models), `i18n/glossary.csv` (farming terms), `i18n/fill.py` (fill + quality checks, never overwrites reviewed lines), GitHub Action *Translate* that re-runs on every content change.
- Language picker and footer mark machine translations as **draft** until a native speaker reviews them.

## 1.3.1 (2026-11-28)
- Translation fill now rejects any machine line that misses a farming glossary term (for example NLLB turned "Sesame" into "water soup" and "Pigeon pea" into "pigeon fish" in Cinyanja). Those lines show English until a native speaker fills them.
- Farming glossary grown to 22 terms (crops, pests, field work) with an `enforce` column: nouns are enforced, verbs are not, because Bantu verbs change form. Confirmed terms fill exact matches in every language, Ciyao included.
- Translate action moved to Node 24 versions of the GitHub actions (clears the Node 20 warning).

## 1.3.2 (2026-11-28)
- Matokipedo branding footer ("Live infrastructure monitoring by Matokipedo" with the avatar) under the version footer on every screen, from the shared `mk-brand.js` snippet; it takes the footer's own colour in every theme. The service worker also caches it for offline use.

## 1.4.0 (2026-11-29)
- Crops: field crops (maize, sesame, pigeon pea, groundnuts) and horticulture (tomato, cabbage, onion, couve and leafy vegetables), grouped on Lessons. Maize lessons ready; the others say "coming soon".
- Me: "My role" drop-down right after the name, from the organogram (Agrodealer owner/manager, Technician, Lead farmer, Farmer), and a demo plot crop picker. The role travels with every session, question and photo.
- Help: "Who does what" chart: agrodealer → technician → lead farmers (300 in 11 districts) → farmers (usually 8 to 25 per training). Your own role is highlighted.
- Today: season card (season starts in November, December in some regions, ends around April/May) with which month of the season it is.
- Practice step: reminder that a usual group is 8 to 25 farmers.
- If the database has not been upgraded yet, rows still send (without the role) instead of waiting.

## 1.5.0 (2026-11-29)
- Step-by-step guide (SOP) for every crop: maize, sesame, pigeon pea, groundnuts, tomato, cabbage, onion, couve and leafy vegetables. Six numbered steps each, following the season from land preparation or nursery to storage or market, in English and Português.
- Every step has a photo and a short video. They are clearly labelled **mock** placeholders (drawn with free open-source tools, about 18 KB each) until real field media arrive; `media/sop/README.md` is the shot list and explains the one-file swap.
- Lessons: every crop now opens its guide. Today: "This week's guide step" for the demo plot crop, picked from the planting date.
- Videos load only when tapped (poster photo first), so the guides stay light on data.
