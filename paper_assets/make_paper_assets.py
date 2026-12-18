"""Regenerate every table (LaTeX + Markdown) and figure for the paper from results/*.json.

    python paper_assets/make_paper_assets.py          # writes paper_assets/tables/*.{tex,md}, paper_assets/figures/*.pdf

Missing inputs are skipped with a message, so the script can be run at any stage.
"""
import glob, json, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = lambda *p: os.path.join(ROOT, 'results', *p)
TAB = os.path.join(ROOT, 'paper_assets', 'tables'); FIG = os.path.join(ROOT, 'paper_assets', 'figures')
os.makedirs(TAB, exist_ok=True); os.makedirs(FIG, exist_ok=True)


def load(path):
    if not os.path.exists(path):
        print('missing', os.path.relpath(path, ROOT)); return None
    return json.load(open(path))


def write_table(name, header, rows, caption):
    md = '| ' + ' | '.join(header) + ' |\n|' + '---|' * len(header) + '\n' + '\n'.join('| ' + ' | '.join(r) + ' |' for r in rows) + '\n'
    open(os.path.join(TAB, name + '.md'), 'w', encoding='utf-8').write(f'**{caption}**\n\n' + md)
    esc = lambda s: s.replace('%', '\\%').replace('&', '\\&').replace('_', '\\_')
    tex = ('\\begin{table}[t]\\centering\\small\n\\begin{tabular}{l' + 'r' * (len(header) - 1) + '}\\toprule\n'
           + ' & '.join(esc(h) for h in header) + ' \\\\ \\midrule\n'
           + '\n'.join(' & '.join(esc(c) for c in r) + ' \\\\' for r in rows)
           + f'\n\\bottomrule\\end{{tabular}}\n\\caption{{{esc(caption)}}}\n\\end{{table}}\n')
    open(os.path.join(TAB, name + '.tex'), 'w', encoding='utf-8').write(tex)
    print('table', name)


KEYS = (('log_loss', 'log-loss', 2), ('auc', 'AUC', 4), ('ap', 'AP', 4), ('recall_at_k', 'Recall@100', 3))


def frozen_table(prefix, files, title, name):
    runs = [load(f) for f in files]; runs = [r for r in runs if r]
    if not runs:
        return
    models = list(runs[0]['models'])
    rows = []
    for m in models:
        row = [m]
        for k, _, nd in KEYS:
            v = [r['models'][m]['mean'].get(k) for r in runs if m in r['models']]
            v = [x for x in v if x is not None]
            row.append('n/a' if not v else f'{np.mean(v):.{nd}f}' + (f' ({min(v):.{nd}f}-{max(v):.{nd}f})' if len(v) > 1 else ''))
        rows.append(row)
    write_table(name, ['Model'] + [h for _, h, _ in KEYS], rows,
                f'{title}: mean over {len(runs)} sampling seeds (range in parentheses).')
    # paired differences from the first seed
    r0 = runs[0]['models']; rows = []
    for m, v in r0.items():
        if 'minus_snem' in v:
            rows.append([m] + [f"{v['minus_snem'][k][0]:+.4f} [{v['minus_snem'][k][1]:+.4f}, {v['minus_snem'][k][2]:+.4f}]" if k in v['minus_snem'] else 'n/a' for k, _, _ in KEYS])
    write_table(name + '_paired', ['Model minus S-NEM'] + [h for _, h, _ in KEYS], rows,
                f'{title}: paired difference to S-NEM with 95\\% bootstrap interval (seed {os.path.basename(files[0])}).')


