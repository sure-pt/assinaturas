# Assinaturas SURE v8
#  - completa (emails novos): mini-cartão com linhas do «S», contactos e botões de ação
#  - curta (respostas/reencaminhamentos): duas linhas + logótipo
# Uso (a partir da raiz do repositório): python gerador/gerar.py
#   gera index.html, <consultor>.html, <consultor>-curta.html e img/ na raiz do repositório
from PIL import Image, ImageDraw, ImageFont
import os, sys
from lines_logo import render

# fotos originais (pasta permanente): C:/Users/Pedro/Documents/Codex/2026-11-10/tr/outputs
SRC = sys.argv[1] if len(sys.argv) > 1 else 'C:/Users/Pedro/Documents/Codex/2026-11-10/tr/outputs'; OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
BASE = (sys.argv[2] if len(sys.argv) > 2 else 'https://sure-pt.github.io/assinaturas/img/').rstrip('/') + '/'
V = '?v=9'; K = 3
W, TOP = 340, 128
PAPER, LINE = (246, 242, 238), (232, 225, 218)
INK, SOFT, GREY, ORANGE = '#221F20', '#383838', '#978B83', '#E96124'
VF = r'C:/Users/Pedro/Documents/Codex/2026-11-03/do/work/font-pairing-library/fonts/outfit/Outfit[wght].ttf'
LOGO = r'D:/SURE/SURE_Logo/PNG/Original/SURE_Horizontal(Original).png'
FONT = "'Outfit','Avenir Next',Avenir,'Century Gothic','Segoe UI',Roboto,Helvetica,Arial,sans-serif"

agents = [
  # foto, slug, nome, cargo, telefone, email, topo do corte, zoom
  ('retrato-relogio-fundo-laranja.png',  'diogo-sousa',       'Diogo Sousa',       'Consultor Imobiliário',  '+351 914 311 287', 'diogo.sousa@sure-pt.com',       0.10, 0.72),
  ('IMG_0014-retrato-olheiras-suavizadas.png', 'andre-silva',       'André Silva',       'Consultor Imobiliário',  '+351 939 531 835', 'andre.silva@sure-pt.com',       0.19, 0.72),
  ('retrato-fundo-laranja-enquadramento-alargado.png', 'elisabete-martins', 'Elisabete Martins', 'Consultora Imobiliária', '+351 912 427 449', 'elisabete.martins@sure-pt.com', 0.16, 0.72),
  ('retrato-fato-bege-fundo-laranja.png',  'rui-rebelo',        'Rui Rebelo',        'Consultor Imobiliário',  '+351 919 373 727', 'rui.rebelo@sure-pt.com',        0.16, 0.72),
  ('retrato-blazer-cinzento-fundo-laranja.png', 'nuno-oliveira',     'Nuno Oliveira',     'Consultor Imobiliário',  '+351 932 022 674', 'nuno.oliveira@sure-pt.com',     0.11, 0.72),
  ('retrato-camisa-branca-fundo-laranja.png',  'gardiana-rodrigues','Gardiana Rodrigues','Consultora Imobiliária', '+351 933 636 000', 'gardiana.rodrigues@sure-pt.com',0.10, 0.95),
]
ADDRESS = 'Braga, Av. Antero de Quental 84'
MAPS = 'https://maps.google.com/?q=Av.+Antero+de+Quental+84,+Braga'
SITE = 'https://www.sure-pt.com'
LEGAL = 'SURE, Lda. · Mediação imobiliária · Licença AMI n.º 28191'

def font(size, wght):
    f = ImageFont.truetype(VF, size); f.set_variation_by_axes([wght]); return f

def rounded_mask(size, r, corners=(True, True, True, True)):
    w, h = size; S = 4; m = Image.new('L', (w*S, h*S), 0); d = ImageDraw.Draw(m); R = r*S
    d.rounded_rectangle((0, 0, w*S-1, h*S-1), R, fill=255)
    tl, tr, br, bl = corners
    if not tl: d.rectangle((0, 0, R, R), fill=255)
    if not tr: d.rectangle((w*S-1-R, 0, w*S-1, R), fill=255)
    if not br: d.rectangle((w*S-1-R, h*S-1-R, w*S-1, h*S-1), fill=255)
    if not bl: d.rectangle((0, h*S-1-R, R, h*S-1), fill=255)
    return m.resize(size, Image.Resampling.LANCZOS)

