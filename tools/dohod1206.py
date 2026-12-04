# Карусель ДОХОД на 06.12.2026: 7 самых спокойных стран (Global Peace Index 2025).
# Фото Unsplash (free) в /home/claude/work/ph2/u<имя>.jpg (снимки через Chrome zoom, см. SAVEBOT_ZADACHA.md).
import sys
sys.path.insert(0, '/home/claude/chernoviki-karuseli/tools')
src = open('/home/claude/chernoviki-karuseli/tools/dohod1203.py').read().split("OUT = ")[0]
exec(src)
import phlib
from phlib import ph, phc, cardsL, chipY

def src_note(t):
    return f'<div style="margin-top:22px;font-weight:600;font-size:26px;color:rgba(255,255,255,.88);text-shadow:0 2px 8px rgba(0,0,0,.6)">Источник: {t}</div>'

GPI = src_note('Global Peace Index 2025, Institute for Economics &amp; Peace')
OUT = '/home/claude/chernoviki-karuseli/out_'
which = sys.argv[1]
s = {}

if which == 'strany':
    s[1] = ph(1, 11, 'usunset',
              '7 самых <span class="y">спокойных</span> стран мира',
              'Где можно жить спокойно. И почему спокойствие начинается не с паспорта', tag='рейтинг 2025', h1=84)
    s[2] = G('ocean', f'{icon("🌍")}{tag("как считали")}<h1 style="margin-top:20px">Индекс миролюбия</h1>'
                      f'<div class="p">Global Peace Index каждый год сравнивает 163 страны по 23 показателям: преступность, конфликты, армия, политическая стабильность.</div>'
                      + box('ВАЖНО', 'Это рейтинг безопасности. Не богатства и не счастья.'))
    s[3] = ph(3, 11, 'uiceland', '№1 Исландия',
              'Самая мирная страна мира 17 лет подряд. И первая в мире по безопасности.',
              tag='место 1', extra=GPI)
    s[4] = ph(4, 11, 'uireland', '№2 Ирландия',
              'Второе место второй год подряд. По низкой милитаризации 5-е место в мире.',
              tag='место 2', extra=GPI)
    s[5] = ph(5, 11, 'unz', '№3 Новая Зеландия',
              'За год поднялась на два места и стала самой мирной страной Азиатско-Тихоокеанского региона.',
              tag='место 3', extra=GPI)
    s[6] = ph(6, 11, 'uaustria', '№4 Австрия',
              'Сильные позиции по безопасности и низкой милитаризации. Балл тот же, что у Швейцарии.',
              tag='место 4', extra=GPI)
    s[7] = ph(7, 11, 'uswiss', '№5 Швейцария',
              'Нейтралитет и мало насильственных преступлений. Я живу здесь после переезда и вижу это каждый день: порядок держится на доверии.',
              tag='место 5', extra=GPI)
    s[8] = ph(8, 11, 'using', '№6 Сингапур',
              'Самая мирная страна Юго-Восточной Азии. Без погибших в конфликтах за последние годы.',
              tag='место 6', extra=GPI)
    s[9] = ph(9, 11, 'uport', '№7 Португалия',
              'Вернулась в десятку: люди меньше боятся преступности, политика стала стабильнее. Дальше идут Дания, Словения и Финляндия.',
              tag='место 7', extra=GPI)
    s[10] = phc(10, 11, 'upier',
                f'{chipY("а теперь честно")}<h1 style="margin-top:22px;font-size:68px">Спокойная страна не делает спокойной вашу жизнь</h1>'
                + cardsL([('💶', 'Тревога о деньгах переезжает вместе с вами'), ('🔗', 'Один доход значит одна точка опоры'), ('💻', 'Доход онлайн не привязан к стране')], 38)
                + '<div class="p" style="font-size:36px;margin-top:26px">Я начинал онлайн с нуля в 52 года. Спокойствие даёт не адрес, а доход, который вы строите сами.</div>', dark=.45)
    s[11] = cta('ocean', 'Хотите доход, который <span class="it" style="font-size:76px">не зависит от страны?</span>')

render(s, OUT + which); print('ok', which)
