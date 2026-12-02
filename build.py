# Генератор index.html: одежда для котика с доставкой на дом по Белграду (Pet Market, petmarket.rs).
# Стили и скрипты берутся из шаблона страницы WB (../odezhda-dlya-kotika/template.html).
# Данные со страниц petmarket.rs 02.12.2026. Курс: средний курс НБС на 02.12.2026 (курсовая листа № 230).
import html

RATE = 108.3134  # RSD за 1 $
E = html.escape
BASE = "https://petmarket.rs/psi/odeca-za-pse/dukserice-i-dzemperi/"

def usd(rsd):
    return f"${rsd / RATE:.2f}".replace(".", ",")

def rsd(x):
    return f"{x:,}".replace(",", " ") + " RSD"

ITEMS = [
 dict(k="kenton", n=8, badge=("★ Лучший выбор", "best"),
      name="Trixie Kenton, вязаный свитер с косами", sr="Trixie: Džemper za pse Kenton",
      price=1460, size="S, 33 cm", dims="обхват 40 · длина спинки 33 см",
      why="Длина спинки 33 см, ровно как у котика. Обхват 40 см, на 7 см больше груди котика. Лямки вокруг задних лап помогают подтянуть свитер, чтобы он не болтался. Если хочется плотнее, есть размер «XS, 30 cm»: обхват 38 см, спинка 30 см, 1 370 RSD.",
      mat="синтетическая шерсть (акрил)", warm="магазин пишет: хорошо греет", fasten="без застёжки, лямки вокруг задних лап",
      colors=[("красный", "trixie-dzemper-za-pse-kenton-red.html", "PW680033"), ("чёрный", "trixie-dzemper-za-pse-kenton-black.html", "PW680003"),
              ("синий", "trixie-dzemper-za-pse-kenton-blue.html", "PW680063"), ("серый", "trixie-dzemper-za-pse-kenton-grey.html", "PW680013"),
              ("серо-коричневый", "trixie-dzemper-za-pse-kenton-taupe.html", "PW680053")],
      plus=["Длина спинки совпадает с котиком", "5 цветов", "Лямки подтягивают свитер"],
      minus=["Акрил, не натуральная шерсть"],
      alts=["Красный свитер Trixie Kenton на манекене", "Чёрный свитер Kenton", "Синий свитер Kenton", "Серый свитер Kenton", "Серо-коричневый свитер Kenton", "Вязка косами крупным планом", "Высокий ворот", "Лямка вокруг задней лапы"]),
 dict(k="nordic", n=7, badge=("С капюшоном", "soft"),
      name="Trixie Be Nordic, толстовка с капюшоном", sr="Trixie: Dukserica za pse Be Nordic",
      price=1460, size="XS, 30 cm", dims="грудь 40 · длина спинки 30 см",
      why="Грудь 40 см, запас 7 см к груди котика. Спинка 30 см, на 3 см короче, чем у котика. Следующий размер «S, 33 cm» с грудью 44 см будет свободнее на 11 см.",
      mat="хлопок и полиэстер, тёплая изнанка", warm="магазин пишет: хорошо держит тепло", fasten="без застёжки, капюшон пристёгивается на пуговицу",
      colors=[("серо-голубой", "trixie-dukserica-za-pse-be-nordic-blue.html", "PW67482"), ("тёмно-серый", "trixie-dukserica-za-pse-be-nordic-grey.html", "PW67492"),
              ("бирюзовый", "trixie-dukserica-za-pse-be-nordic-petrol.html", "PW680702")],
      plus=["Мягкая тёплая изнанка", "3 цвета", "Стирка в машине при 30 °C"],
      minus=["Спинка на 3 см короче"],
      alts=["Собака в тёмно-серой толстовке Be Nordic", "Собака в серо-голубой толстовке", "Серо-голубая толстовка на манекене", "Тёмно-серая толстовка", "Бирюзовая толстовка на манекене", "Компас на спине тёмно-серой толстовки", "Якорь на спине серо-голубой толстовки"]),
 dict(k="sand", n=4, badge=("Застёжка-липучка", "soft"),
      name="Trixie Be Nordic Flensburg, толстовка с капюшоном", sr="Trixie: Dukserica za pse sa kapuljačom Be Nordic Sand",
      price=1570, size="XS, 30 cm", dims="шея 32 · обхват 40 · длина спинки 30 см",
      why="Обхват 40 см, запас 7 см к груди котика. Горло 32 см, свободно для шеи 25 см. Спинка 30 см, на 3 см короче, чем у котика. Липучка на животе: толстовку не надо натягивать через голову.",
      mat="хлопок и полиэстер, мягкая начёсанная изнанка", warm="1 из 4 по шкале Trixie", fasten="липучка на животе, капюшон на кнопке",
      colors=[("песочный", "trixie-dukserica-za-pse-sa-kapuljacom-be-nordic-sand.html", "PW680732")],
      plus=["Легко надеть: липучка на животе", "Мягкая начёсанная изнанка"],
      minus=["Лёгкая: тепло 1 из 4", "Только один цвет"],
      alts=["Песочная толстовка Flensburg на манекене", "Собака в песочной толстовке на причале", "Надпись и якорь на спине", "Толстовка, вид спереди"]),
 dict(k="amst", n=4, badge=("Молния на спине", "soft"),
      name="Trixie Amsterdam, толстовка на молнии", sr="Trixie: Duks za pse Amsterdam Dark Green",
      price=2030, size="XS, 30 cm", dims="шея 32 · обхват 40 · длина спинки 30 см",
      why="Мерки те же, что у Flensburg: обхват 40 см, горло 32 см, спинка 30 см. Молния вдоль спины, через голову надевать не нужно.",
      mat="100% хлопок, мягкая начёсанная изнанка", warm="1 из 4 по шкале Trixie", fasten="молния вдоль спины, есть прорезь для шлейки",
      colors=[("тёмно-зелёный", "trixie-duks-za-pse-amsterdam-dark-green.html", "PW680712")],
      plus=["Чистый хлопок", "Удобно надевать: молния на спине", "Можно носить со шлейкой"],
      minus=["Самая дорогая", "Лёгкая: тепло 1 из 4"],
      alts=["Тёмно-зелёная толстовка Amsterdam на манекене", "Собака в толстовке Amsterdam на прогулке", "Молния вдоль спины", "Толстовка со шлейкой"]),
]