def portrait(src, top, zoom, size):
    im = Image.open(src).convert('RGB'); w, h = im.size
    side = int(w*zoom); x = (w - side)//2; y = int(h*top)
    im = im.crop((x, y, x+side, y+side)).resize((size, size), Image.Resampling.LANCZOS)
    im.putalpha(rounded_mask((size, size), round(size*0.09))); return im

def logo(LH):
    src = Image.open(LOGO).convert('RGBA')
    em = src.crop((0, 0, 1420, src.height)); em = em.crop(em.getbbox())
    r, g, b, a = em.split()
    em = Image.merge('RGBA', (r.point(lambda _: 0xE9), g.point(lambda _: 0x61), b.point(lambda _: 0x24), a))
    em = em.resize((round(em.width*LH/em.height), LH), Image.Resampling.LANCZOS)
    ft = font(round(LH*0.98), 700)
    bb = ImageDraw.Draw(Image.new('RGBA', (1, 1))).textbbox((0, 0), 'SURE', font=ft, anchor='ls')
    gap, dot = round(LH*0.16), round(LH*0.2)
    im = Image.new('RGBA', (em.width + gap + bb[2] + round(LH*0.07) + dot + 4, LH), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); im.paste(em, (0, 0), em)
    base = round(LH*0.86); x = em.width + gap
    d.text((x, base), 'SURE', font=ft, fill=INK, anchor='ls')
    dx = x + bb[2] + round(LH*0.07); d.ellipse((dx, base-dot, dx+dot, base), fill=ORANGE)
    return im

os.makedirs(f'{OUT}/img', exist_ok=True)

# Linhas do «S» no cartão inteiro (v9): o topo vai na imagem do cartão e o resto
# vai como fundo da parte dos contactos, com cor lisa por baixo caso o cliente de email
# não mostre imagens de fundo.
FULLH = 318
LINES = render(W, FULLH, K, 2.4*280/FULLH, 0.55, 0.52*280/FULLH, paper=PAPER, line=LINE)
TOPBG = LINES.crop((0, 0, W*K, TOP*K))
LINES.crop((0, TOP*K, W*K, FULLH*K)).resize((W, FULLH - TOP), Image.Resampling.LANCZOS).save(f'{OUT}/img/fundo.png', optimize=True)
LG = logo(20*K)

def top_image(a, dst):
    f, slug, name, role = a[:4]
    im = TOPBG.copy().convert('RGBA')
    P, PH = 18, 92
    ph = portrait(os.path.join(SRC, f), a[6], a[7], PH*K); im.paste(ph, (P*K, P*K), ph)
    d = ImageDraw.Draw(im); tx = (P + PH + 16)*K; avail = W*K - tx - P*K
    size = 22
    while d.textlength(name, font=font(size*K, 700)) > avail: size -= 1
    d.text((tx, (P + 6)*K), name, font=font(size*K, 700), fill=INK, anchor='lt')
    d.text((tx, (P + 34)*K), role, font=font(15*K, 400), fill=SOFT, anchor='lt')
    im.paste(LG, (tx, (P + PH)*K - LG.height), LG)
    im.putalpha(rounded_mask(im.size, 14*K, (True, True, False, False)))
    im.save(dst, optimize=True)

# logótipo pequeno para a versão curta
small = logo(16*K); small.save(f'{OUT}/img/sure-logo-16.png', optimize=True)
SLW, SLH = round(small.width / K), 16

def button(href, label, filled):
    bg, fg, border = (ORANGE, '#FFFFFF', ORANGE) if filled else ('#FFFFFF', INK, '#D9D0C8')
    return (f'<td bgcolor="{bg}" style="background-color:{bg};border:1px solid {border};border-radius:999px;padding:7px 14px;mso-padding-alt:7px 14px;">'
            f'<a href="{href}" style="font-family:{FONT};font-size:12px;line-height:16px;font-weight:600;color:{fg};text-decoration:none;white-space:nowrap;display:inline-block;">{label}</a></td>')

