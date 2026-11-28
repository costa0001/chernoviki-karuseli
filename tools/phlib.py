import sys
sys.path.insert(0, '/home/claude/work'); sys.path.insert(0, '/home/claude/chernoviki-karuseli/tools')
from szlib import *
P = '/home/claude/work/ph2/'

def chipY(t):
    return f'<div style="display:inline-block;background:{Y};color:{NV};font-weight:800;font-size:30px;letter-spacing:3px;padding:8px 22px;border-radius:10px;text-transform:uppercase">{t}</div>'

def photo(img, pos='center', dark=.0):
    return (f'<img src="file://{P}{img}.jpg" style="position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover;object-position:{pos};filter:saturate(1.45) contrast(1.1) brightness(1.12)">'
            f'<div style="position:absolute;inset:0;background:rgba(6,14,30,{dark*0.72:.2f})"></div>')

GRAD = '<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,14,30,.45) 0%,rgba(6,14,30,0) 14%,rgba(6,14,30,0) 50%,rgba(6,14,30,.78) 74%,rgba(6,14,30,.93) 100%)"></div>'

NOWRAP = '<style>.y,.mk{white-space:nowrap}</style>'

def top(i, n, last=False):
    # счётчик слайдов не рисуем: Instagram показывает свой «1/11» в том же углу
    return NOWRAP + '<div class="top" style="color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.7)"><span>@bravo.konstantin</span><span></span></div>'

def ph(i, n, img, title, text='', tag=None, pos='center', h1=72, extra=''):
    t = chipY(tag) if tag else ''
    body = f'<div class="p" style="text-shadow:0 2px 10px rgba(0,0,0,.6)">{text}</div>' if text else ''
    return f'''<div class="s">{photo(img, pos)}{GRAD}{top(i, n)}
<div class="txt" style="bottom:90px">{t}<h1 style="font-size:{h1}px;margin-top:{22 if tag else 0}px;text-shadow:0 4px 20px rgba(0,0,0,.5)">{title}</h1>{body}{extra}</div></div>'''

def phc(i, n, img, inner, pos='center', dark=.62, last=False):
    """фото + сильное затемнение, контент по центру"""
    return f'''<div class="s">{photo(img, pos, dark)}{top(i, n, last)}
<div class="txt" style="top:0;bottom:80px;display:flex;flex-direction:column;justify-content:center">{inner}</div></div>'''

def cta_dohod(i, n, img, title_html, pos='center'):
    return phc(i, n, img, f'''<div style="text-align:center"><h1 style="font-size:64px;text-transform:none;line-height:1.15">{title_html}</h1>
<div style="margin-top:56px;background:{Y};color:{NV};padding:36px 20px;border-radius:18px;box-shadow:0 0 60px rgba(245,197,66,.35)"><div style="font-weight:800;font-size:84px;line-height:1;white-space:nowrap">Пишите «ДОХОД» &darr;</div><div style="font-weight:600;font-size:36px;margin-top:12px">и смотрите личное сообщение от меня</div></div></div>''', pos, .6, last=True)

def me_block(i, n, img, title, text, pos='center'):
    return phc(i, n, img, f'''<div class="tag">моя история</div><h1 style="font-size:68px;margin-top:20px">{title}</h1>
<div class="p" style="font-size:42px">{text}</div>
<div style="margin-top:46px;border-radius:30px;background:rgba(10,23,48,.75);border:3px solid {Y};padding:30px 40px">
<div style="font-weight:800;font-size:110px;line-height:1;color:{Y}">300 000+</div>
<div style="font-weight:600;font-size:40px;line-height:1.3;margin-top:14px;color:#E6ECF5">подписчиков за год <b style="font-weight:800;color:#fff">без рекламы и коллабораций</b></div></div>''', pos, .6)

def cardsL(items, size=38):
    return ''.join(f'<div style="display:flex;align-items:center;gap:22px;border-radius:20px;background:rgba(10,23,48,.72);border:2px solid {Y};padding:20px 28px;margin-top:16px"><div style="font-size:44px">{e}</div><div style="font-weight:800;font-size:{size}px">{t}</div></div>' for e, t in items)
