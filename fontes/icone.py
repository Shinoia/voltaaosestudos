from playwright.sync_api import sync_playwright
import glob, base64
S='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" fill="#a9794a"/><rect x="58" y="58" width="396" height="396" rx="14" fill="#24493c"/><path d="M150 248l76 76 142-150" fill="none" stroke="#f9dd8a" stroke-width="46" stroke-linecap="round" stroke-linejoin="round"/><path d="M170 392h172" stroke="#cfe0d4" stroke-width="14" stroke-dasharray="26 22" stroke-linecap="round"/></svg>'
F=''.join('@font-face{font-family:A;font-weight:%d;src:url(data:font/woff2;base64,%s)}'%(w,base64.b64encode(open(glob.glob(f'/home/claude/node_modules/@fontsource/atkinson-hyperlegible/files/*-latin-{w}-normal.woff2')[0],'rb').read()).decode()) for w in (400,700))
H='<style>'+F+'''*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:#24493c;border:30px solid #a9794a;padding:52px 64px;font-family:A;color:#fbfdf6;position:relative}
h1{font-size:104px;line-height:1.02;color:#f9dd8a}p{font-size:46px;line-height:1.3;margin-top:28px}ul{list-style:none;padding:0;position:absolute;left:64px;right:64px;bottom:44px;border-top:4px dashed #7fa08f;padding-top:26px;display:flex;justify-content:space-between;font-size:36px;color:#cfe0d4}
svg{position:absolute;right:64px;top:62px;width:190px;height:190px}</style><h1>Volta aos<br>Estudos</h1><svg viewBox="0 0 190 190"><path d="M22 98l48 48L168 40" fill="none" stroke="#f9dd8a" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/></svg><p>Curso gratuito, da 5ª série<br>ao fim do ensino médio</p><ul><li>Lições curtas</li><li>Simulados</li><li>Redação com nota</li></ul>'''
with sync_playwright() as p:
    try: b=p.chromium.launch()
    except Exception: b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0])
    for n in (192,512,180):
        g=b.new_page(viewport={'width':n,'height':n}); g.set_content(f'<style>*{{margin:0}}svg{{display:block;width:{n}px}}</style>'+S); g.screenshot(path=f'icones/lousa-{n}.png')
    g=b.new_page(viewport={'width':1200,'height':630}); g.set_content(H); g.wait_for_timeout(300); g.screenshot(path='og-imagem-2.jpg',type='jpeg',quality=88)
