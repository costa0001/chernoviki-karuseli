import sys
sys.path.insert(0,'/home/claude/chernoviki-karuseli/tools'); sys.path.insert(0,'/home/claude/work')
from gendesign import render
BG='''<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 42%,#fffdf6 0%,#fbf0d9 38%,#f1dcae 70%,#e3c182 100%)"></div>
<svg width="1080" height="1350" style="position:absolute;inset:0" viewBox="0 0 1080 1350"><defs>
<linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#fff6d0" stop-opacity="0"/><stop offset=".5" stop-color="#e2ac3f"/><stop offset="1" stop-color="#fff6d0" stop-opacity="0"/></linearGradient>
<filter id="b"><feGaussianBlur stdDeviation="6"/></filter><radialGradient id="sp"><stop offset="0" stop-color="#fff"/><stop offset=".3" stop-color="#ffe7a3"/><stop offset="1" stop-color="#ffe7a3" stop-opacity="0"/></radialGradient></defs>
<g fill="none" stroke="url(#g)">
<path d="M-60 260 C 200 40, 520 20, 1140 160" stroke-width="10" filter="url(#b)" opacity=".7"/><path d="M-60 260 C 200 40, 520 20, 1140 160" stroke-width="2.5"/>
<path d="M-80 1180 C 260 1380, 700 1300, 1160 1020" stroke-width="12" filter="url(#b)" opacity=".7"/><path d="M-80 1180 C 260 1380, 700 1300, 1160 1020" stroke-width="3"/>
<path d="M-40 1290 C 380 1180, 760 1240, 1140 1120" stroke-width="1.6" opacity=".8"/>
<path d="M980 -40 C 1160 300, 1120 700, 1000 1400" stroke-width="2" opacity=".6"/>
<path d="M90 -40 C -60 400, -20 900, 120 1400" stroke-width="2" opacity=".5"/></g>
<circle cx="980" cy="150" r="70" fill="url(#sp)"/><circle cx="110" cy="1210" r="60" fill="url(#sp)"/><circle cx="1010" cy="1060" r="45" fill="url(#sp)"/><circle cx="70" cy="300" r="35" fill="url(#sp)"/></svg>
<div style="position:absolute;inset:34px;border:2px solid rgba(184,134,46,.55);border-radius:28px;box-shadow:inset 0 0 0 8px rgba(255,248,226,.5),inset 0 0 0 10px rgba(184,134,46,.25)"></div>
<div style="position:absolute;top:58px;left:0;right:0;text-align:center;font:600 26px Montserrat;letter-spacing:4px;color:#9a6b22">@BRAVO.KONSTANTIN</div>'''
GOLD="color:#a66a0c;text-shadow:0 2px 0 rgba(255,250,232,.95),0 3px 0 #6b4208,0 10px 18px rgba(130,80,10,.35)"
DARK="color:#3a2310;text-shadow:0 2px 0 rgba(255,255,255,.8),0 6px 14px rgba(90,55,15,.18)"
DIV='<div style="display:flex;align-items:center;justify-content:center;gap:16px;margin:34px 0"><div style="width:230px;height:2px;background:linear-gradient(90deg,transparent,#b8862e)"></div><div style="font-size:38px;color:#c8962f;text-shadow:0 0 14px #ffd56b">✦</div><div style="width:230px;height:2px;background:linear-gradient(90deg,#b8862e,transparent)"></div></div>'
def W(inner): return f'<div class="s">{BG}<div style="position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:0 90px">{inner}</div></div>'
M=lambda t,fs=56,w=700:f'<div style="font:{w} {fs}px Montserrat;line-height:1.18;letter-spacing:1px;text-transform:uppercase;{DARK}">{t}</div>'
G=lambda t:f'<span style="{GOLD}">{t}</span>'
s={}
s[1]=W(f'''<div style="font:700 128px Lora;line-height:1.02;{DARK}">КЛИЕНТЫ<br>ИДУТ К ТЕБЕ</div>
<div style="font:700 150px Lora;line-height:1.1;margin-top:6px;{GOLD}">ПОТОКОМ.</div>{DIV}
{M("Прочти один раз.<br>Работает сразу.",52,600)}''')
s[2]=W(M(f'Я притягиваю<br>щедрых и благодарных<br>{G("клиентов.")}',50)+DIV+M(f'Мои услуги востребованы,<br>а {G("доход растёт.")}',50)+DIV+M(f'Деньги приходят ко мне<br>{G("легко и щедро.")}',50)+DIV+M(f'Я создаю ценность<br>и получаю достойное<br>{G("вознаграждение.")}',50))
s[3]=W(M('Мой бизнес процветает.<br>Мой поток клиентов<br>постоянно растёт.',52)+DIV+f'<div style="font:800 84px Montserrat;white-space:nowrap;line-height:1.15;text-transform:uppercase;{GOLD}">Я принимаю это.</div>'+
f'''<div style="margin-top:56px;padding:34px 54px;border-radius:34px;background:linear-gradient(180deg,#fff1c2 0%,#eec45f 30%,#c48a25 70%,#e9bb55 100%);box-shadow:0 18px 40px rgba(120,75,10,.45),inset 0 3px 0 rgba(255,255,255,.8),inset 0 -6px 12px rgba(110,65,5,.45);border:2px solid #a8711c">
<div style="font:600 44px Montserrat;color:#3a2310;text-transform:uppercase;line-height:1.25">Напиши <b style="font-weight:800;font-size:56px;color:#2b1806">«КЛИЕНТЫ»</b><br>и свою сферу деятельности<br>в комментариях,<br>чтобы закрепить результат</div></div>
<div style="margin-top:44px">{M("Перешли эту карусель тому,<br>кому желаешь потока клиентов,<br>процветания и роста дохода.",32,600)}</div>''')
render(s,'/home/claude/work/klienty/out')
