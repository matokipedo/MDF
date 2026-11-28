#!/usr/bin/env python3
"""MDF open-source translation fill.

Fills empty local-language cells in i18n/translations.csv using the open-source
models pinned in i18n/sources.json, and the farming glossary in i18n/glossary.csv.

Rules (so the baseline stays consistent run after run):
  * reviewed / human rows are never overwritten. If their English/Portuguese source
    changes later, they are marked "check" for the reviewer.
  * machine rows are re-translated only when their source text changed (or --refresh).
    If someone edited a machine row by hand, it is treated as human and kept.
  * every machine line goes through quality checks (numbers kept, brand names kept,
    no empty/copied/runaway output). Lines that fail stay empty, so the app shows
    English for that phrase instead of a bad translation.
  * glossary terms marked "confirmed" fill exact matches. A machine line that misses a
    glossary term (e.g. a crop or pest name) is rejected, so the app shows English.

Usage:
  python3 i18n/fill.py                 fill what is missing or out of date
  python3 i18n/fill.py --lang nya      one language only
  python3 i18n/fill.py --refresh       re-translate every machine line
  python3 i18n/fill.py --dry           no model: fake output, to test the pipeline
"""
import argparse, csv, hashlib, json, os, re, sys, time
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
LANGS = ['vmw', 'yao', 'nya']
KEEP = {'reviewed', 'human'}                 # never touched by the machine
PROTECT = ['WhatsApp', 'LCH-01', 'MB', '25884']

def h(s): return hashlib.sha1((s or '').strip().encode('utf-8')).hexdigest()[:8]

def read_csv(path):
    with open(path, encoding='utf-8-sig', newline='') as f:
        r = csv.DictReader(f); return r.fieldnames, list(r)

def write_csv(path, cols, rows):
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols, quoting=csv.QUOTE_ALL, lineterminator='\n')
        w.writeheader(); [w.writerow({c: r.get(c, '') for c in cols}) for r in rows]

def qc(src, out):
    o = (out or '').strip()
    if not o: return 'empty output'
    if o.lower() == src.strip().lower() and len(src) > 4: return 'copied the source'
    r = len(o) / max(1, len(src))
    if len(src) > 12 and (r > 3 or r < 0.3): return f'length ratio {r:.1f}'
    if sorted(re.findall(r'\d+', src)) != sorted(re.findall(r'\d+', o)): return 'numbers changed'
    for t in PROTECT:
        if t in src and t not in o: return f'lost "{t}"'
    words = re.findall(r'\w+', o.lower())
    if words and Counter(words).most_common(1)[0][1] >= 4 and len(words) < 40: return 'repetition'
    return None

# ---------- engines ----------
def engine_nllb(cfg, texts, log):
    import torch
    from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
    torch.set_num_threads(max(1, os.cpu_count() or 1))
    t0 = time.time()
    tok = AutoTokenizer.from_pretrained(cfg['model'], revision=cfg.get('revision'), src_lang=cfg['src_code'])
    tid = tok.convert_tokens_to_ids(cfg['tgt_code'])
    if tid is None or tid == tok.unk_token_id:
        from transformers import NllbTokenizer
        tok = NllbTokenizer.from_pretrained(cfg['model'], revision=cfg.get('revision'), src_lang=cfg['src_code'])
        tid = tok.convert_tokens_to_ids(cfg['tgt_code'])
    if tid is None or tid == tok.unk_token_id:
        raise SystemExit(f"{cfg['model']} has no {cfg['tgt_code']} token")
    model = AutoModelForSeq2SeqLM.from_pretrained(cfg['model'], revision=cfg.get('revision')).eval()
    log(f"  loaded {cfg['model']}@{(cfg.get('revision') or 'main')[:7]} in {time.time()-t0:.0f}s")
    out = []
    for i in range(0, len(texts), 8):
        batch = texts[i:i+8]
        enc = tok(batch, return_tensors='pt', padding=True, truncation=True, max_length=256)
        with torch.no_grad():
            gen = model.generate(**enc, forced_bos_token_id=tid, num_beams=4,
                                 max_new_tokens=int(enc['input_ids'].shape[1] * 2.5) + 8)
        out += tok.batch_decode(gen, skip_special_tokens=True)
        log(f"  {min(i+8, len(texts))}/{len(texts)}")
    return out

def engine_dry(cfg, texts, log):
    return [f"[{cfg['tgt_code']}] {t}" for t in texts]

ENGINES = {'nllb': engine_nllb}

