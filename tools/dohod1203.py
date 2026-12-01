# Карусели ДОХОД на 03.12.2026: мини-продукты за вечер, 9 программ от ИИ.
# Фон: яркие градиенты без фото (в этот запуск Chrome не отдавал скриншоты, фото Unsplash не перенести).
import sys
sys.path.insert(0, '/home/claude/chernoviki-karuseli/tools')
from gendesign import *

GR = {
    'pink':   'linear-gradient(155deg,#FF2E7E 0%,#FF5E5B 48%,#FF9F43 100%)',
    'ocean':  'linear-gradient(155deg,#00B4FF 0%,#3A5BFF 52%,#7B2FF7 100%)',
    'violet': 'linear-gradient(155deg,#7B2FF7 0%,#C02BD9 50%,#FF2E7E 100%)',
    'teal':   'linear-gradient(155deg,#00D2A8 0%,#00A3E0 55%,#3A5BFF 100%)',
    'berry':  'linear-gradient(155deg,#E8175D 0%,#B5179E 55%,#7209B7 100%)',
    'sky':    'linear-gradient(155deg,#12C2E9 0%,#7F5CFF 55%,#F64F9C 100%)',
}
DECO = ('<div style="position:absolute;width:760px;height:760px;border-radius:50%;right:-260px;top:-240px;background:radial-gradient(circle,rgba(255,255,255,.34),rgba(255,255,255,0) 68%)"></div>'
        '<div style="position:absolute;width:680px;height:680px;border-radius:50%;left:-300px;bottom:-260px;background:radial-gradient(circle,rgba(255,230,120,.38),rgba(255,230,120,0) 68%)"></div>'
        '<div style="position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.07) 1px,transparent 1px);background-size:60px 60px"></div>')
TOP = '<style>.y,.mk{white-space:nowrap} h1,.p{text-shadow:0 3px 14px rgba(40,0,60,.35)}</style><div class="top" style="color:#fff;opacity:.92"><span>@bravo.konstantin</span><span></span></div>'

def G(bg, inner, center=True):
    pos = 'top:0;bottom:80px;display:flex;flex-direction:column;justify-content:center' if center else 'top:150px'
    return f'<div class="s" style="background:{GR[bg]}">{DECO}{TOP}<div class="txt" style="{pos}">{inner}</div></div>'

def tag(t):
    return f'<div style="display:inline-block;align-self:flex-start;background:#fff;color:{NV};font-weight:800;font-size:28px;letter-spacing:3px;padding:8px 22px;border-radius:10px;text-transform:uppercase">{t}</div>'

def icon(e, size=150):
    return f'<div style="width:{size}px;height:{size}px;border-radius:40px;background:rgba(255,255,255,.22);border:3px solid rgba(255,255,255,.55);display:flex;align-items:center;justify-content:center;font-size:{int(size*.56)}px;margin-bottom:30px">{e}</div>'

def box(title, text):
    return f'<div style="margin-top:34px;border-radius:26px;background:rgba(14,34,68,.82);border:3px solid {Y};padding:26px 34px"><div style="font-weight:800;font-size:30px;color:{Y};letter-spacing:2px">{title}</div><div style="font-weight:600;font-size:36px;line-height:1.36;color:#fff;margin-top:10px">{text}</div></div>'

def lst(items, size=36):
    return ''.join(f'<div style="display:flex;align-items:center;gap:20px;border-radius:20px;background:rgba(14,34,68,.55);border:2px solid rgba(255,255,255,.6);padding:16px 26px;margin-top:14px"><div style="font-size:40px">{e}</div><div style="font-weight:700;font-size:{size}px;line-height:1.25">{t}</div></div>' for e, t in items)

def price(t):
    return f'<div style="margin-top:30px;display:inline-block;align-self:flex-start;background:{Y};color:{NV};font-weight:800;font-size:44px;padding:14px 30px;border-radius:16px;box-shadow:0 10px 40px rgba(60,0,80,.3)">Ориентир цены: {t}</div>'

def niche(bg, e, k, title, task, items, pr):
    return G(bg, f'{icon(e,130)}{tag(f"ниша {k} из 5")}<h1 style="font-size:66px;margin-top:20px">{title}</h1>'
                 f'<div class="p" style="font-size:38px;margin-top:20px">Мини-продукт: <b style="color:#fff">«{task}»</b></div>{lst(items,37)}{price(pr)}')