def full(a):
    f, slug, name, role, phone, email = a[:6]; tel = phone.replace(' ', ''); wa = tel.lstrip('+')
    top_image(a, f'{OUT}/img/{slug}-cartao.png')
    link = lambda href, text: f'<a href="{href}" style="color:{INK};text-decoration:none;">{text}</a>'
    row = lambda icon, inner: (
      f'<tr><td valign="middle" width="15" style="padding:0 10px 6px 0;width:15px;">'
      f'<img src="{BASE}icon-{icon}.png{V}" width="15" height="15" alt="" style="display:block;width:15px;height:15px;border:0;"></td>'
      f'<td valign="middle" style="padding:0 0 6px 0;font-family:{FONT};font-size:13px;line-height:17px;color:{INK};">{inner}</td></tr>')
    return f'''<table cellpadding="0" cellspacing="0" border="0" role="presentation" width="{W}" style="border-collapse:separate;width:{W}px;font-family:{FONT};">
  <tr><td style="padding:0;line-height:0;font-size:0;"><img src="{BASE}{slug}-cartao.png{V}" width="{W}" height="{TOP}" alt="{name} – {role}, SURE." style="display:block;width:{W}px;height:{TOP}px;border:0;font-family:{FONT};font-size:17px;line-height:22px;font-weight:bold;color:{INK};"></td></tr>
  <tr><td bgcolor="#F6F2EE" background="{BASE}fundo.png{V}" style="background-color:#F6F2EE;background-image:url('{BASE}fundo.png{V}');background-repeat:no-repeat;background-position:left top;border-radius:0 0 14px 14px;padding:2px 18px 16px 18px;">
    <table cellpadding="0" cellspacing="0" border="0" role="presentation" style="border-collapse:collapse;">
      {row('telefone', link('tel:' + tel, phone))}
      {row('email', link('mailto:' + email, email))}
      {row('morada', link(MAPS, ADDRESS))}
    </table>
    <table cellpadding="0" cellspacing="0" border="0" role="presentation" style="border-collapse:separate;margin:8px 0 0 0;"><tr>
      {button(f'https://wa.me/{wa}', 'Falar no WhatsApp', True)}
      <td width="8" style="width:8px;font-size:0;line-height:0;">&nbsp;</td>
      {button(SITE, 'Visitar sure-pt.com', False)}
    </tr></table>
    <div style="padding:14px 0 0 0;font-family:{FONT};font-size:10px;line-height:14px;color:{GREY};">{LEGAL}</div>
  </td></tr>
</table>'''

def short(a):
    f, slug, name, role, phone, email = a[:6]; tel = phone.replace(' ', ''); wa = tel.lstrip('+')
    lk = lambda href, text, c=SOFT, w='normal': f'<a href="{href}" style="color:{c};font-weight:{w};text-decoration:none;">{text}</a>'
    dot = f'<span style="color:{ORANGE};">&nbsp;·&nbsp;</span>'
    return f'''<table cellpadding="0" cellspacing="0" border="0" role="presentation" style="border-collapse:collapse;font-family:{FONT};">
  <tr><td style="font-family:{FONT};font-size:14px;line-height:20px;color:{INK};"><b style="font-weight:bold;">{name}</b><span style="color:{SOFT};">&nbsp;&nbsp;{role}</span></td></tr>
  <tr><td style="padding:2px 0 8px 0;font-family:{FONT};font-size:13px;line-height:18px;color:{SOFT};">{lk('tel:' + tel, phone)}{dot}{lk(f'https://wa.me/{wa}', 'WhatsApp', ORANGE, '600')}{dot}{lk(SITE, 'sure-pt.com')}</td></tr>
  <tr><td><table cellpadding="0" cellspacing="0" border="0" role="presentation" style="border-collapse:collapse;"><tr>
    <td valign="middle" style="padding:0 10px 0 0;"><img src="{BASE}sure-logo-16.png{V}" width="{SLW}" height="{SLH}" alt="SURE." style="display:block;width:{SLW}px;height:{SLH}px;border:0;font-family:{FONT};font-weight:bold;color:{INK};"></td>
    <td valign="middle" style="font-family:{FONT};font-size:10px;line-height:14px;color:{GREY};">SURE, Lda. · AMI 28191</td>
  </tr></table></td></tr>
</table>'''

