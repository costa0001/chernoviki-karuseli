import sys
sys.path.insert(0,'/home/claude/chernoviki-karuseli/tools'); sys.path.insert(0,'/home/claude/work')
from phlib import photo, Y, NV, NOWRAP
from gendesign import render
N=12
GR='<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,23,48,.35) 0%,rgba(10,23,48,0) 12%,rgba(10,23,48,0) 38%,rgba(10,23,48,.85) 58%,#0A1730 70%,#0A1730 100%)"></div>'
def top(i):
    return NOWRAP+f'''<div class="top" style="color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.7);align-items:center;font-size:30px"><span>@bravo.konstantin</span>
<span style="background:{Y};color:{NV};border-radius:18px;padding:6px 20px;font-weight:800;font-size:34px;text-shadow:none">{i}/{N}</span></div>'''
def S(i,img,tag,title,body,h1=84,pos='center top',bs=42):
    return f'''<div class="s">{photo(img,pos)}{GR}{top(i)}
<div class="txt" style="bottom:70px"><div style="display:inline-block;background:{Y};color:{NV};font-weight:800;font-size:30px;letter-spacing:3px;padding:8px 22px;border-radius:10px;text-transform:uppercase">{tag}</div>
<h1 style="font-size:{h1}px;line-height:1.08;margin-top:22px;text-shadow:0 4px 20px rgba(0,0,0,.5)">{title}</h1>
<div class="p" style="font-size:{bs}px;line-height:1.28;margin-top:24px;color:#fff">{body}</div></div></div>'''
y=lambda t:f'<span class="y">{t}</span>'
s={}
s[1]=f'''<div class="s">{photo('me','center 20%')}<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,23,48,.4) 0%,rgba(10,23,48,0) 15%,rgba(10,23,48,0) 40%,rgba(10,23,48,.9) 62%,#0A1730 80%)"></div>{top(1)}
<div class="txt" style="bottom:80px"><div style="display:inline-block;background:{Y};color:{NV};font-weight:800;font-size:32px;letter-spacing:3px;padding:8px 22px;border-radius:10px">ИТОГИ 2026</div>
<h1 style="font-size:92px;line-height:1.05;margin-top:24px">10 событий,<br>которые {y("изменили мир")}</h1>
<div class="p" style="font-size:44px;margin-top:26px;color:#fff">Последнее касается <b style="color:{Y}">вашего дохода</b> в 2027 году</div></div></div>'''
s[2]=S(2,'e_gta','игры',f'GTA 6 заработала<br>{y("3,8 млрд $")} за день','Больше, чем «Мстители: Финал» собрали в кино за всё время. Игру ждали 13 лет.')
s[3]=S(3,'e_spain','футбол',f'Испания —<br>{y("чемпион мира")}','1:0 в финале против Аргентины и Месси. Победный гол на 106-й минуте.')
s[4]=S(4,'e_musk','деньги',f'Илон Маск —<br>{y("первый триллионер")}','Состояние превысило 1 трлн $ после выхода SpaceX на биржу в июне.',h1=80)
s[5]=S(5,'e_ant','искусственный интеллект',f'{y("81,3 млрд $")}<br>крупнейшее IPO в истории','Anthropic, создатель ИИ Claude, вышла на биржу. Компанию оценили примерно в 1,5 трлн $.',h1=80)
s[6]=S(6,'b16','сделка года',f'Paramount купила<br>Warner Bros за {y("110 млрд $")}','HBO Max, CNN, DC и «Гарри Поттер» теперь в одной компании — Skydance.',h1=78)
s[7]=S(7,'e_swift','свадьба года',f'Тейлор Свифт<br>и Трэвис Келси {y("поженились")}','Церемония прошла 3 июля в Madison Square Garden, Нью-Йорк.',h1=78)
s[8]=S(8,'e_bond','кино',f'Роберт Паттинсон —<br>{y("новый Джеймс Бонд")}','Первый новый 007 за 20 лет. Снимать будет Дени Вильнёв.',h1=76)
s[9]=S(9,'e_gold','инвестиции',f'Золото впервые<br>{y("дороже 5 000 $")}','Рекорд 26 января. За год цена унции выросла почти вдвое.')
s[10]=S(10,'e_lebron','спорт',f'Леброн в 41 год<br>{y("сменил команду")}','Подписал контракт с «Филадельфией» ради пятого чемпионства.')
s[11]=S(11,'e_buff','наследство',f'Баффет оставил<br>{y("157 млрд $")} обществу','Детям — по 20 млн $. Всё остальное раздадут через семейный фонд до 2034 года.',h1=80)
s[12]=f'''<div class="s">{photo('e_earth','center top',.55)}{top(12)}
<div class="txt" style="top:0;bottom:80px;display:flex;flex-direction:column;justify-content:center;text-align:center">
<h1 style="font-size:70px;line-height:1.12;text-transform:none">2027 откроет<br>{y("новые возможности")}<br>для роста дохода</h1>
<div class="p" style="font-size:40px;margin-top:26px;color:#fff">Важно понять, какие именно — для вас</div>
<div style="margin-top:44px;background:{Y};color:{NV};padding:34px 20px;border-radius:18px;box-shadow:0 0 60px rgba(245,197,66,.35)"><div style="font-weight:800;font-size:76px;line-height:1;white-space:nowrap">Пишите «КЛИЕНТЫ» &darr;</div><div style="font-weight:600;font-size:36px;margin-top:14px">и записывайтесь на бесплатную диагностику</div></div></div></div>'''
render(s,'/home/claude/work/out_itogi')