def me(bg, title, text):
    return G(bg, f'''{tag("моя история")}<h1 style="font-size:66px;margin-top:20px">{title}</h1><div class="p" style="font-size:42px">{text}</div>
<div style="margin-top:46px;border-radius:30px;background:rgba(14,34,68,.82);border:3px solid {Y};padding:30px 40px">
<div style="font-weight:800;font-size:110px;line-height:1;color:{Y}">300 000+</div>
<div style="font-weight:600;font-size:40px;line-height:1.3;margin-top:14px;color:#E6ECF5">подписчиков за год <b style="font-weight:800;color:#fff">без рекламы и коллабораций</b></div></div>''')

def cta(bg, title_html):
    return G(bg, f'''<div style="text-align:center">{icon("💶",170).replace("margin-bottom:30px","margin:0 auto 40px")}<h1 style="font-size:66px;text-transform:none;line-height:1.15">{title_html}</h1>
<div style="margin-top:56px;background:{Y};color:{NV};padding:36px 20px;border-radius:18px;box-shadow:0 0 60px rgba(255,240,150,.55)"><div style="font-weight:800;font-size:84px;line-height:1;white-space:nowrap">Пишите «ДОХОД» &darr;</div><div style="font-weight:600;font-size:36px;margin-top:12px">и смотрите личное сообщение от меня</div></div></div>''')

def cover(bg, emojis, tg, title, sub):
    row = ''.join(f'<div style="width:150px;height:150px;border-radius:38px;background:rgba(255,255,255,.24);border:3px solid rgba(255,255,255,.6);display:flex;align-items:center;justify-content:center;font-size:84px;transform:rotate({r}deg)">{e}</div>' for e, r in emojis)
    return G(bg, f'<div style="display:flex;gap:26px;margin-bottom:60px">{row}</div>{tag(tg)}<h1 style="font-size:86px;margin-top:26px">{title}</h1><div class="p" style="font-size:44px">{sub}</div>')

OUT = '/home/claude/chernoviki-karuseli/out_'
which = sys.argv[1]

if which == 'mini':
    s = {}
    s[1] = cover('pink', [('🥗', -6), ('🧸', 4), ('💄', -3), ('🤖', 6)], 'мини-продукты',
                 '5 мини-продуктов, которые можно создать <span class="y">за 1 вечер</span>',
                 'И продавать от 10 до 50 €. Примеры для пяти ниш и как выбрать свою тему')
    s[2] = G('ocean', f'{icon("💡")}{tag("сначала главное")}<h1 style="margin-top:20px">Не нужен курс на 3 месяца</h1>'
                      f'<div class="p">Человек платит не за объём, а за решение <b style="color:#fff">одной конкретной задачи</b>. Сегодня, а не «когда-нибудь».</div>'
                      + box('ФОРМУЛА МИНИ-ПРОДУКТА', 'Одна боль → одно решение → одна понятная цена'))
    s[3] = niche('teal', '🥗', 1, 'Нутрициолог', 'Меню на неделю, чтобы не думать, что приготовить',
                 [('📅', 'Готовое меню на 7 дней'), ('🍳', 'Простые рецепты'), ('🛒', 'Список покупок'), ('🔄', 'Варианты замены продуктов')], '15–25 €')
    s[4] = niche('violet', '🧸', 2, 'Логопед', '10 речевых игр для детей 3–5 лет дома',
                 [('🎬', 'Короткие видео с объяснением игр'), ('🖨️', 'Карточки для печати'), ('💬', 'Подсказки для родителей')], '19–35 €')
    s[5] = niche('pink', '🧴', 3, 'Косметолог', 'Домашний уход без лишних баночек',
                 [('🎬', 'Видео об основных этапах ухода'), ('📝', 'Шпаргалка по средствам для типов кожи'), ('✅', 'Чек-лист: разбор своей косметички'), ('☀️', 'Базовый уход утром и вечером')], '15–35 €')
    s[6] = niche('ocean', '🤖', 4, 'Эксперт по ИИ', 'Контент для блога на месяц за один вечер',
                 [('🎬', 'Пошаговая видеоинструкция'), ('⌨️', 'Готовые запросы для ИИ'), ('🗓️', 'Шаблон контент-плана'), ('💡', 'Примеры тем и постов')], '25–50 €')
    s[7] = niche('berry', '💄', 5, 'Визажист', 'Быстрый макияж на каждый день за 10 минут',
                 [('🎬', 'Короткий видеоурок'), ('🖌️', 'Список продуктов и кистей'), ('🎨', 'Как подобрать оттенки'), ('⚠️', 'Разбор частых ошибок')], '15–25 €')
    s[8] = G('sky', f'{icon("🎯")}{tag("как выбрать тему")}<h1 style="margin-top:20px">Три вопроса к себе</h1>'
                    + lst([('❓', 'О чём меня спрашивают чаще всего?'), ('⚡', 'Какую задачу я решаю быстрее других?'), ('💶', 'За что человек заплатит уже сегодня?')], 38)
                    + '<div class="p" style="font-size:36px;margin-top:30px">Цены здесь ориентир. Итог зависит от ниши и от того, насколько вам доверяет аудитория.</div>')
    s[9] = me('teal', 'Я начинал онлайн с нуля в 52 года', 'Первый продукт не обязан быть большим. Он обязан решать одну задачу.')
    s[10] = cta('pink', 'Хотите превратить свой опыт <span class="it" style="font-size:76px">в доход?</span>')

