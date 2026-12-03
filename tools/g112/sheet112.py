# Kontaktbögen G112: 4 × 3 Boards je Bogen, nummeriert in Posting-Reihenfolge (nicht ins boards/).
import json, os
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
SP = '/tmp/claude-0/-home-claude/62a14d94-6bfc-5e5c-b2da-15988fbe030e/scratchpad'
posts = json.load(open(f'{D}/out/g112_posts.json'))
F = ImageFont.truetype('/home/claude/ws/fonts/gf/ofl/poppins/Poppins-Bold.ttf', 30) if os.path.exists('/home/claude/ws/fonts/gf/ofl/poppins/Poppins-Bold.ttf') else ImageFont.load_default()
W, H = 540, 675
for s, chunk in enumerate([posts[:12], posts[12:]]):
    sh = Image.new('RGB', (4 * W, 3 * (H + 44)), 'white'); d = ImageDraw.Draw(sh)
    for i, p in enumerate(chunk):
        n = s * 12 + i + 1; x, y = (i % 4) * W, (i // 4) * (H + 44)
        im = Image.open('/home/claude/fitmitkev-bilder/mehrwert/MW13-Nikolausteller.jpg' if p['key'] == 'MW13' else f"{D}/out/G112-{p['key']}-ohneBox.jpg").resize((W, H), Image.LANCZOS); sh.paste(im, (x, y + 44))
        d.rectangle((x, y, x + W, y + 44), fill=(30, 30, 30))
        d.text((x + 10, y + 4), f"{n}. {p['date'][11:16]} · {p['alt'][:30]}", fill=(255, 220, 0), font=F)
    sh.save(f'{SP}/g112{"ab"[s]}.jpg', quality=85); print('Bogen', s + 1, len(chunk))
