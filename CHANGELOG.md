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