if which == 'programmy':
    s = {}
    s[1] = cover('ocean', [('🎬', -6), ('💶', 4), ('📊', -3), ('🗂️', 6)], 'ИИ вместо подписок',
                 '9 программ, которые ИИ <span class="y">соберёт вам</span> сам',
                 'Вместо того чтобы платить за них каждый месяц. Claude делает их по обычному запросу')
    s[2] = G('violet', f'{icon("🧾")}{tag("знакомо?")}<h1 style="margin-top:20px">Платите каждый месяц, пользуетесь десятой частью</h1>'
                       f'<div class="p">Видеоредактор, CRM, трекер расходов, заметки. У каждого своя подписка и сотни лишних кнопок.</div>'
                       + box('ЧТО ИЗМЕНИЛОСЬ', 'ИИ Claude умеет собирать простые программы прямо в чате: по-русски, только с нужными вам функциями.'))
    s[3] = G('pink', f'{icon("🎬")}{tag("для контента")}<h1 style="margin-top:20px">Программы 1–3</h1>'
                     + lst([('✂️', 'Видеоредактор: вырезает паузы, ставит субтитры'), ('🖼️', 'Пакетный редактор картинок: размер, сжатие, водяной знак'), ('📈', 'Радар трендов: собирает темы и идеи в вашей нише')], 40))
    s[4] = G('teal', f'{icon("💶")}{tag("для денег и клиентов")}<h1 style="margin-top:20px">Программы 4–6</h1>'
                     + lst([('📊', 'Трекер расходов: категории, бюджет, лишние подписки'), ('🧾', 'Генератор счетов: ваш логотип и контроль неоплаченных'), ('🤝', 'Своя CRM: клиенты, заявки и напоминания, кому написать')], 40))
    s[5] = G('berry', f'{icon("🗂️")}{tag("для работы")}<h1 style="margin-top:20px">Программы 7–9</h1>'
                      + lst([('🎙️', 'Протокол созвонов: краткое резюме и задачи'), ('📉', 'Дашборд: главные цифры бизнеса на одном экране'), ('📒', 'Свой «Notion»: заметки, задачи, базы')], 40))
    s[6] = G('sky', f'{icon("⌨️")}{tag("пример запроса")}<h1 style="margin-top:20px">Как попросить</h1>'
                    + box('НАПИШИТЕ CLAUDE', '«Сделай мне трекер расходов: категории, график по месяцам, выгрузка в таблицу. Интерфейс на русском. Сначала задай мне 5 вопросов, потом собирай».')
                    + '<div class="p" style="font-size:38px;margin-top:30px">ИИ уточнит детали и соберёт рабочую версию. Дальше просто просите: «добавь», «убери», «сделай крупнее».</div>')
    s[7] = G('violet', f'{icon("⚖️")}{tag("честно")}<h1 style="margin-top:20px">Где есть подвох</h1>'
                       + lst([('✅', 'Трекер, CRM, счета, заметки собираются за вечер'), ('🔌', 'Видео и расшифровке созвонов нужны доп. сервисы и настройка'), ('💾', 'Делайте копии данных и проверяйте расчёты сами')], 38))
    s[8] = G('teal', f'{icon("🚀")}{tag("где тут доход")}<h1 style="margin-top:20px">Такие программы уже заказывают</h1>'
                     f'<div class="p">CRM для мастера маникюра. Счета для фрилансера. Дашборд для небольшого магазина.</div>'
                     + box('ИДЕЯ', 'Соберите программу сначала для себя. Потом покажите тем, у кого та же боль.'))
    s[9] = me('pink', 'Я начинал онлайн с нуля в 52 года', 'Сегодня ИИ делает за вечер то, на что раньше нанимали программиста.')
    s[10] = cta('ocean', 'Хотите, чтобы ИИ работал <span class="it" style="font-size:76px">на ваш доход?</span>')

render(s, OUT + which); print('ok', which)
