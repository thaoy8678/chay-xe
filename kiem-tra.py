# Kiểm tra events.json trước khi đưa lên: python3 kiem-tra.py
import json, re, sys
T = re.compile(r'^\d{4}-\d\d-\d\dT\d\d:\d\d$'); S = set('nk xk dh bw bt bx sb ak hp hv lt gb sh ub'.split())
d = json.load(open('events.json', encoding='utf-8')); loi = []; ids = set()
if not T.match(d.get('at', '')): loi.append('at sai dạng giờ')
if not d.get('flights') or not all(re.match(r'^\d\d:\d\d$', x) for x in d['flights']): loi.append('flights sai')
for e in d['events']:
    i = e.get('id', '?')
    if not re.match(r'^[a-z0-9-]{4,80}$', i) or i in ids: loi.append(i + ': id sai hoặc trùng')
    ids.add(i)
    for k in 'title start end place spot hotFrom hotTo closed tip url status banFrom banTo banSpots'.split():
        if not isinstance(e.get(k), str): loi.append(f'{i}: thiếu {k}')
    if not e.get('title') or not T.match(e.get('start', '')): loi.append(i + ': thiếu tên hoặc giờ')
    for k in 'end hotFrom hotTo banFrom banTo'.split():
        if e.get(k) and not T.match(e[k]): loi.append(f'{i}: {k} sai dạng giờ')
    if bool(e.get('hotFrom')) != bool(e.get('hotTo')) or (e.get('hotFrom') and e['hotFrom'] >= e['hotTo']): loi.append(i + ': hotFrom, hotTo không khớp')
    if e.get('spot') and e['spot'] not in S: loi.append(i + ': spot lạ')
    if set((e.get('banSpots') or '').split()) - S: loi.append(i + ': banSpots lạ')
    if e.get('url') and not e['url'].startswith('https://'): loi.append(i + ': url phải là https')
print('\n'.join(loi) or f"OK, {len(ids)} sự kiện"); sys.exit(bool(loi))
