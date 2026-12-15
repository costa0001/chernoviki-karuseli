import sys
sys.path.insert(0,'/home/claude/chernoviki-karuseli/tools'); sys.path.insert(0,'/home/claude/work')
from phlib import ph, Y, NV
from phlib import NOWRAP
def S(i,N,inner,last=False): return f'<div class="s"><div class="bg"></div><div class="grid"></div>'+NOWRAP+'<div class="top"><span>@bravo.konstantin</span><span></span></div>'+inner+'</div>'
from gendesign import render
N=15
def note(t): return f'<div style="margin-top:34px;border-left:8px solid {Y};background:rgba(255,255,255,.07);border-radius:0 18px 18px 0;padding:22px 28px;font-size:34px;line-height:1.35;color:#E6ECF5">🔬 {t}</div>'
def no(i,num,title,text,why,nt=''):
    return S(i,N,f'''<div class="txt" style="top:0;bottom:70px;display:flex;flex-direction:column;justify-content:center">
<div style="display:flex;align-items:center;gap:20px"><div style="background:#E5484D;color:#fff;font-weight:800;font-size:40px;border-radius:14px;padding:6px 22px">НЕ БЕРУ</div><div style="font-weight:800;font-size:44px;color:{Y}">№{num}</div></div>
<h1 style="font-size:70px;margin-top:26px;line-height:1.08">{title}</h1>
<div class="p" style="font-size:44px;margin-top:26px;line-height:1.32">{text}</div>
<div class="p" style="font-size:42px;margin-top:22px;line-height:1.32;color:{Y};font-weight:700">{why}</div>{nt}</div>''')
def txt(i,title,body,nt='',last=False):
    return S(i,N,f'''<div class="txt" style="top:0;bottom:70px;display:flex;flex-direction:column;justify-content:center">
<h1 style="font-size:72px;line-height:1.08">{title}</h1><div class="p" style="font-size:44px;margin-top:28px;line-height:1.32">{body}</div>{nt}</div>''',last=last)
s={}
s[1]=ph(1,N,'me','Клиент заплатил мне <span class="y">15 000 €</span><br>за личную работу',
  'Но вас я могу не взять. Даже за эти деньги. Листайте, чтобы понять почему →',tag='личная работа',h1=82,pos='center 25%')
s[2]=txt(2,'Почему я <span class="y">выбираю</span> сам',
 'Личная работа это месяцы моей жизни и ваших денег. Я отвечаю за результат, поэтому беру только тех, с кем он <b>неизбежен</b>.<br><br>Читайте честно и примеряйте на себя.',
 note('Эллиот Аронсон и Джадсон Миллс (1959): люди выше ценят то, во что попасть было трудно. Строгий отбор повышает ценность работы и для самого клиента.'))
s[3]=no(3,1,'Тех, кто ещё не профессионал','Нет навыка и нет сильных результатов у своих клиентов.',
 'Я учу привлекать много клиентов и строить систему продаж. Умножить ноль невозможно. Сначала навык, потом ко мне.')
s[4]=no(4,2,'Тех, кто пишет мне полотнами из ChatGPT','Не вопрос, а длинный текст, сгенерированный за человека.',
 'Значит, он не может сформулировать свою мысль и боится говорить с клиентом напрямую. А продажи это живой разговор.')
s[5]=no(5,3,'Людей с двойными стандартами','Себе прощают то, за что осуждают других.',
 'Такой человек не видит своих ошибок. А без этого роста не будет ни в деньгах, ни в бизнесе.')
s[6]=no(6,4,'Тех, кто плохо говорит о прошлых учителях','Неблагодарность за помощь, которую уже получили.',
 'Через год так же будут говорить и обо мне. Благодарность это признак человека, который умеет брать знания.')
s[7]=no(7,5,'Тех, кто ждёт «сделайте за меня»','Думают, что бизнес за них построят другие.',
 'Я даю систему и стратегию. Шаги делаете вы. Без ваших действий результата не будет ни у одного наставника.')
s[8]=no(8,6,'Тех, кто в позиции жертвы','Виноваты рынок, алгоритмы, возраст, страна, кто угодно.',
 'Пока виноват кто-то другой, менять что-то бессмысленно. Результат начинается с фразы «это зависит от меня».')
s[9]=no(9,7,'Тех, кто покупает в остром кризисе','Развод, болезнь, аврал. Нет сил даже на один шаг в неделю.',
 'Сейчас вам нужна не стратегия, а опора. Сначала выдохните. Я буду рад поговорить, когда появятся силы.')
s[10]=txt(10,'А <span class="y">кого я беру</span>',
 '<b>Профессионала с результатами</b>, которому нужно больше клиентов и система продаж, чтобы зарабатывать больше меньшими усилиями.<br><br>Из 16 предпринимателей в личной работе <span class="y">12 получили</span> явный результат: +50 000 € прибыли, +200 000 € оборота, рост с 5 до 120 тысяч CHF в месяц.')
s[11]=txt(11,'Первая неделя <span class="y">по&nbsp;дням</span>',
 '<b>Понедельник.</b> Разбор: где вы теряете клиентов и деньги.<br><b>Среда.</b> Готова стратегия: продукт, цена, каналы.<br><b>Пятница.</b> Первые действия и первые обращения клиентов.<br><br>Вы с первого дня знаете, что делать.',
 note('Ури Гнизи, Джон Лист и Джордж Ву: неопределённость люди оценивают ниже, чем гарантированный, понятный результат.'))
s[12]=txt(12,'Сколько стоит жизнь <span class="y">без системы</span>?',
 'Посчитайте сами. Если вы упускаете хотя бы 2 клиента в месяц по 1 000 €, это <span class="y">24 000 €</span> в год.<br><br>Плюс годы, потраченные на пробы и ошибки. На этом фоне 15 000 € выглядят иначе.',
 note('Даниэль Канеман и Амос Тверски: потеря ощущается примерно вдвое сильнее, чем такой же выигрыш.'))
s[13]=txt(13,'Разберу одного из вас <span class="y">при всех</span>',
 'Напишите в комментариях свою нишу и главную сложность с клиентами.<br><br>Одну ситуацию я разберу в прямом эфире. Вы увидите, как выглядит личная работа изнутри.')
s[14]=txt(14,'Главный <span class="y">вывод</span>',
 'Я не продаю своё время. Я выбираю людей, с которыми результат становится <b>неизбежным</b>.<br><br>Узнали себя в «не беру»? Это не приговор. Это список того, что стоит изменить уже сегодня.')
s[15]=S(15,N,f'''<div class="txt" style="top:0;bottom:70px;display:flex;flex-direction:column;justify-content:center;text-align:center">
<h1 style="font-size:70px;text-transform:none;line-height:1.12">Узнали себя в <span class="y">«беру»</span>?</h1>
<div class="p" style="font-size:44px;margin-top:28px">Напишите мне в личные сообщения слово</div>
<div style="margin-top:36px;background:{Y};color:{NV};padding:36px 20px;border-radius:18px;box-shadow:0 0 60px rgba(245,197,66,.35)"><div style="font-weight:800;font-size:96px;line-height:1">«ЛИЧНО»</div><div style="font-weight:600;font-size:38px;margin-top:12px">отвечу сам и расскажу, подходит ли вам личная работа</div></div>
<div class="p" style="font-size:38px;margin-top:34px">Сохраните карусель, чтобы вернуться к списку</div></div>''',last=True)
render(s,'/home/claude/work/out_otbor')
