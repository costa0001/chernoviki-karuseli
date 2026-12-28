import sys
sys.path.insert(0,'/home/claude/chernoviki-karuseli/tools')
from gendesign import render
NV='#0A1730';Y='#F5C542';W='#FFFFFF';CR='#F4EBDD'
TH=[(NV,Y),(Y,NV),(NV,W),(CR,NV),('#13254A',Y),(Y,NV)]
SL=[
('b','ПОЗОРЬСЯ.<br>ВСЕМ<br>НЕКОГДА'),
('s','Неудобно будет, если на старости лет выяснится, что тебе всё это было можно'),
('b','КТО<br>НЕ РИСКУЕТ,<br>ТОТ<br>СОВЕТУЕТ'),
('s','Да делай ты. У нас тут никто особо не понимает, что делает'),
('b','ОГЛЯНУЛСЯ.<br>ОДОБРЕНИЯ НЕТ.<br>ПОШЁЛ'),
('s','Иногда единственное, что нужно проработать, — это привычку со всеми советоваться'),
('b','ПЛЕВАТЬ<br>НА ЧУЖОЕ<br>МНЕНИЕ<br>ОТКРЫВАЕТ<br>ВОЗМОЖНОСТИ'),
('s','Ты умеешь начинать жизнь заново после катастрофы. Почему для этого обязательно нужна катастрофа?'),
('b','РАНО<br>ИЛИ<br>ПОЗДНО.<br>ДАВАЙ<br>РАНО'),
('s','Больше всего в меня верила женщина, с которой мы один раз ехали в поезде'),
('b','НА СВОЙ<br>СТРАХ<br>И КАЙФ'),
('s','Если бы за тобой сейчас наблюдал ты маленький, ему бы вообще захотелось вырасти?'),
('b','САМОЕ<br>ДОРОГОЕ —<br>ТО, ЧТО ТЫ<br>НЕ СДЕЛАЛ'),
('s','Ты боишься потерять деньги. А теряешь их каждый год, пока не начинаешь'),
('b','«ПОТОМ» —<br>САМЫЙ<br>ДОРОГОЙ<br>ТАРИФ'),
('s','Пока ты ждёшь идеального момента, кто-то уже продаёт твою идею твоим клиентам'),
('b','ЛУЧШЕ<br>«ОЙ»,<br>ЧЕМ<br>«ЭХ»'),
('s','Через пять лет ты будешь жалеть не о провалах. А о том, что даже не попробовал'),
('b','СТЫДНО<br>НЕ ОШИБАТЬСЯ.<br>СТЫДНО<br>СТОЯТЬ'),
]
def slide(i,kind,txt,bg,fg):
    top=f''
    bot=f'<div style="position:absolute;bottom:64px;left:84px;font:700 30px \'DejaVu Sans Mono\';color:{fg};letter-spacing:0">@bravo.konstantin</div>'
    fs=132 if 'ВОЗМОЖНОСТИ' in txt else (150 if 'ОГЛЯНУЛСЯ' in txt or 'ОШИБАТЬСЯ' in txt else 164)
    if kind=='b': body=f'<div style="position:absolute;left:84px;right:60px;top:0;bottom:0;display:flex;align-items:center"><div style="font:700 {fs}px/1.12 O;text-transform:uppercase;color:{fg}">{txt}</div></div>'
    else: body=f'<div style="position:absolute;left:60px;right:60px;top:0;bottom:0;display:flex;align-items:center"><div style="font:800 64px/1.2 S;color:{fg}">{txt}</div></div>'
    return f'<style>@font-face{{font-family:O;font-weight:700;src:url(file:///home/claude/fonts/oswald-cyrillic-700-normal.woff2)}}@font-face{{font-family:O;font-weight:700;src:url(file:///home/claude/fonts/oswald-latin-700-normal.woff2);unicode-range:U+0000-00FF}}</style><div class="s" style="background:{bg}">{top}{body}{bot}</div>'
s={}
for i,(k,t) in enumerate(SL,1):
    bg,fg=TH[(i-1)%len(TH)]; s[i]=slide(i,k,t,bg,fg)
s[20]=f'''<style>@font-face{{font-family:O;font-weight:700;src:url(file:///home/claude/fonts/oswald-cyrillic-700-normal.woff2)}}@font-face{{font-family:O;font-weight:700;src:url(file:///home/claude/fonts/oswald-latin-700-normal.woff2);unicode-range:U+0000-00FF}}</style><div class="s" style="background:{Y}">
<div style="position:absolute;left:84px;right:60px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center">
<div style="font:700 124px/1.1 O;color:{NV}">ХВАТИТ<br>СОВЕТОВАТЬСЯ.</div>
<div style="margin-top:40px;background:{NV};color:{Y};font:700 108px/1 O;padding:28px 36px;border-radius:18px;display:inline-block;align-self:flex-start">ПИШИ «СТАРТ»</div>
<div style="margin-top:30px;font:800 48px/1.25 S;color:{NV}">и начнём,<br>чтобы снова не откладывать</div></div>
<div style="position:absolute;bottom:64px;left:84px;font:700 30px 'DejaVu Sans Mono';color:{NV};letter-spacing:0">@bravo.konstantin</div></div>'''
render(s,'/home/claude/work/upush/out')
