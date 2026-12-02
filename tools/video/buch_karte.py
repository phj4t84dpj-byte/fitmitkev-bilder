# Buch-Einblendung für Buch-Reels (Kev 2.12.2026: „viele haben keinen Ton“): Karte mit Buchcover,
# „Aus meinem Buch …“ und „Link im 1. Kommentar“. Erzeugt buch_overlay/<buch>.png (720x1280, transparent).
# Lokal: python3 tools/video/buch_karte.py
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
F = lambda n, s: ImageFont.truetype(os.path.join(B, 'tools/fonts', n), s)
W, H = 720, 1280
BUECHER = {
 'weihnachtsbaeckerei': ('mails/cover-weihnachten.jpg', 'Weihnachtsbäckerei in leicht', '#8C1C24'),
 'wohlfuehlkueche': ('mails/cover-wohlfuehlkueche.jpg', 'Wohlfühlküche in leicht', '#A2462B'),
 'festtagskueche': ('verkaufsseite/festtag-cover-festtagskueche.jpg', 'Festtagsküche in leicht', '#1E2A4A'),
}
def karte(key):
    cov, titel, farbe = BUECHER[key]
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    x0, y0, cw, ch = 34, 830, 652, 176
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 6, x0 + cw, y0 + ch + 6), 26, fill=(0, 0, 0, 90))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, y0, x0 + cw, y0 + ch), 26, fill=(255, 255, 255, 246))
    c = Image.open(os.path.join(B, cov)).convert('RGB'); ch2 = ch - 28; c = c.resize((int(c.width * ch2 / c.height), ch2), Image.LANCZOS)
    im.paste(c, (x0 + 16, y0 + 14))
    tx = x0 + 16 + c.width + 20
    d.text((tx, y0 + 18), 'Rezept aus meinem Buch', font=F('Poppins-SemiBold.ttf', 24), fill='#555555')
    tf = 30
    while F('Poppins-Bold.ttf', tf).getlength(titel) > x0 + cw - tx - 16: tf -= 1
    d.text((tx, y0 + 52), titel, font=F('Poppins-Bold.ttf', tf), fill=farbe)
    # Knopf „Link im 1. Kommentar ↓“
    by = y0 + 106; t = 'Link im 1. Kommentar'; f = F('Poppins-Bold.ttf', 24); tw = f.getlength(t)
    d.rounded_rectangle((tx, by, tx + tw + 62, by + 50), 25, fill=farbe)
    d.text((tx + 20, by + 9), t, font=f, fill='white')
    ax = tx + tw + 38; d.polygon([(ax - 9, by + 20), (ax + 9, by + 20), (ax, by + 33)], fill='white'); d.rectangle((ax - 3, by + 12, ax + 3, by + 21), fill='white')
    out = os.path.join(B, 'buch_overlay', key + '.png'); im.save(out); print(out)
if __name__ == '__main__':
    for k in BUECHER: karte(k)
