"""Preview page for the spins blog post (build/blog-spins). Output: build/site-system/spins-preview.html"""
import base64, io, re
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parents[2]; B = R / 'build/blog-spins'
im = Image.open(B / 'Figure Skating Spins Explained.webp'); im.thumbnail((1200, 1200)); buf = io.BytesIO(); im.save(buf, 'WEBP', quality=80)
img = 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode()
H1 = 'Figure Skating Spins Explained: Upright, Sit, Camel and Layback'
DESC = 'The three basic spin positions (upright, sit, camel), the layback, how spins are named and scored, and the 2026–27 base values for each spin.'
ALT = 'Illustration: four skaters show the basic spin positions, Upright, Sit, Camel and Layback, above circular tracings on the ice while a coach watches at an indoor rink'
nav, body, end = [(B / f).read_text() for f in ('nav.html', 'body.html', 'end.html')]
# mark the coach-practice paragraph for review
body = body.replace('<p>Skaters usually learn spins in this order', '<p style="background:#fff8e1;outline:2px dashed #f0d48a;outline-offset:3px">Skaters usually learn spins in this order', 1)
facts = [
 ('A spin = at least 3 revolutions; a position counts after 2 uninterrupted revolutions', 'ISU TPH Singles 2026–27, p. 14; USFS Rulebook rule 6103, p. 163'),
 ('Definitions of upright, sit, camel; non-basic positions', 'ISU TPH p. 14; USFS rule 6103 (A), p. 164'),
 ('Layback, sideways leaning, Biellmann = upright; free leg optional; women\'s SP: 8 revolutions before Biellmann counts', 'ISU TPH pp. 14–15'),
 ('Codes F / C / Co / U L C S / levels / V', 'ISU Communication 2786 (SOV 2026/27), pp. 6–9'),
 ('Different character in a well-balanced free skate', 'USFS rule 6103 (E), p. 164; ISU TPH p. 15'),
 ('Combination: 2 positions × 2 revolutions; all three for full value; V row; change of foot 3 + 3; spinning centers', 'ISU TPH pp. 14, 16, 18'),
 ('Flying spin: named by landing position, no rotation before take-off, flying entry vs flying spin, final wind-up', 'ISU TPH pp. 15–16; USFS rule 6103 (D)(3), p. 164'),
 ('Levels B–4 = 0–4 features; list of features; 6 mandatory features for level 4; features count once per program', 'USFS rule 6921 (C), p. 173; ISU TPH pp. 16–17'),
 ('All base values in the table (B–4), incl. CCoSp4 / FCCoSp4 = 4.20 the maximum', 'ISU Communication 2786, pp. 6–9'),
 ('Choreographic spin (FAQ)', 'USFS rule 6103 (D)(4), p. 164; ISU TPH p. 13'),
]
rows = ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in facts)
css = """:root{--teal:#0d7d76;--line:#bfe9e6}body{margin:0;background:#f4f7f7;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;color:#111}
.wrap{max-width:860px;margin:0 auto;padding:24px 16px 64px}.meta{background:#fff;border:1px solid var(--line);border-radius:10px;padding:16px 20px;margin-bottom:16px;font-size:14px;line-height:1.5}
.meta b{color:var(--teal)}.ask{background:#fff8e1;border:1px solid #f0d48a;border-radius:10px;padding:14px 18px;margin:16px 0;font-size:14px}
article{background:#fff;border-radius:10px;padding:28px 32px;line-height:1.65;font-size:16px}article h1{font-size:30px;line-height:1.2;margin:0 0 20px}article img{width:100%;border-radius:6px;margin:8px 0 20px}
.ks-faq summary{font-size:16px}table.s{width:100%;border-collapse:collapse;font-size:13px}table.s td,table.s th{border:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}
@media(max-width:640px){article{padding:18px 14px}article h1{font-size:24px}}"""
page = f"""<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Превью: {H1}</title>
<meta name="claude:search" content="Preview of a Krigor Studio blog post about figure skating spins: the upright, sit and camel positions, the layback, spin codes, levels and 2026-27 base values, with a fact-check table and notes for review.">
<style>{css}</style></head><body><div class="wrap">
<div class="meta"><div><b>URL</b> /blog/figure-skating-spins-explained</div><div><b>Заголовок (H1 / SEO)</b> {H1}</div><div><b>Description / excerpt</b> {DESC}</div><div><b>Рубрика</b> Skating Fundamentals · <b>Автор</b> Igor Lukanin · <b>Публикация</b> по расписанию — сб 02.01.2027, 09:00</div><div><b>Запросы</b> figure skating spins, types of spins in figure skating, camel spin, sit spin, layback spin</div><div><b>Alt обложки</b> {ALT}</div></div>
<article><h1>{H1}</h1>{nav}<img src="{img}" alt="{ALT}">{body}{end}</article>
<div class="meta" style="margin-top:16px"><b>Сверка фактов</b><table class="s"><tr><th>Утверждение</th><th>Первоисточник</th></tr>{rows}</table></div>
<div class="ask"><b>Нужно от вас:</b> подтвердить формулировку из практики тренера (выделена жёлтым в разделе «Where to start»; в правилах её нет): порядок освоения — two-foot spin → one-foot upright → sit и camel → layback → комбинации и вращения с прыжка. Все остальные утверждения статьи — из правил ISU и USFS 2026–27 (таблица выше).</div>
</div></body></html>"""
(R / 'build/site-system/spins-preview.html').write_text(page)
print(len(page))