# ---------- main ----------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--lang', choices=LANGS); ap.add_argument('--refresh', action='store_true')
    ap.add_argument('--dry', action='store_true')
    a = ap.parse_args()
    sources = json.load(open(os.path.join(HERE, 'sources.json'), encoding='utf-8'))
    path = os.path.join(HERE, 'translations.csv')
    cols, rows = read_csv(path)
    for l in LANGS:
        for c in (l, l + '_status', l + '_src'):
            if c not in cols: cols.append(c)
    _, gloss = read_csv(os.path.join(HERE, 'glossary.csv'))
    report = [f"# Translation fill report\n\nRun {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())}. "
              "Every line marked `machine` is a draft for a native speaker to check: fix the text if needed, "
              "then set its status to `reviewed`.\n"]
    log = lambda m: print(m, flush=True)

    for l in ([a.lang] if a.lang else LANGS):
        cfg = sources.get(l) or {}
        src_col = cfg.get('from', 'en')
        exact = {g[src_col].strip().lower(): g[l] for g in gloss if g.get('status') == 'confirmed' and g.get(l)}
        todo, stats, notes = [], Counter(), []
        for r in rows:
            src = r.get(src_col) or r['en']; sh = h(src); st = r.get(l + '_status', ''); val = r.get(l, '')
            mark = r.get(l + '_src', ''); old_src, _, old_out = mark.partition('/')
            if val and not st: st = r[l + '_status'] = 'human'          # typed in by a person
            if st == 'machine' and val and old_out and h(val) != old_out:
                st = r[l + '_status'] = 'human'                          # machine line edited by hand
            if st in KEEP:
                if old_src and old_src != sh: r[l + '_status'], r[l + '_src'] = 'check', sh; stats['check'] += 1
                else: stats[st] += 1
                if not mark: r[l + '_src'] = sh
                continue
            if st == 'check': stats['check'] += 1; continue
            if src.strip().lower() in exact:
                r[l], r[l + '_status'], r[l + '_src'] = exact[src.strip().lower()], 'glossary', sh; stats['glossary'] += 1; continue
            if st == 'machine' and val and old_src == sh and not a.refresh: stats['machine'] += 1; continue
            if cfg.get('engine') not in ENGINES:
                if st == 'machine': r[l], r[l + '_status'], r[l + '_src'] = '', '', ''
                stats['empty'] += 1; continue
            todo.append((r, src, sh))
        if todo:
            log(f"{l}: translating {len(todo)} lines with {cfg['model']}")
            fn = engine_dry if a.dry else ENGINES[cfg['engine']]
            outs = fn(cfg, [s for _, s, _ in todo], log)
            for (r, src, sh), out in zip(todo, outs):
                out = re.sub(r'\s+', ' ', out or '').strip()
                why = None if a.dry else qc(src, out)
                if why:
                    r[l], r[l + '_status'], r[l + '_src'] = '', '', ''; stats['rejected'] += 1
                    notes.append(f"- rejected ({why}): {src}  →  {out}")
                    continue
                miss = []
                for g in gloss:
                    term, want = (g.get(src_col) or '').strip(), (g.get(l) or '').strip()
                    if (g.get('enforce') or 'yes').strip().lower() == 'no': continue   # verbs change form in Bantu languages
                    if term and want and re.search(r'\b' + re.escape(term) + r'\b', src, re.I) and want.lower() not in out.lower():
                        miss.append(f'"{term}" should be "{want}"')
                if miss and not a.dry:   # a wrong crop or pest name is worse than English: leave it empty
                    r[l], r[l + '_status'], r[l + '_src'] = '', '', ''; stats['rejected'] += 1
                    notes.append(f"- rejected (glossary: {'; '.join(miss)}): {src}  →  {out}")
                    continue
                r[l], r[l + '_status'], r[l + '_src'] = out, 'machine', f"{sh}/{h(out)}"; stats['machine'] += 1
        total = len(rows); filled = sum(1 for r in rows if r.get(l))
        report.append(f"\n## {cfg.get('name', l)} ({l})\n\nSource: {cfg.get('model') or cfg.get('note', '')}\n"
                      f"From: {src_col} · License: {cfg.get('license', '')}\n\n"
                      f"Filled {filled}/{total} ({round(100*filled/max(1,total))}%) · " +
                      ' · '.join(f"{k} {v}" for k, v in sorted(stats.items())) + "\n")
        if notes: report.append('\n'.join(notes[:200]) + '\n')
        log(f"{l}: {dict(stats)}  filled {filled}/{total}")

    write_csv(path, cols, rows)
    with open(os.path.join(HERE, 'fill-report.md'), 'w', encoding='utf-8') as f: f.write('\n'.join(report))

if __name__ == '__main__':
    main()