def main():
    frozen_table('reddit', sorted(glob.glob(R('frozen', 'reddit_seed*.json'))), 'Reddit (fandom), 3,000 evaluation cascades', 'tab_reddit_final')
    frozen_table('news', sorted(glob.glob(R('frozen', 'news_seed*.json'))), 'News and politics, 3,000 evaluation cascades', 'tab_news_final')

    # follower graphs
    rows = []
    for P in ('PolitiFact', 'BuzzFeed'):
        d = load(R('replication_follower', f'follower_{P}.json'))
        if not d:
            continue
        for m in ('IC (p=0.05, calibrated)', 'S-NEM v3, calibrated (network only)', 'S-NEM v3 + feed exposure, calibrated'):
            ms = next((k for k in d['summary'] if k.startswith(m.split(' (')[0]) and ('IC' in m) == k.startswith('IC')), None) if m.startswith('IC') else m
            if ms in d['summary']:
                s = d['summary'][ms]
                rows.append([P, ms] + [f"{s[k]['mean']:.{nd}f}" for k, _, nd in KEYS if k in s])
    if rows:
        write_table('tab_follower', ['Platform', 'Model'] + [h for _, h, _ in KEYS], rows, 'Twitter follower graphs (FakeNewsNet), evaluation cascades.')


    # follower graphs, 3 independent calibrations per platform
    rows = []
    for P, pat in (('PolitiFact', 'follower_PolitiFact_seed*.json'), ('BuzzFeed (MiniLM persona)', 'follower_BuzzFeed_seed*.json'),
                   ('BuzzFeed (MPNet + smoothed persona)', 'follower_BuzzFeed_mpnet_seed*.json')):
        runs = [load(f) for f in sorted(glob.glob(R('frozen', pat))) if '.params' not in f]
        runs = [r for r in runs if r]
        if not runs:
            continue
        for key in ('IC', 'S-NEM v3, calibrated (network only)', 'S-NEM v3 + feed exposure, calibrated',
                    'S-NEM v3 + feed exposure, content resonance off (alpha=0)', 'Subreddit activity only (ranking)'):
            vals = {}
            for r in runs:
                m = next((k for k in r['summary'] if (k.startswith('IC') if key == 'IC' else k == key)), None)
                if m:
                    for k, _, nd in KEYS:
                        if k in r['summary'][m]:
                            vals.setdefault(k, []).append(r['summary'][m][k]['mean'])
            rows.append([P, 'IC (calibrated)' if key == 'IC' else key] + [f"{np.mean(vals[k]):.{nd}f} ({min(vals[k]):.{nd}f}-{max(vals[k]):.{nd}f})" if k in vals else 'n/a' for k, _, nd in KEYS])
    if rows:
        write_table('tab_follower_seeds', ['Platform', 'Model'] + [h for _, h, _ in KEYS], rows,
                    'Twitter follower graphs: mean over independent calibrations (range in parentheses; PolitiFact 5 including the original seed 42, BuzzFeed 3 per persona recipe).')

    # ablation
    a = load(R('sem2_ablation_final.json')) or load(R('sem2_ablation_v2.json'))
    if a:
        rows = []
        for n, v in a['variants'].items():
            m = v['mean']; d = v.get('minus_full', {})
            rows.append([n, f"{m['auc']:.4f}"] + ([f"{d['auc'][0]:+.4f} [{d['auc'][1]:+.4f}, {d['auc'][2]:+.4f}]", f"{d['ap'][0]:+.4f}", f"{d['recall_at_k'][0]:+.3f}"] if d else ['', '', '']))
        write_table('tab_ablation', ['Variant', 'AUC', 'Delta AUC [95% CI]', 'Delta AP', 'Delta R@100'], rows, 'Ablations of the final Reddit model (3,000 evaluation cascades).')
        fig, ax = plt.subplots(figsize=(5, 3))
        names = [n for n in a['variants'] if n != 'full']; dv = [a['variants'][n]['minus_full']['auc'] for n in names]
        ax.barh(range(len(names)), [x[0] for x in dv], xerr=[[x[0] - x[1] for x in dv], [x[2] - x[0] for x in dv]], color='#4c72b0')
        ax.set_yticks(range(len(names))); ax.set_yticklabels(names, fontsize=7); ax.axvline(0, color='k', lw=.6); ax.set_xlabel('change in AUC')
        fig.tight_layout(); fig.savefig(os.path.join(FIG, 'fig_ablation.pdf')); plt.close(fig)

    # semantics beyond activity
    rows = []
    for lab, p in (('Reddit', R('sem2_semantics_beyond_activity.json')), ('PolitiFact', R('replication_follower', 'sem2_semantics_beyond_activity_PolitiFact.json')),
                   ('BuzzFeed', R('replication_follower', 'sem2_semantics_beyond_activity_BuzzFeed.json'))):
        d = load(p)
        if d:
            k = 'cos(persona, root comment)' if 'cos(persona, root comment)' in d else [x for x in d if x.startswith('cos')][0]
            rows.append([lab, str(d['n_cascades']), f"{d[k]['auc']:.3f} [{d[k]['ci95'][0]:.3f}, {d[k]['ci95'][1]:.3f}]"])
    if rows:
        write_table('tab_semantics', ['Dataset', 'Cascades', 'Within-activity AUC of cosine'], rows, 'Semantic similarity beyond activity (stratified AUC).')

    # timing
    t = load(R('sem2_timing_bootstrap.json')); w = load(R('sem2_timing_warp.json'))
    if t and w:
        rows = []
        for n in t['variants']:
            bt = t.get('paired_bootstrap_vs_first', {}).get(n); bw = w.get('paired_bootstrap_vs_first', {}).get(n)
            f = lambda b: '--' if not b else f"{b['delta_ll_mean']:+.3f} [{b['ci95'][0]:+.3f}, {b['ci95'][1]:+.3f}]"
            rows.append([n, f"{t['variants'][n]['eval_ll']:.3f}", f"{w['variants'][n]['eval_ll']:.3f}", f(bt), f(bw)])
        write_table('tab_timing', ['Funnel', 'LL (one scale)', 'LL (warp)', 'Seven minus this (one scale)', 'Seven minus this (warp)'], rows, 'Arrival-time likelihood of the funnel variants (held out).')
        fig, ax = plt.subplots(figsize=(5, 3)); names = list(t['variants'])
        ax.bar(np.arange(len(names)) - .2, [t['variants'][n]['eval_ll'] for n in names], .4, label='one time scale')
        ax.bar(np.arange(len(names)) + .2, [w['variants'][n]['eval_ll'] for n in names], .4, label='with warp')
        ax.axhline(t['observed']['ref_empirical_heldout_ll'], color='k', ls='--', lw=.7, label='empirical histogram')
        ax.set_xticks(range(len(names))); ax.set_xticklabels(['7', '5', '3', 'S-I-R'][:len(names)]); ax.set_ylabel('held-out log-lik. / participant'); ax.legend(fontsize=7)
        fig.tight_layout(); fig.savefig(os.path.join(FIG, 'fig_timing.pdf')); plt.close(fig)

    # interventions
    iv = load(R('sem2_interventions.json'))
    if iv:
        fig, axs = plt.subplots(1, 2, figsize=(7, 3))
        ks = sorted({int(k) for s in iv['immunisation'].values() for k in s})
        for s, v in iv['immunisation'].items():
            axs[0].plot(ks, [100 * v[str(k)]['relative_reduction'] for k in ks], marker='o', label=s)
        axs[0].set_xscale('log'); axs[0].set_xlabel('users blocked'); axs[0].set_ylabel('reduction of expected size (%)'); axs[0].legend(fontsize=6)
        f = sorted(iv['downrank'], key=float)
        axs[1].plot([float(x) for x in f], [100 * iv['downrank'][x]['relative_to_baseline'] for x in f], marker='o'); axs[1].set_xlabel('root-post audience factor'); axs[1].set_ylabel('expected size (% of baseline)')
        fig.tight_layout(); fig.savefig(os.path.join(FIG, 'fig_interventions.pdf')); plt.close(fig)
    print('done')


if __name__ == '__main__':
    main()
