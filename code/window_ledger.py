"""
Ledger of the fitted windows (second referee round).

For every census object: the headline window, and what the archive holds at the
fitted frequencies AFTER the window closes -- detections and upper limits that
the fit does not use. For each later row the nominal index between the last
fitted flux in the same band and that row is listed,

    b_after = ln(F_later / F_last) / ln(t_later / t_last)

(an upper bound on b when the later row is a limit), together with the ratio of
the later flux or limit to the extrapolated headline fit. An object is flagged
when a later row lies below half the extrapolation (for a detection, also by
more than 3 sigma of its own error): its decline steepens after the selected
window. The ledger does not change any fit; it makes the choice of where a
window ends auditable.

Output: data/window_ledger.csv, and a printed summary.
"""
import contextlib
import csv
import io
import math

import numpy as np

from bound_test import DATA, fit_joint, read_table, select
from robustness import HEADLINE, headline


def same_band(a, b):
    return abs(math.log(a / b)) < 0.12


def ledger(name):
    sel = headline(name)
    with contextlib.redirect_stdout(io.StringIO()):
        rows = select(read_table(name), **sel)
    t_end = max(r['t'] for r in rows)
    p, *_ = fit_joint(rows)
    tp = np.exp(np.mean(np.log([r['t'] for r in rows])))
    nup = np.exp(np.mean(np.log([r['nu'] for r in rows])))
    nus = sorted({r['nu'] for r in rows})
    excl_ids = set(sel.get('exclude_ids', ()))
    out = []
    with open(DATA / f'{name}.csv') as fh:
        for r in csv.DictReader(fh):
            t, nu = float(r['age_yr']), float(r['freq_GHz'])
            if t <= t_end * 1.0001 or not r['flux_mJy'] or r['obs_id'] in excl_ids:
                continue
            if (r.get('component') or 'total').strip() not in ('', 'total', sel.get('component') or 'total'):
                continue
            if any(s in r['reference'] for s in sel.get('exclude_refs', ())):
                continue
            if any(tag in r['notes'] for tag in sel.get('exclude_notes', ())):
                continue
            band = [x for x in rows if same_band(x['nu'], nu)]
            if not band:
                continue
            last = max(band, key=lambda x: x['t'])
            f = float(r['flux_mJy'])
            lim = bool(int(r.get('limit_flag') or 0))
            if f <= 0:
                continue
            model = float(np.exp(p[0]) * (t / tp) ** p[1] * (nu / nup) ** (-p[2]))
            err = float(r['err_mJy']) if r['err_mJy'] else None
            below = (f < 0.5 * model) and (lim or (err is not None and (model - f) / err > 3))
            out.append(dict(name=name, obs_id=r['obs_id'], age_yr=t, freq_GHz=nu, flux_mJy=f,
                            limit=int(lim), t_last=last['t'], f_last=last['f'],
                            ratio_to_fit=f / model, below_fit=int(below),
                            b_after=math.log(f / last['f']) / math.log(t / last['t'])))
    return sel, rows, t_end, out


if __name__ == '__main__':
    import json
    census = {(r['name']): r for r in json.load(open(DATA / 'census_results.json'))
              if HEADLINE[r['name']] in r['label']}
    allrows, summary = [], []
    print('%-9s %-13s %6s %4s %4s  %s' % ('object', 'window [yr]', 'b_fit', 'det', 'lim',
                                          'nominal index after the window (row furthest below the fit, or steepest)'))
    for name in sorted(HEADLINE):
        sel, rows, t_end, out = ledger(name)
        allrows += out
        det = [o for o in out if not o['limit']]
        lim = [o for o in out if o['limit']]
        b_fit, eb = census[name]['b'], census[name]['eb']
        steep = min(out, key=lambda o: o['b_after']) if out else None
        low = [o for o in out if o['below_fit']]
        steep = min(low, key=lambda o: o['ratio_to_fit']) if low else steep
        flag = bool(low)
        summary.append(dict(name=name, t_min=min(r['t'] for r in rows), t_end=t_end, b=b_fit,
                            n_det_after=len(det), n_lim_after=len(lim),
                            steepest=steep and steep['b_after'],
                            ratio_to_fit=steep and steep['ratio_to_fit'],
                            steepest_is_limit=steep and bool(steep['limit']),
                            steepest_age=steep and steep['age_yr'],
                            steepest_freq=steep and steep['freq_GHz'], steeper_after=flag))
        print('%-9s %5.3g-%-6.3g %+6.2f %4d %4d  %s' % (
            name, summary[-1]['t_min'], t_end, b_fit, len(det), len(lim),
            ('%s%+.2f at %.3g yr, %.3g GHz (%s%.2f of the extrapolated fit)%s' % (
                '<' if steep['limit'] else '', steep['b_after'], steep['age_yr'],
                steep['freq_GHz'], '<' if steep['limit'] else '', steep['ratio_to_fit'],
                '   STEEPER AFTER THE WINDOW' if flag else '')) if steep else '--'))
    with open(DATA / 'window_ledger.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(allrows[0]), lineterminator='\n')
        w.writeheader()
        for o in allrows:
            w.writerow({k: ('%.4g' % v if isinstance(v, float) else v) for k, v in o.items()})
    (DATA / 'window_ledger.json').write_text(json.dumps(summary, indent=1) + '\n')
    n_any = sum(1 for s in summary if s['n_det_after'] + s['n_lim_after'])
    flagged = [s['name'] for s in summary if s['steeper_after']]
    print()
    print('objects with unused rows at the fitted frequencies after the window: %d of %d' % (
        n_any, len(summary)))
    print('of these, with a later detection or limit below half the extrapolated fit: %d (%s)' % (
        len(flagged), ', '.join(flagged)))
    print('wrote data/window_ledger.csv, data/window_ledger.json')
