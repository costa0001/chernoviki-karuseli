import sys
sys.path.insert(0,'/home/claude/chernoviki-karuseli/tools')
from gendesign import render
B='/home/claude/work/potok2/bg/'
DARK="color:#3a2310;text-shadow:0 2px 0 rgba(255,252,240,.95),0 6px 16px rgba(255,246,220,.9)"
GOLD="color:#a66a0c;text-shadow:0 2px 0 rgba(255,250,232,.95),0 3px 0 #6b4208,0 10px 18px rgba(130,80,10,.35)"
def BG(img,op):
    op2=round(op-0.1,2)
    return f'''<div style="position:absolute;inset:0;background:url(file://{B}{img}.jpg) center/cover"></div>


<div style="position:absolute;top:58px;left:0;right:0;text-align:center;font:600 26px Montserrat;letter-spacing:4px;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.6)">@BRAVO.KONSTANTIN</div>'''
DIV='<div style="display:flex;align-items:center;justify-content:center;gap:16px;margin:30px 0"><div style="width:220px;height:2px;background:linear-gradient(90deg,transparent,#b8862e)"></div><div style="font-size:36px;color:#c8962f;text-shadow:0 0 14px #ffd56b">✦</div><div style="width:220px;height:2px;background:linear-gradient(90deg,#b8862e,transparent)"></div></div>'
def W(img,inner,op=.93,up=False):
    bot,top,al=(('auto','130px','flex-start') if up else ('80px','auto','flex-end'))
    return f'<div class="s">{BG(img,op)}<div style="position:absolute;left:60px;right:60px;bottom:{bot};top:{top};display:flex;align-items:{al};justify-content:center"><div style="width:100%;padding:46px 30px;border-radius:34px;background:radial-gradient(ellipse at 50% 50%,rgba(255,253,246,{op}) 0%,rgba(254,248,234,{op}) 60%,rgba(250,238,210,{op-.05}) 100%);backdrop-filter:blur(6px);box-shadow:0 24px 60px rgba(0,0,0,.35);border:2px solid rgba(200,150,50,.7);text-align:center"><div style="zoom:.88">{inner}</div></div></div></div>'