def card(it, i):
    k = it["k"]
    slides = "".join(
        f'<button type="button"><img src="img/{k}-{j}.jpg" alt="{E(a)}" loading="{"eager" if i < 2 and j == 1 else "lazy"}" onerror="this.closest(\'button\').remove()"></button>'
        for j, a in enumerate(it["alts"][: it["n"]], 1))
    badges = '<span class="badge v-ok">✓ Подойдёт</span>' + f'<span class="badge {it["badge"][1]}">{E(it["badge"][0])}</span>'
    colors = " · ".join(f'<a href="{BASE}{u}" target="_blank" rel="noopener">{E(c)}</a>' for c, u, _ in it["colors"])
    pl = "".join(f"<li>{E(x)}</li>" for x in it["plus"])
    mi = "".join(f"<li>{E(x)}</li>" for x in it["minus"])
    main = BASE + it["colors"][0][1]
    return f'''
<article class="card product reveal d{(i % 3) + 1}" id="{k}">
  <div class="carousel">
    <div class="track">{slides}</div>
    <span class="zoomhint">Нажмите, чтобы увеличить</span>
    <button class="cbtn prev" type="button" aria-label="Предыдущее фото">‹</button>
    <button class="cbtn next" type="button" aria-label="Следующее фото">›</button>
    <div class="dots"></div>
  </div>
  <div class="body">
    <div class="rank">{badges}</div>
    <h3>{E(it["name"])}</h3>
    <p class="srname">{E(it["sr"])}</p>
    <div class="price"><span class="usd">{usd(it["price"])}</span><span class="rub">{rsd(it["price"])}</span></div>
    <div class="sizebox"><span class="lbl">Размер для котика (на сайте так и называется)</span><span class="sz">{E(it["size"])}</span><span class="dims">{E(it["dims"])}</span></div>
    <p class="why">{E(it["why"])}</p>
    <ul class="facts">
      <li><span class="k">Цвета</span><span>{colors}</span></li>
      <li><span class="k">Материал</span><span>{E(it["mat"])}</span></li>
      <li><span class="k">Тепло</span><span>{E(it["warm"])}</span></li>
      <li><span class="k">Как надевать</span><span>{E(it["fasten"])}</span></li>
    </ul>
    <div class="pc"><div class="plus"><b>Плюсы</b><ul>{pl}</ul></div><div class="minus"><b>Минусы</b><ul>{mi}</ul></div></div>
    <a class="btn" href="{main}" target="_blank" rel="noopener">Заказать на petmarket.rs →</a>
  </div>
</article>'''

def table():
    return "".join(
        f'<tr><td><a href="#{it["k"]}">{E(it["name"])}</a></td><td><b>{E(it["size"])}</b></td>'
        f'<td class="dimcell">{E(it["dims"])}</td><td>{usd(it["price"])}<span class="sub">{rsd(it["price"])}</span></td>'
        f'<td>{len(it["colors"])}</td></tr>' for it in ITEMS)

