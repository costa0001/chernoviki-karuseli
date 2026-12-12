import sys
sys.path.insert(0,'/home/claude/chernoviki-karuseli/tools'); sys.path.insert(0,'/home/claude/work')
from phlib import ph, phc, chipY, Y, NV
from gendesign import render
N=12
def film(i,img,num,year,name,text,cast,pos='center'):
    extra=f'<div style="margin-top:22px;font-weight:700;font-size:32px;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.7)">В ролях: <span style="color:{Y}">{cast}</span></div>'
    return ph(i,N,img,f'«{name}»',text,tag=f'фильм {num} · {year}',h1=68,extra=extra,pos=pos)
s={}
s[1]=ph(1,N,'me','10 фильмов, после которых женщина <span class="y">вспоминает</span> свою силу',
        'Смотреть в одиночестве. Сохраните, чтобы не потерять', tag='подборка на вечер', h1=76, pos='center 25%')
F=[('ftos',1996,'Ускользающая красота','Тоскана, лето и тишина. После него хочется говорить тише и перестать спешить жить.','Лив Тайлер, Джереми Айронс'),
('fven',1998,'Опасная красота','Венеция XVI века. История женщины, которая поняла: её сила не в одобрении окружающих.','Кэтрин МакКормак, Руфус Сьюэлл'),
('fsah',1990,'Под покровом небес','Сахара и бесконечный горизонт. О свободе, страсти и встрече с собой настоящей.','Дебра Уингер, Джон Малкович'),
('fflw',2002,'Часы','Три женщины, три эпохи, один день. После фильма иначе смотришь на свою жизнь и время.','Николь Кидман, Джулианна Мур, Мерил Стрип'),
('fcho',2000,'Шоколад','Напоминание: удовольствие не роскошь, а часть полноценной жизни.','Жюльет Бинош, Джонни Депп'),
('fkyo',2005,'Мемуары гейши','Большой урок женского присутствия и внутреннего достоинства.','Чжан Цзыи, Мишель Йео'),
('fros',1999,'Красота <span style="white-space:nowrap">по-американски</span>','Не про красоту тела, а про жажду жизни, которую невозможно спрятать.','Аннетт Бенинг, Кевин Спейси'),
('fbal',2010,'Ешь, молись, люби','Италия, Индия, Бали. Женщина в 30+ решается начать жизнь заново и находит себя.','Джулия Робертс, Хавьер Бардем'),
('fpra',1988,'Невыносимая лёгкость бытия','Прага 60-х. Про чувственность, свободу и смелость быть собой.','Жюльет Бинош, Дэниел Дэй-Льюис'),
('fnyc',1961,'Завтрак у Тиффани','Нью-Йорк и самая элегантная героиня кино. Лёгкость можно выбрать.','Одри Хепбёрн, Джордж Пеппард')]
for j,(img,y,n,t,c) in enumerate(F): s[j+2]=film(j+2,img,j+1,y,n,t,c)
s[12]=phc(12,N,'fcin',f'''<div style="text-align:center"><h1 style="font-size:66px;text-transform:none;line-height:1.15">А какой фильм <span class="y">ваш любимый?</span></h1>
<div class="p" style="font-size:40px;margin-top:28px">Напишите его в комментариях. Пусть другие найдут классное кино на вечер</div>
<div style="margin-top:50px;background:{Y};color:{NV};padding:34px 20px;border-radius:18px;box-shadow:0 0 60px rgba(245,197,66,.35)"><div style="font-weight:800;font-size:72px;line-height:1;white-space:nowrap">Подпишитесь</div><div style="font-weight:600;font-size:36px;margin-top:12px">впереди ещё больше подборок</div></div></div>''',dark=.85,last=True)
render(s,'/home/claude/work/out_filmy')
