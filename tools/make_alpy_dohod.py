import sys, random
sys.path.insert(0, '/home/claude/work')
from szlib import *

n = 9; sl = {}
PAL = {
    'dawn':  ('#F9C8A0', '#F4A3A8', '#8E7BB5', '#6C6A9E', '#4B4F86', '#2F3766', '#FFE3B8'),
    'day':   ('#8FD0F5', '#CDEBFA', '#7FA6C9', '#5E86AE', '#3F6890', '#23496E', '#FFFFFF'),
    'gold':  ('#FFB86B', '#FFD9A0', '#B98466', '#8A6756', '#5F4B4A', '#33303B', '#FFF1C9'),
    'night': ('#0E1A3A', '#2A3B6E', '#3B4A7A', '#2C3966', '#1E2A52', '#121B38', '#E8EEFF'),
}


def ridge(y, amp, seed, w=1080, step=60):
    random.seed(seed)
    pts, x = [], 0
    while x <= w + step:
        pts.append((x, y - random.uniform(0.2, 1) * amp))
        x += step * random.uniform(.6, 1.4)
    return pts


def peaks(base, h, seed, n=4):
    random.seed(seed)
    out = []
    xs = sorted(random.uniform(-80, 1160) for _ in range(n))
    for x in xs:
        hh = h * random.uniform(.7, 1.15); ww = random.uniform(260, 420)
        out.append((x, base, hh, ww))
    return out


def scene_svg(kind='day', seed=1, lake=True, trees=True, H=1350):
    s1, s2, m1, m2, m3, m4, snow = PAL[kind]
    g = f'''<svg width="1080" height="{H}" viewBox="0 0 1080 {H}" style="position:absolute;inset:0"><defs>
<linearGradient id="sk{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{s1}"/><stop offset="1" stop-color="{s2}"/></linearGradient>
<linearGradient id="lk{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{m2}"/><stop offset="1" stop-color="{m4}"/></linearGradient></defs>
<rect width="1080" height="{H}" fill="url(#sk{seed})"/>'''
    if kind == 'night':
        random.seed(seed)
        g += ''.join(f'<circle cx="{random.randint(0,1080)}" cy="{random.randint(0,500)}" r="{random.choice([1.5,2,2.5])}" fill="#fff" opacity="{random.uniform(.4,1):.2f}"/>' for _ in range(90))
        g += '<circle cx="800" cy="210" r="60" fill="#F4F1DE"/>'
    else:
        g += f'<circle cx="{[760,300,540,820][seed%4]}" cy="{300 if kind!="gold" else 520}" r="{90 if kind!="day" else 70}" fill="#FFF6DA" opacity=".9"/>'
    # дальние вершины со снегом
    for i, (col, base, hh, sd) in enumerate([(m1, 760, 430, seed), (m2, 840, 360, seed + 7)]):
        for x, b, h, w in peaks(base, hh, sd, 4 if i == 0 else 5):
            g += f'<path d="M{x-w/2:.0f},{b} L{x:.0f},{b-h:.0f} L{x+w/2:.0f},{b} Z" fill="{col}"/>'
            if i == 0:
                g += f'<path d="M{x-w*.16:.0f},{b-h*.68:.0f} L{x:.0f},{b-h:.0f} L{x+w*.16:.0f},{b-h*.68:.0f} L{x+w*.06:.0f},{b-h*.6:.0f} L{x-w*.04:.0f},{b-h*.7:.0f} Z" fill="{snow}" opacity=".95"/>'
    g += f'<rect x="0" y="830" width="1080" height="{H-830}" fill="{m2}"/>'
    pts = ridge(900, 90, seed + 3)
    g += '<path d="M0,' + f'{H} ' + ' '.join(f'L{x:.0f},{y:.0f}' for x, y in pts) + f' L1080,{H} Z" fill="{m3}"/>'
    if lake:
        g += f'<path d="M0,1010 Q540,975 1080,1010 L1080,1130 Q540,1160 0,1130 Z" fill="url(#lk{seed})" opacity=".9"/>'
        g += ''.join(f'<rect x="{x}" y="{1030+j*18}" width="{l}" height="3" fill="{snow}" opacity=".25"/>' for j, (x, l) in enumerate([(300, 220), (560, 160), (380, 300), (620, 120)]))
    pts = ridge(1180, 70, seed + 9)
    g += '<path d="M0,' + f'{H} ' + ' '.join(f'L{x:.0f},{y:.0f}' for x, y in pts) + f' L1080,{H} Z" fill="{m4}"/>'
    if trees:
        random.seed(seed + 11)
        for _ in range(26):
            x = random.choice([random.uniform(-20, 330), random.uniform(750, 1100)]); y = random.uniform(1090, 1250); h = random.uniform(90, 190)
            g += f'<path d="M{x:.0f},{y-h:.0f} L{x-h*.28:.0f},{y:.0f} L{x+h*.28:.0f},{y:.0f} Z" fill="{m4}" opacity=".95"/>'
    return g + '</svg>'


