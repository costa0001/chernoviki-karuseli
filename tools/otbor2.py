import sys
sys.path.insert(0,'/home/claude/chernoviki-karuseli/tools'); sys.path.insert(0,'/home/claude/work')
from phlib import ph, Y, NV, NOWRAP
from gendesign import render
N=16
RED='#E5484D'
def S(i,N,inner,last=False): return '<div class="s"><div class="bg"></div><div class="grid"></div>'+NOWRAP+'<div class="top"><span>@bravo.konstantin</span><span></span></div>'+inner+'</div>'
def box(inner,center=False): return f'<div class="txt" style="top:0;bottom:70px;display:flex;flex-direction:column;justify-content:center{";text-align:center" if center else ""}">{inner}</div>'
def no(i,num,title,text,why):
    return S(i,N,box(f'''<div style="display:flex;align-items:center;gap:20px"><div style="background:{RED};color:#fff;font-weight:800;font-size:42px;border-radius:14px;padding:6px 24px">НЕ БЕРУ</div><div style="font-weight:800;font-size:46px;color:{Y}">№{num}</div></div>
<h1 style="font-size:74px;margin-top:28px;line-height:1.08">{title}</h1>
<div class="p" style="font-size:46px;margin-top:28px;line-height:1.32">{text}</div>
<div class="p" style="font-size:46px;margin-top:26px;line-height:1.32;color:{Y};font-weight:700">{why}</div>'''))
def txt(i,title,body,last=False):
    return S(i,N,box(f'<h1 style="font-size:76px;line-height:1.08">{title}</h1><div class="p" style="font-size:46px;margin-top:30px;line-height:1.34">{body}</div>'),last=last)
s={}
s[1]=ph(1,N,'me','Мне заплатили <span class="y">15 000 €</span>. А вам я могу отказать',
  'В этом месяце беру в личную работу только 2 человек. Проверьте, пройдёте ли вы отбор →',tag='личная работа',h1=86,pos='center 25%')
s[2]=txt(2,'Почему я <span class="y">выбираю</span> сам',
 'Личная работа это мои месяцы жизни и ваши деньги. Я отвечаю за результат, поэтому беру только тех, с кем он <b>неизбежен</b>.<br><br>Так работают лучшие наставники мира. Маршалл Голдсмит, коуч топ-менеджеров, берёт только тех, кто <b>искренне готов меняться</b>.<br><br><span style="color:'+Y+';font-weight:700">Если хотя бы один пункт дальше про вас, не пишите мне.</span>')
s[3]=no(3,1,'Тех, кто ещё не профессионал','Нет навыка и нет сильных результатов у своих клиентов.',
 'Я учу привлекать много клиентов и строить систему продаж. Ноль не умножить. Сначала освойте навык.')
s[4]=no(4,2,'Тех, кто пишет мне полотнами из ChatGPT','Не вопрос, а длинный текст, сгенерированный за человека.',
 'Значит, человек не может сформулировать мысль и боится говорить с клиентом напрямую.')
s[5]=no(5,3,'Людей с двойными стандартами','Себе прощают то, за что осуждают других.',
 'Кто не видит своих ошибок, тот не растёт. Ни в деньгах, ни в бизнесе.')
s[6]=no(6,4,'Тех, кто плохо говорит о прошлых учителях','Неблагодарность за помощь, которую уже получили.',
 'Через год так же будут говорить и обо мне. Благодарный человек умеет брать знания.')
s[7]=no(7,5,'Тех, кто ждёт «сделайте за меня»','Думают, что бизнес за них построят другие.',
 'Я даю систему и стратегию. Действия ваши. Без них результата не будет ни с одним наставником.')
s[8]=no(8,6,'Тех, у кого виноваты все вокруг','Рынок, алгоритмы, возраст, страна, сотрудники.',
 'Пока виноват кто-то другой, менять нечего. Результат начинается с фразы «это зависит от меня».')
s[9]=no(9,7,'Тех, кто торгуется и просит скидку «на&nbsp;пробу»','«Давайте дешевле, а если понравится, продолжим».',
 'Кто сомневается в себе на старте, тот не дойдёт до результата. Личная работа это решение, а не эксперимент.')
s[10]=no(10,8,'Тех, кто приходит в остром кризисе','Развод, болезнь, аврал. Нет сил даже на один шаг в неделю.',
 'Сейчас вам нужна опора, а не стратегия. Вернитесь, когда появятся силы, я буду рад.')
s[11]=txt(11,'А <span class="y">кого я беру</span>',
 '<b>Профессионала с результатами</b>, которому нужно больше клиентов и система продаж, чтобы зарабатывать больше меньшими усилиями.<br><br>Результат получает <span class="y">каждый</span>. Он разный, потому что зависит от вашего потенциала: у одного <b>+500 000 €</b> прибыли, у другого личный доход растёт <b>в 20 раз</b>.')
s[12]=txt(12,'Первый месяц <span class="y">работы</span>',
 'Мы встречаемся <b>раз в неделю</b>.<br><br>В первый месяц мы сразу устраняем главные ошибки, которые <span class="y">воруют</span> у вас клиентов и доход.<br><br>И выстраиваем стратегию: что, когда и в каком порядке делать дальше.')
s[13]=txt(13,'Сколько стоит <span class="y">промедление</span>',
 'Один клиент приносит вам <b>2 000 €</b> чистой прибыли.<br>Каждую неделю вы недополучаете хотя бы одного.<br><br>Это <span class="y">8 000 €</span> в месяц.<br><span class="y">96 000 €</span> в год.<br>За три года <span class="y">288 000 €</span>.<br><br>Это дом в Испании с видом на море, который вы так и не купили.')
s[14]=S(14,N,box(f'''<div style="font-weight:800;font-size:44px;color:{Y};letter-spacing:3px">В ЭТОМ МЕСЯЦЕ</div>
<div style="display:flex;justify-content:center;gap:40px;margin-top:30px">{''.join(f'<div style="width:230px;height:230px;border-radius:30px;border:5px solid {Y};display:flex;align-items:center;justify-content:center;font-weight:800;font-size:150px;color:{Y}">{n}</div>' for n in (1,2))}</div>
<h1 style="font-size:82px;margin-top:40px">Только <span class="y">2 места</span></h1>
<div class="p" style="font-size:46px;margin-top:26px;line-height:1.34">Каждому клиенту я отдаю личное время и отвечаю за его результат. Поэтому больше двух человек в месяц я не беру.</div>''',center=True))
s[15]=txt(15,'Главный <span class="y">вывод</span>',
 'Я не продаю своё время. Я выбираю людей, с которыми результат становится <b>неизбежным</b>.<br><br>Узнали себя в «не беру»? Это не приговор, а список того, что стоит изменить уже сегодня.')
s[16]=S(16,N,box(f'''<h1 style="font-size:74px;text-transform:none;line-height:1.12">Узнали себя в <span class="y">«беру»</span>?</h1>
<div class="p" style="font-size:46px;margin-top:28px">Напишите мне в личные сообщения слово</div>
<div style="margin-top:36px;background:{Y};color:{NV};padding:38px 20px;border-radius:18px;box-shadow:0 0 60px rgba(245,197,66,.35)"><div style="font-weight:800;font-size:104px;line-height:1">«ЛИЧНО»</div><div style="font-weight:600;font-size:40px;margin-top:14px">отвечу сам и скажу, подходите ли вы</div></div>
<div class="p" style="font-size:42px;margin-top:34px">Осталось 2 места. Когда они займут&shy;ся, запись закроется до следующего месяца</div>''',center=True),last=True)
render(s,'/home/claude/work/out_otbor2')