M=lambda t,fs=58,w=700:f'<div style="font:{w} {fs}px Montserrat;line-height:1.2;letter-spacing:1px;text-transform:uppercase;{DARK}">{t}</div>'
G=lambda t:f'<span style="{GOLD}">{t}</span>'
TAG=lambda t:f'<div style="display:inline-block;padding:12px 34px;border-radius:40px;background:linear-gradient(180deg,#fff1c2,#e9bb55);border:2px solid #a8711c;font:800 30px Montserrat;letter-spacing:4px;color:#3a2310;margin-bottom:40px;box-shadow:0 8px 20px rgba(120,75,10,.3)">{t}</div>'
BTN=lambda t:f'<div style="margin-top:44px;padding:34px 50px;border-radius:34px;background:linear-gradient(180deg,#fff1c2 0%,#eec45f 30%,#c48a25 70%,#e9bb55 100%);box-shadow:0 18px 40px rgba(120,75,10,.45),inset 0 3px 0 rgba(255,255,255,.8),inset 0 -6px 12px rgba(110,65,5,.45);border:2px solid #a8711c"><div style="font:600 44px Montserrat;color:#3a2310;text-transform:uppercase;line-height:1.25">{t}</div></div>'
s={}
s[1]=f'''<div class="s"><div style="position:absolute;inset:0;background:url(file://{B}burj.jpg) center 30%/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(255,244,214,0) 0%,rgba(255,244,214,0) 30%,rgba(252,243,222,.88) 50%,rgba(250,238,208,.97) 62%,#f3dfb2 100%)"></div>
<div style="position:absolute;top:58px;left:0;right:0;text-align:center;font:600 26px Montserrat;letter-spacing:4px;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.6)">@BRAVO.KONSTANTIN</div>
<div style="position:absolute;left:0;right:0;bottom:110px;text-align:center;padding:0 60px">
<div style="font:700 118px Lora;line-height:1.02;{DARK}">КЛИЕНТЫ<br>ИДУТ К ТЕБЕ</div>
<div style="font:700 150px Lora;line-height:1.08;margin-top:4px;{GOLD}">ПОТОКОМ.</div>{DIV}
{M("3 шага каждый день.<br>Сохрани и перечитывай.",46,600)}</div></div>'''
s[2]=W('burj2',M("Большинство ждёт,<br>что клиенты придут сами.",60)+DIV+M(f"Они приходят к тем,<br>кто {G('разрешил себе')}<br>{G('и действует')}<br>каждый день.",60))
s[3]=W('villa',TAG('ШАГ 1 · МЫШЛЕНИЕ')+f'<div style="font:800 86px Montserrat;line-height:1.15;text-transform:uppercase;{GOLD}">Разреши себе<br>поток клиентов.</div>'+DIV+M("Пока внутри «нельзя»,<br>снаружи ничего<br>не изменится.",52,600))
s[4]=W('rolls',M(f'Я разрешаю себе<br>{G("много клиентов.")}',62)+DIV+M(f'Я разрешаю себе<br>{G("высокий доход.")}',62)+DIV+M(f'Я разрешаю себе<br>{G("лёгкие деньги.")}',62),up=True)
s[5]=W('jet',M(f'Моя работа<br>{G("стоит дорого.")}',62)+DIV+M(f'Я называю цену<br>{G("спокойно и уверенно.")}',58)+DIV+M(f'Клиенты рады<br>{G("платить мне.")}',62))
s[6]=W('salon',M(f'Я достоин<br>{G("большего.")}',66)+DIV+M(f'Мне хватит сил<br>{G("на много клиентов.")}',58)+DIV+M(f'Я принимаю<br>{G("это сейчас.")}',66))
s[7]=W('heli',TAG('ШАГ 2 · ВНИМАНИЕ')+f'<div style="font:800 78px Montserrat;line-height:1.15;text-transform:uppercase;{GOLD}">О тебе должны<br>узнавать<br>каждый день.</div>'+DIV+M("Нет внимания —<br>нет клиентов.<br>Всё просто.",52,600))
s[8]=W('yacht',M(f"Выбери<br>{G('одно действие')}<br>для трафика:",64)+DIV+M("Рилс. Сторис. Эфир.<br>Пост. Статья.<br>Новое знакомство.",50,600))
s[9]=W('dubai',M(f"Делай его<br>{G('каждый день.')}",72)+DIV+M("Не идеально.<br>Не когда вдохновит.<br>Каждый день.",54,600))
s[10]=W('lobby',M(f"{G('Одно действие')}<br>каждый день",66)+DIV+M(f"сильнее десяти<br>раз в месяц.",60)+DIV+M("Поток любит<br>регулярность.",52,600))
s[11]=W('lambo',TAG('ШАГ 3 · ПРОДАЖИ')+f'<div style="font:800 64px Montserrat;line-height:1.15;text-transform:uppercase;{GOLD}">Внимание<br>должно<br>превращаться<br>в деньги.</div>',up=True)
s[12]=W('maldives',M(f"Выбери<br>{G('одно действие')}<br>в продажах:",64)+DIV+M("Написать тем,<br>кто проявил интерес.<br>Позвонить.<br>Сделать предложение.<br>Напомнить о себе.",46,600),up=True)
s[13]=W('bentley',M(f"Каждый день<br>{G('предлагай.')}",72)+DIV+M("Люди не покупают то,<br>что им не предложили.",54,600),up=True)
s[14]=W('porsche',M("Мышление<br>+ внимание<br>+ продажи",64)+DIV+f'<div style="font:800 80px Montserrat;line-height:1.1;text-transform:uppercase;{GOLD}">= поток<br>клиентов</div>',up=True)
s[15]=W('ferrari',M(f"И это нужно делать<br>{G('каждый день.')}",64)+DIV+M("Не в понедельник.<br>Не с Нового года.<br>Сегодня.",54,600),up=True)
s[16]=W('jetint',M("Не хватает<br>дисциплины?",60)+M("Навыков?<br>Знаний?",60)+DIV+M(f"Это нормально.<br>{G('Это решается.')}",60),up=True)
s[17]=W('gold',M(f'Напиши<br><span style="font-size:96px;{GOLD}">«КЛИЕНТЫ»</span><br>в комментариях',64)+BTN('Найди в сообщениях<br>моё письмо<br>со ссылкой<br>на инструкцию'))
s[18]=W('monaco',M(f"Как вырасти<br>в {G('2027 году')}",68)+DIV+M(f"в профессии<br>и {G('в доходе')}<br>до желаемых<br>результатов.",58)+DIV+M('Пиши «КЛИЕНТЫ» ↓',48,800))
render(s,'/home/claude/work/potok2/out')
