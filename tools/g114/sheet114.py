# Kontaktbögen G114 (Mo 7.12.): 4 × 3 Boards je Bogen in Posting-Reihenfolge, mit dem schon eingeplanten Beitrag (13:00), damit der ganze Tag zu sehen ist.
import json, os
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); REPO = '/home/claude/fitmitkev-bilder'
SP = '/tmp/claude-0/-home-claude/62a14d94-6bfc-5e5c-b2da-15988fbe030e/scratchpad'
posts = json.load(open(f'{D}/out/g114_posts.json'))
alle = [(p['date'][11:16], p['alt'], f"{REPO}/mehrwert/MW15-Lebkuchen.jpg" if p['key'] == 'MW15' else f"{REPO}/boards/{p['media'].split('/')[-1]}", False) for p in posts]
alle += [('13:00', 'Apfel-Zimt-Kuchen nach Amish-Art', f'{REPO}/boards/US1-ApfelZimtAmish-ohneBox.jpg', True)]
alle.sort()
F = ImageFont.truetype(f'{REPO}/tools/fonts/Poppins-Bold.ttf', 27)
W, H = 540, 675
for s, chunk in enumerate([alle[:12], alle[12:]]):
    rows = (len(chunk) + 3) // 4
    sh = Image.new('RGB', (4 * W, rows * (H + 44)), 'white'); d = ImageDraw.Draw(sh)
    for i, (t, name, pfad, fest) in enumerate(chunk):
        x, y = (i % 4) * W, (i // 4) * (H + 44)
        sh.paste(Image.open(pfad).resize((W, H), Image.LANCZOS), (x, y + 44))
        d.rectangle((x, y, x + W, y + 44), fill=(20, 90, 40) if fest else (30, 30, 30))
        d.text((x + 10, y + 5), f"{t} · {name[:26]}" + (' ✓' if fest else ''), fill=(255, 220, 0), font=F)
    sh.save(f'{SP}/Kontaktbogen-Montag-{s + 1}.jpg', quality=86); print('Bogen', s + 1, len(chunk))