BODY = '''<body>

<header class="hero">
  <div class="wrap herogrid">
    <div>
      <p class="eyebrow reveal">Подборка с доставкой на дом · Белград</p>
      <h1 class="reveal d1">Одежда для котика</h1>
      <ul class="chips reveal d3">
        <li>Шея <b>25 см</b></li>
        <li>Грудь <b>33 см</b></li>
        <li>Спинка <b>33 см</b></li>
        <li>Магазин <b>Pet Market</b></li>
        <li>Доставка <b>2–4 рабочих дня</b></li>
      </ul>
    </div>
    <figure class="mycat reveal d2">
      <img src="img/my-cat.jpg" alt="Котик в красной шапочке с оленьими рожками" data-lb>
      <figcaption>Для кого подборка</figcaption>
    </figure>
  </div>
</header>

<main>
<section>
  <div class="wrap">
    <div class="card verdict reveal">
      <div>
        <span class="badge best">★ Лучший выбор</span>
        <h2 style="margin-top:12px">Trixie Kenton, вязаный свитер, размер «S, 33 cm»</h2>
        <p>Длина спинки <strong>33 см, как у котика</strong>, обхват 40 см. Лямки вокруг задних лап подтягивают свитер. Есть 5 цветов. Стоит <strong>{{BEST_USD}}</strong> ({{BEST_RSD}}).</p>
      </div>
      <a class="btn" href="{{BEST_URL}}" target="_blank" rel="noopener">Заказать на petmarket.rs →</a>
    </div>
  </div>
</section>

<section id="how">
  <div class="wrap">
    <h2 class="reveal">Как заказать и как подбирала</h2>
    <div class="how">
      <div class="card reveal d1">
        <span class="num">1</span>
        <h3>Доставка на дом</h3>
        <p>Курьер AKS привозит на домашний адрес за 2–4 рабочих дня и звонит перед приездом. В выходные и праздники доставки нет. Заказы после 12:00 обрабатывают на следующий рабочий день.</p>
      </div>
      <div class="card reveal d2">
        <span class="num">2</span>
        <h3>Цена доставки и оплата</h3>
        <p>Доставка стоит 390 RSD ({{SHIP_USD}}). От 6 000 RSD ({{FREE_USD}}) бесплатно. Платить можно картой на сайте, по IPS-коду или наличными курьеру.</p>
      </div>
      <div class="card reveal d3">
        <span class="num">3</span>
        <h3>Размер = длина спинки</h3>
        <p>Trixie называет размеры по длине спинки: «XS, 30 cm», «S, 33 cm». Грудь котика 33 см, поэтому обхват вещи нужен от 35–36 см. У всех вариантов ниже он 40 см.</p>
      </div>
    </div>
  </div>
</section>

<section id="items">
  <div class="wrap">
    <h2 class="reveal">Подойдут котику <span class="count">{{N}}</span></h2>
    <p class="muted reveal sub-h">Формально это одежда для собак: в Pet Market одежда есть только в разделе для собак. Мерки и цены взяты со страниц магазина.</p>
    <div class="grid2">{{CARDS}}</div>
  </div>
</section>

<section id="compare">
  <div class="wrap">
    <div class="tablehead">
      <h2 class="reveal">Все {{N}} вещи в одной таблице</h2>
      <img class="sticker" src="img/sticker.jpg" alt="Смешной рыжий котик в вязаной шапке и шарфе" title="Фото: Ms angie gray, CC BY-SA 4.0, Wikimedia Commons">
    </div>
    <div class="tablewrap reveal d1">
      <table>
        <thead><tr><th>Вещь</th><th>Размер</th><th>Мерки размера</th><th>Цена</th><th>Цветов</th></tr></thead>
        <tbody>{{TABLE}}</tbody>
      </table>
    </div>
  </div>
</section>
</main>

<footer>
  <div class="wrap">
    <p>Курс: 1 $ = {{RATE}} RSD, средний курс Национального банка Сербии на 02.12.2026 (курсовая листа № 230). Взят из <a href="https://kurs.resenje.org/api/v1/currencies/usd/rates/2026-12-02" target="_blank" rel="noopener">kurs.resenje.org</a>, сверить можно на <a href="https://www.nbs.rs/" target="_blank" rel="noopener">nbs.rs</a>.</p>
    <p>Цены, размеры, мерки, условия доставки и фото взяты с <a href="https://petmarket.rs/psi/odeca-za-pse/dukserice-i-dzemperi.html" target="_blank" rel="noopener">petmarket.rs</a> 2 декабря 2026 года.</p>
  </div>
</footer>

'''

tpl = open("../odezhda-dlya-kotika/template.html", encoding="utf-8").read()
head = tpl[: tpl.index("<body>")]
tail = tpl[tpl.index('<div class="lb"'):]
head = head.replace("<title>Одежда для котика по меркам</title>", "<title>Одежда для котика: доставка по Белграду</title>")
head = head.replace("</style>", ".srname{margin:-6px 0 0;color:var(--muted);font-size:14px;font-style:italic}\n</style>")
page = head + BODY + tail
best = ITEMS[0]
page = (page.replace("{{CARDS}}", "".join(card(it, i) for i, it in enumerate(ITEMS)))
            .replace("{{TABLE}}", table()).replace("{{N}}", str(len(ITEMS)))
            .replace("{{BEST_USD}}", usd(best["price"])).replace("{{BEST_RSD}}", rsd(best["price"]))
            .replace("{{BEST_URL}}", BASE + best["colors"][0][1])
            .replace("{{SHIP_USD}}", usd(390)).replace("{{FREE_USD}}", usd(6000))
            .replace("{{RATE}}", f"{RATE:.4f}".replace(".", ",")))
assert "{{" not in page
open("index.html", "w", encoding="utf-8").write(page)
print("ok", len(page))
