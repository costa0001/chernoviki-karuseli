from phlib import *
import os
n = 11; sl = {}
sl[1] = ph(1, n, 's_18', '<span style="color:#F5C542">В 29 лет он</span> перенёс инсульт.<br>Не пил. Не курил. Ходил в зал <span style="color:#F5C542">3 раза в неделю.</span>', 'Но одна привычка незаметно разрушала его мозг…', h1=70, pos='center 30%')
sl[2] = phc(2, n, 's_56', f'''<div class="tag">29 лет</div><h1 style="margin-top:20px">Здоров по всем показателям</h1><div style="margin-top:24px">{cardsL([('🚭', 'Не пьёт и не курит'), ('🏋️', 'Зал 3 раза в неделю'), ('❤️', 'Давление в норме'), ('🧪', 'Холестерин и вес в норме')], 38)}</div>''', dark=.45)
sl[3] = ph(3, n, 's_4', 'Однажды утром он не смог пошевелить <span class="y">правой рукой</span>', 'Речь стала невнятной. Зрение поплыло. Приёмный покой, снимок мозга. Диагноз: <b style="color:#fff">инсульт. В 29 лет.</b>', pos='center 70%')
sl[4] = ph(4, n, 's_5', 'Врачи проверили всё', 'Генетика: без изменений. Сердце: без пороков. Кровь: без нарушений. <span class="y">Тогда невролог задал вопрос,</span> который до этого никто не задавал.')
sl[5] = phc(5, n, 's_30', f'''<div style="text-align:center"><div class="tag">вопрос невролога</div>
<h1 style="font-size:76px;text-transform:none;margin-top:26px">«Сколько часов вы спите?»</h1>
<div style="margin-top:60px;background:rgba(10,23,48,.8);border:3px solid {Y};border-radius:28px;padding:34px 40px"><div class="p" style="margin:0;font-size:46px">«4–5. Иногда меньше.<br>Встаю рано, чтобы <span class="y">успеть в зал</span>».</div></div></div>''', dark=.55)
sl[6] = ph(6, n, 's_72', 'Привычка: <span class="y">недосып годами</span>', 'Не одна плохая ночь, а годы по 4–5 часов. Он этим даже гордился и повторял: <b style="color:#fff">«Высплюсь, когда умру».</b>')
sl[7] = phc(7, n, 's_60', f'''<div class="tag">что происходит во сне</div><h1 style="margin-top:20px">Ночь — это ремонт для сосудов</h1>
<div style="display:flex;gap:24px;margin-top:40px">
<div style="flex:1;border-radius:26px;background:rgba(10,23,48,.8);border:3px solid {Y};padding:30px"><div style="font-weight:800;font-size:34px;color:{Y}">Глубокий сон</div><div class="p" style="font-size:36px;margin-top:16px">Давление снижается, сосуды отдыхают и восстанавливаются</div></div>
<div style="flex:1;border-radius:26px;background:rgba(10,23,48,.8);border:3px solid #9AA6B8;padding:30px"><div style="font-weight:800;font-size:34px;color:#FF8A80">Недосып</div><div class="p" style="font-size:36px;margin-top:16px">Отдыха нет. Давление чаще держится выше, сосуды изнашиваются</div></div></div>''', dark=.55)
sl[8] = phc(8, n, 's_59', f'''<div class="tag">что говорит наука</div><h1 style="margin-top:20px">Мышцы росли. Сосуды изнашивались</h1>
<div style="margin-top:40px;border-radius:30px;background:rgba(10,23,48,.82);border:3px solid {Y};padding:34px 40px">
<div style="font-weight:800;font-size:120px;line-height:1;color:{Y}">+29%</div>
<div class="p" style="font-size:38px;margin-top:16px">к риску инсульта у тех, кто спит 5–6 часов и меньше. Анализ 43 исследований, 2025 год</div></div>''', dark=.5)
sl[9] = ph(9, n, 's_11', '«Высплюсь, когда умру» — <span class="y">это не дисциплина</span>', 'Чаще всего сон забирают деньги: вторая работа, ночные подработки, ранние смены. Кажется, что по-другому нельзя.')
sl[10] = ph(10, n, 's_67', 'Доход не должен стоить вам <span class="y">здоровья</span>', 'Можно зарабатывать онлайн на своём опыте и спокойно спать 7–8 часов. Я начинал с нуля в 52 года.')
sl[11] = cta_dohod(11, n, 's_69', 'Хотите доход, ради которого <span class="it" style="font-size:76px">не нужно жертвовать сном?</span>')
render(sl, os.path.abspath('/home/claude/chernoviki-karuseli/out_insult')); print('ok')
