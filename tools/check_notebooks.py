#!/usr/bin/env python3
"""check_notebooks.py -- execute every notebook and compare its outputs with
the outputs printed in the book (labs/<id>.py.out and labs/<id>.R.out).

Logic
  - notebooks/<key>_labs.ipynb: run all cells with nbclient; the lab id of
    each code cell is named in the Markdown cell just before it.
  - notebooks/<key>_labs.Rmd: run all R chunks in ONE R session, as knitting
    does (each chunk is named by its lab id), and split the output per chunk.
Exit 1 on any error or difference.  Run from the repository root."""
import glob, os, re, subprocess, sys, tempfile
import nbformat
from nbclient import NotebookClient

def norm(s):
    return '\n'.join(l.rstrip() for l in s.strip().splitlines())
bad = 0
for path in sorted(glob.glob('notebooks/*_labs.ipynb')):
    nb = nbformat.read(path, as_version=4)
    for c in nb.cells:
        if c.cell_type == 'code':
            c.outputs = []
    with tempfile.TemporaryDirectory() as tmp:
        NotebookClient(nb, timeout=600, kernel_name='python3', resources={'metadata': {'path': tmp}}).execute()
    lab, n = None, 0
    for c in nb.cells:
        if c.cell_type == 'markdown':
            m = re.search(r'`(lab[^`]+)`', c.source)
            lab = m.group(1) if m else lab
            continue
        n += 1
        got = ''.join(o.get('text', '') for o in c.outputs if o.output_type == 'stream')
        err = any(o.output_type == 'error' for o in c.outputs)
        want = open('labs/%s.py.out' % lab, encoding='utf-8').read()
        if err or norm(got) != norm(want):
            bad += 1; print('PY %s %s: differs from the book' % (path, lab))
    print('%s: %d cells' % (path, n))
for path in sorted(glob.glob('notebooks/*_labs.Rmd')):
    text = open(path, encoding='utf-8').read()
    chunks = re.findall(r'```\{r ([^}]+)\}\n(.*?)\n```', text, re.S)
    script = ''.join('cat("@@CHUNK %s\\n")\n%s\n' % (lab, code) for lab, code in chunks)
    with tempfile.TemporaryDirectory() as tmp:
        f = os.path.join(tmp, 'purl.R'); open(f, 'w', encoding='utf-8').write(script)
        r = subprocess.run(['Rscript', '--vanilla', '-e', 'source("%s", print.eval = TRUE)' % f],
                           capture_output=True, text=True, cwd=tmp)
    if r.returncode:
        bad += 1; print('R  %s: error\n%s' % (path, r.stderr[-400:])); continue
    parts = dict(re.findall(r'@@CHUNK (\S+)\n(.*?)(?=@@CHUNK |\Z)', r.stdout, re.S))
    for lab, _ in chunks:
        want = open('labs/%s.R.out' % lab, encoding='utf-8').read()
        if norm(parts.get(lab, '')) != norm(want):
            bad += 1; print('R  %s %s: differs from the book' % (path, lab))
    print('%s: %d chunks' % (path, len(chunks)))
print('notebook problems:', bad)
sys.exit(1 if bad else 0)
