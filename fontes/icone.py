from playwright.sync_api import sync_playwright
import glob
S='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" fill="#24476a"/><rect width="96" height="512" fill="#f3bf73"/><rect x="150" y="130" width="272" height="252" rx="18" fill="#fff"/><path d="M190 300h192M190 340h120" stroke="#b9c8d3" stroke-width="12" stroke-linecap="round"/><path d="M206 206l44 44 92-84" fill="none" stroke="#2f567d" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/></svg>'
with sync_playwright() as p:
    try: b=p.chromium.launch()
    except Exception: b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0])
    for n,f in ((192,'icone-192'),(512,'icone-512'),(180,'apple-touch-icon')):
        g=b.new_page(viewport={'width':n,'height':n}); g.set_content(f'<style>*{{margin:0}}svg{{display:block;width:{n}px}}</style>'+S); g.screenshot(path=f'icones/{f}.png')