cards = []
for a in agents:
    sf, ss = full(a), short(a)
    for kind, body in (('', sf), ('-curta', ss)):
        open(f'{OUT}/{a[1]}{kind}.html', 'w', encoding='utf-8').write(
            f'<!doctype html><html lang="pt"><head><meta charset="utf-8"><title>Assinatura{kind.replace("-", " ")} – {a[2]}</title></head>'
            f'<body style="margin:24px;background:#fff;">\n{body}\n</body></html>\n')
    cards.append(f'''<section>
  <h2>{a[2]}</h2>
  <div class="pair">
    <div><p class="lbl">1 · Completa <span>emails novos</span></p><div class="sig" id="{a[1]}">{sf}</div>
      <button onclick="copySig('{a[1]}', this)">Copiar completa</button></div>
    <div><p class="lbl">2 · Curta <span>respostas e reencaminhamentos</span></p><div class="sig" id="{a[1]}-curta">{ss}</div>
      <button class="sec" onclick="copySig('{a[1]}-curta', this)">Copiar curta</button></div>
  </div>
</section>''')

page = '''<!doctype html><html lang="pt"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Assinaturas SURE</title><style>
body{font-family:Arial,sans-serif;background:#ECE6DF;margin:0;padding:32px 16px;color:#221F20}
main{max-width:860px;margin:0 auto}
h1{margin:0 0 6px;font-size:24px}
.intro{margin:0 0 24px;color:#5a524d;font-size:14px;line-height:1.5}
.setup{background:#221F20;color:#F6F2EE;border-radius:16px;padding:20px 24px;margin:0 0 20px;font-size:14px;line-height:1.6}
.setup h2{color:#E96124;margin:0 0 8px;font-size:13px;text-transform:uppercase;letter-spacing:.08em}
.setup ol{margin:0;padding-left:20px}.setup b{color:#fff}
section{background:#fff;border-radius:16px;padding:20px 24px;margin:0 0 20px}
section>h2{font-size:12px;text-transform:uppercase;letter-spacing:.08em;color:#8a817b;margin:0 0 16px}
.pair{display:flex;flex-wrap:wrap;gap:28px;align-items:flex-start}
.lbl{margin:0 0 10px;font-size:13px;font-weight:bold}.lbl span{font-weight:normal;color:#8a817b;margin-left:4px}
button{margin-top:14px;background:#E96124;color:#fff;border:0;border-radius:8px;padding:9px 16px;font-size:14px;cursor:pointer}
button.sec{background:#221F20}
</style></head><body><main>
<h1>Assinaturas de email – SURE</h1>
<p class="intro">Cada consultor tem duas assinaturas: a completa para emails novos e a curta para respostas. Com o passo 3, o Gmail escolhe sozinho a certa.</p>
<div class="setup"><h2>Configurar no Gmail (uma vez, 2 minutos)</h2><ol>
<li>Abrir esta página no Chrome. Carregar em <b>Copiar completa</b>.</li>
<li>No Gmail: ⚙️ → <b>Ver todas as definições</b> → separador <b>Geral</b> → <b>Assinatura</b> → <b>Criar nova</b> → nome «SURE completa» → colar (Ctrl+V).</li>
<li>Voltar aqui, <b>Copiar curta</b>, criar outra com o nome «SURE curta» e colar.</li>
<li>Logo por baixo, em <b>Predefinições da assinatura</b>: «Para novos emails» → <b>SURE completa</b>; «Ao responder/reencaminhar» → <b>SURE curta</b>.</li>
<li>Ir ao fundo da página e carregar em <b>Guardar alterações</b>.</li></ol></div>
''' + '\n'.join(cards) + '''
</main><script>
function copySig(id, btn){const el=document.getElementById(id);const r=document.createRange();r.selectNodeContents(el);
const s=getSelection();s.removeAllRanges();s.addRange(r);document.execCommand('copy');s.removeAllRanges();
const t=btn.textContent;btn.textContent='Copiada \u2713';setTimeout(()=>btn.textContent=t,1500)}
</script></body></html>'''
open(f'{OUT}/index.html', 'w', encoding='utf-8').write(page)
print('ok')
