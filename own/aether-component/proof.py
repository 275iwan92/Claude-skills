"""AETHER proof engine: python proof.py fragment.html [repo]. Renders the fragment with dist CSS/JS, screenshots 1440/1024/390 in light and dark, runs ui-lint."""
import io, os, re, sys, html, subprocess, tempfile
repo = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else os.path.expanduser('~/Herd/devlib2')).replace(os.sep, '/')
frag = io.open(sys.argv[1], encoding='utf-8').read()
out = tempfile.mkdtemp(prefix='aether-proof-').replace(os.sep, '/')
lint = io.open(os.path.expanduser('~/.claude/skills/ui-visual-qa/scripts/ui-lint.js'), encoding='utf-8').read()
chrome = os.environ.get('CHROME', 'C:/Program Files/Google/Chrome/Application/chrome.exe')
page, wrap = repo + '/demo/_proof.html', repo + '/demo/_proofw.html'
LINT = '<script>%s</script><pre id="dl2log"></pre><script>addEventListener("load",()=>setTimeout(()=>{dl2log.textContent="LOG"+JSON.stringify(window.uiLint())+"ENDLOG"},800))</script>'
def write(path, text): io.open(path, 'w', encoding='utf-8').write(text)
def run(profile, *args):
    return subprocess.run([chrome, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--virtual-time-budget=4000', f'--user-data-dir={out}/{profile}', *args], capture_output=True, timeout=60).stdout.decode('utf-8', 'replace')
try:
    for theme in ('light', 'dark'):
        base = ('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><link rel="stylesheet" href="../dist/devlib2.css"><style>*{transition:none!important}</style><body style="margin:0;padding:16px">'
                + frag + '<script src="../dist/devlib2.js"></script><script>addEventListener("load",()=>setTimeout(()=>document.documentElement.setAttribute("data-dl2-theme","' + theme + '"),200))</script>')
        for width in (1440, 1024, 390):
            name = f'{theme}-{width}'
            write(page, base)
            target, win = page, width
            if width < 500:
                write(wrap, f'<!doctype html><body style="margin:0;background:#888"><iframe src="_proof.html" width="{width}" height="1000" style="border:0"></iframe>')
                target, win = wrap, 500
            run('s' + name, f'--window-size={win},1000', f'--screenshot={out}/{name}.png', 'file:///' + target)
            write(page, base + LINT.replace('%s', lint))
            dom = run('l' + name, f'--window-size={max(width, 500)},1000', '--dump-dom', 'file:///' + page)
            found = re.search(r'>LOG(.*?)ENDLOG<', dom, re.S)
            note = ' (lint at 500, not 390)' if width < 500 else ''
            print(f'{out}/{name}.png', html.unescape(found.group(1))[:400] if found else 'NO LINT LOG', note)
finally:
    for f in (page, wrap):
        if os.path.exists(f): os.remove(f)
