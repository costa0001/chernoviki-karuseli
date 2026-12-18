import sys
sys.path.insert(0,'/home/claude/chernoviki-karuseli/tools'); sys.path.insert(0,'/home/claude/work')
from phlib import photo, cta_dohod, Y, NV, NOWRAP
from gendesign import render
N=20
GR='<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,23,48,.35) 0%,rgba(10,23,48,0) 12%,rgba(10,23,48,0) 30%,rgba(10,23,48,.85) 52%,#0A1730 66%,#0A1730 100%)"></div>'

def top(i):
    return NOWRAP+f'''<div class="top" style="color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.7);align-items:center;font-size:30px"><span>@bravo.konstantin</span>
<span style="background:{Y};color:{NV};border-radius:18px;padding:6px 20px;font-weight:800;font-size:34px;text-shadow:none">{i}/{N}</span></div>'''

def S(i,img,title,body,h1=88,pos='center',bs=44):
    b=f'<div class="p" style="font-size:{bs}px;line-height:1.28;margin-top:26px;color:#fff">{body}</div>' if body else ''
    return f'''<div class="s">{photo(img,pos)}{GR}{top(i)}
<div class="txt" style="bottom:70px"><h1 style="font-size:{h1}px;line-height:1.08;text-shadow:0 4px 20px rgba(0,0,0,.5)">{title}</h1>{b}</div></div>'''

def L(items,fs=40):
    return ''.join(f'<div style="display:flex;gap:18px;margin-top:16px;align-items:flex-start"><div style="flex:0 0 auto;min-width:46px;padding:0 8px;box-sizing:border-box;height:46px;border-radius:10px;background:{Y};color:{NV};font-weight:800;font-size:32px;display:flex;align-items:center;justify-content:center">{k}</div><div style="font-size:{fs}px;line-height:1.22;font-weight:600"><b style="font-weight:800;color:{Y}">{a}</b> {t}</div></div>' for k,a,t in items)

y=lambda t:f'<span class="y">{t}</span>'
s={}
s[6]=S(6,'b06',f'Не только деньги<br>{y("дом и земля")}',
 'Жене Астрид — дом в Омахе, который Баффет купил в 1958 году. Детям на троих — 4,5 гектара земли в Западной Омахе.')
s[7]=S(7,'b08',f'Актив, который<br>{y("платит всю жизнь")}',
 'Детям — доля в Uniway Partners: магазины в Гринвич-Виллидж, Нью-Йорк. Куплено в 1993 году. В 2013-м приносило в год больше 35% от вложенного. Совет отца: держать до конца жизни.',h1=80,bs=42)
s[8]=S(8,'b09',f'Сколько приносят<br>{y("100 млн $ жены")}',
 '90% — в индексный фонд S&amp;P 500, 10% — в гособлигации США. Даже при 4% годовых это <b style="color:#F5C542">4 млн $ в год</b>, около <b style="color:#F5C542">333 000 $ в месяц</b>. Капитал работает, а не проедается.',h1=80,bs=42)
s[9]=S(9,'b10',f'Фонд на<br>{y("чёрный день")}<br>20 млн $',
 'Для 28 человек, в основном родных. На случай тяжёлой болезни, аварии, мошенничества, неудачных инвестиций или проигранного суда. Деньги получает тот, с кем случилась беда.',bs=42)
s[10]=S(10,'b07',f'В этом списке<br>{y("не только семья")}',
 'Журналистка CNBC Бекки Квик, редактор его писем Кэрол Лумис, партнёр по бриджу Шэрон Осберг и два помощника. Бекки Квик уже сказала: брать из фонда не будет.',h1=82,bs=42)
s[11]=S(11,'b13',f'Каждому в офисе<br>{y("100 000 $")}',h1=74,body=
 'Около двух десятков сотрудников штаб-квартиры, если проработали от 6 месяцев. Помощнице Дебби Босанек — <b style="color:#F5C542">3 млн $</b>. Финдиректору Марку Гамбургу — <b style="color:#F5C542">2 млн $</b>.',bs=42)
s[12]=S(12,'b12',f'25 млн $<br>{y("на науку")}',
 'Фонду Аджита Джайна, вице-председателя Berkshire. Фонд ищет лекарство от мышечной дистрофии. А преемник Грег Абель, глава Berkshire с января, лично не получил ничего.',bs=42)
s[13]=S(13,'b11',f'Главные<br>{y("153,4 млрд $")}<br>— в новый фонд',
 'Все акции Berkshire плюс 10 млн $ уходят в Buffett Family Foundation. Дети не владеют этими деньгами. Они только решают, кому их отдать.')
s[14]=S(14,'b14',f'Четыре фонда<br>{y("семьи Баффета")}',
 L([('1','Susan Thompson Buffett —','здоровье и стипендии'),('2','Sherwood (дочь Сьюзан) —','дети и образование'),('3','Howard G. Buffett (сын Говард) —','еда и помощь в конфликтах'),('4','NoVo (сын Питер) —','женщины и сообщества')],38),h1=82)
s[15]=S(15,'b15',f'Как он поделил<br>{y("последний подарок")}',
 f'16 ноября, за 15 дней до ухода — <b style="color:{Y};white-space:nowrap">5,5 млрд $</b> в акциях:'+L([('40%','','фонду имени первой жены'),('20%','','каждому из фондов троих детей')],40),h1=80,bs=42)
s[16]=S(16,'b16',f'Каждый доллар —<br>{y("3 голоса из 3")}',
 'Сьюзан, Говард и Питер решают только единогласно. Двое не могут продавить третьего. Если кто-то не сможет, есть запасные: инвестор Тед Уэслер и Бекки Квик.',h1=76,bs=42)
s[17]=S(17,'b18',f'Срок —<br>{y("31.12.2034")}',
 'За 8 лет все акции должны уйти в фонды. Это около <b style="color:#F5C542">19 млрд $ в год</b>. Баффет хотел, чтобы деньги работали на сегодняшние нужды, а не лежали веками.')
s[18]=S(18,'b19',f'Фонду Гейтса<br>{y("больше ничего")}',
 'С 2006 года Баффет отдал ему почти 50 млрд $. В 2024-м сказал прямо: после него фонд Гейтса денег не получит. Ещё больше 29 млрд $ уже ушли четырём семейным фондам.',bs=42)
s[19]=S(19,'b20',f'5 уроков<br>{y("для вашей семьи")}',
 L([('1','Детям —','чтобы могли делать что угодно, но не ничего'),('2','Капитал —','в индекс, а не в одну компанию'),('3','Актив,','который платит каждый год'),('4','Резерв','на чёрный день'),('5','Правила','заранее, а не в споре')],38),h1=82)
s[20]=cta_dohod(20,N,'b17','Хотите увеличивать доход,<br>пока создаёте<br><span class="y">семейный капитал?</span>')
s[20]=s[20].replace('<span></span>',f'<span style="background:{Y};color:{NV};border-radius:18px;padding:6px 20px;font-weight:800;font-size:34px;text-shadow:none">20/{N}</span>')
render(s,'/home/claude/work/out_baffet')