SHADE = '<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,16,34,.55) 0%,rgba(6,16,34,0) 30%,rgba(6,16,34,0) 55%,rgba(6,16,34,.9) 100%)"></div>'


def view(i, kind, seed, title, text='', tag=None, last=False):
    t = f'<div style="display:inline-block;background:{Y};color:{NV};font-weight:800;font-size:30px;letter-spacing:3px;padding:8px 22px;border-radius:10px;text-transform:uppercase">{tag}</div>' if tag else ''
    return f'''<div class="s">{scene_svg(kind, seed)}{SHADE}
<div class="top" style="color:#fff"><span>@bravo.konstantin</span><span>{i} / {n} &rarr;</span></div>
<div class="txt" style="bottom:90px">{t}<h1 style="margin-top:{22 if tag else 0}px;text-shadow:0 4px 20px rgba(0,0,0,.45)">{title}</h1>{f'<div class="p" style="text-shadow:0 2px 10px rgba(0,0,0,.5)">{text}</div>' if text else ''}</div></div>'''


sl[1] = view(1, 'dawn', 3, 'Месяц в Альпах<br><span class="y" style="white-space:nowrap">за счёт Италии?</span>', 'Новость, которую пересылают все. Разбираемся, что правда', tag='Правда или нет')
sl[2] = view(2, 'day', 5, 'Что пишут в сети', '«Любой взрослый из любой страны может месяц жить в итальянских Альпах бесплатно. Взамен только тесты здоровья».')
sl[3] = view(3, 'day', 8, 'Что правда', 'Это научное исследование MAHE от Eurac Research. <span class="y">4 недели в горном приюте</span> на высоте около 2 300 м в нацпарке Стельвио. Жильё и еда бесплатно, плюс 400 €.', tag='проверили')
sl[4] = S(4, n, f'''{scene_svg('night', 4)}<div style="position:absolute;inset:0;background:rgba(6,16,34,.55)"></div>
<div class="txt" style="top:0;bottom:80px;display:flex;flex-direction:column;justify-content:center"><div class="tag">но есть нюансы</div>
<h1 style="margin-top:20px">Поехать мог не каждый</h1>
{cards_list([('👥', 'Всего 12 участников', Y), ('🎂', 'Возраст только 18–40', Y), ('🚭', 'Здоровые, без вредных привычек', Y), ('📅', 'Август–сентябрь 2026: набор уже закрыт', Y)], top=0, left=0, right=0, size=36).replace('position:absolute;top:0px;left:0px;right:0px', 'margin-top:20px')}</div>''')
sl[5] = view(5, 'gold', 6, 'И всё равно<br>хочется туда', 'Тишина, горный воздух, закат над озером. <span class="y">Четыре недели вот такого.</span>')
sl[6] = view(6, 'dawn', 12, 'А вы бы поехали?', 'Напишите в комментариях: <span class="y">«да» или «нет»</span>. И куда мечтаете поехать сами?', tag='ваш ответ')
sl[7] = view(7, 'day', 15, 'Чтобы ездить куда хочется,', 'не нужно ждать конкурс на 12 мест. <span class="y">Нужны деньги на билет.</span> И свой доход, который не зависит от чужих решений.')
sl[8] = personal2(8, 'Я начинал онлайн с нуля в 52 года', 'После переезда в Швейцарию. Без рекламы и без нового диплома.', n=n)
sl[9] = S(9, n, f'''{scene_svg('gold', 21)}<div style="position:absolute;inset:0;background:rgba(6,16,34,.6)"></div>
<div class="txt" style="top:0;bottom:70px;display:flex;flex-direction:column;justify-content:center;text-align:center">
<h1 style="font-size:64px;text-transform:none;line-height:1.15">Хотите свой доход, чтобы ездить <span class="it" style="font-size:78px">куда хочется?</span></h1>
<div style="margin-top:56px;background:{Y};color:{NV};padding:36px 20px;border-radius:18px;box-shadow:0 0 60px rgba(245,197,66,.35)"><div style="font-weight:800;font-size:84px;line-height:1;white-space:nowrap">Пишите «ДОХОД» &darr;</div><div style="font-weight:600;font-size:36px;margin-top:12px">и смотрите личное сообщение от меня</div></div></div>''', last=True)

render(sl, os.path.abspath('/home/claude/chernoviki-karuseli/out_alpy')); print('ok')
