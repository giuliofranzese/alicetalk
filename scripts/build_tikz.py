"""Compile the paper's TikZ figures to standalone PDFs and PNGs.

Usage: python tikzbuild.py <iclr dir> <build dir> <out dir>
Copies the needed sources into the build dir (the paper repo is not modified).
"""
import os, shutil, subprocess, sys, glob

iclr, build, out = [os.path.abspath(a) for a in sys.argv[1:4]]
os.makedirs(build, exist_ok=True)
os.makedirs(out, exist_ok=True)
for sub in ['config', 'figures/icons']:
    shutil.copytree(os.path.join(iclr, sub), os.path.join(build, sub), dirs_exist_ok=True)
for f in glob.glob(os.path.join(iclr, 'figures', '*.tex')) + glob.glob(os.path.join(iclr, 'figures', '*.py')):
    shutil.copy(f, os.path.join(build, 'figures'))
shutil.copy(os.path.join(iclr, 'math_commands.sty'), build)

WRAP = r"""\documentclass{article}
\usepackage[paperwidth=60cm,paperheight=60cm,margin=1cm]{geometry}
\usepackage{times}
\input{config/packages}
\input{config/acronyms}
\usepackage{math_commands}
\input{config/notation}
\newif\ifarchdetail
\archdetailfalse
\usepackage[active,tightpage]{preview}
\PreviewEnvironment{tikzpicture}
\setlength\PreviewBorder{6pt}
\renewcommand{\resizebox}[3]{#3}
\begin{document}
\input{figures/%s}
\end{document}
"""
names = sys.argv[4:] or ['architecture_v2', 'architecture_detail', 'context-relation-graph', 'induced-latents',
                         'alice-overview-a', 'alice-overview-b', 'alice-detail', 'architecture']
for n in names:
    tex = os.path.join(build, f'w_{n}.tex')
    open(tex, 'w', encoding='utf8').write(WRAP % n)
    r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', f'w_{n}.tex'],
                       cwd=build, capture_output=True, text=True, errors='ignore')
    pdf = os.path.join(build, f'w_{n}.pdf')
    if r.returncode != 0 or not os.path.exists(pdf):
        tail = [l for l in r.stdout.splitlines() if l.startswith('!') or 'Error' in l or l.startswith('l.')]
        print(n, 'FAILED', tail[:6])
        continue
    subprocess.run(['pdftocairo', '-png', '-r', '300', pdf, os.path.join(out, f'tikz_{n}')], cwd=build)
    pages = sorted(glob.glob(os.path.join(out, f'tikz_{n}-*.png')))
    print(n, 'ok', [(os.path.basename(p), os.path.getsize(p) // 1024) for p in pages])
