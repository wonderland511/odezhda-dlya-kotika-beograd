# Генератор index.html: одежда для котика с доставкой на дом по Белграду.
# Магазины: Pet Market (petmarket.rs) и Premium Pet (premiumpet.rs).
# Стили и скрипты берутся из шаблона страницы WB (../odezhda-dlya-kotika/template.html).
# Данные со страниц магазинов 02.12.2026. Курс: средний курс НБС на 02.12.2026 (курсовая листа № 230).
import html

RATE = 108.3134  # RSD за 1 $
E = html.escape
PM = "https://petmarket.rs/psi/odeca-za-pse/dukserice-i-dzemperi/"
PP = "https://premiumpet.rs/psi/odeca-za-pse/"

def usd(rsd):
    return f"${rsd / RATE:.2f}".replace(".", ",")

def rsd(x):
    return f"{x:,}".replace(",", " ") + " RSD"

# ---------- Смешные и милые (Premium Pet) ----------
CUTE = [
 dict(k="deer", n=1, shop="Premium Pet", badge=("🦌 Самый милый", "best"), ok="✓ Размер по спинке",
      name="Свитер с оленёнком «Xmas Reindeer»", sr="Croci: Džemper Xmas Reindeer pink",
      price=2909, size="35 cm", dims="размер 35 cm",
      why="Розовый вязаный свитер с мордочкой оленёнка: рожки, красный носик, закрытые глазки. Есть размеры 25, 35 и 40 см, а 30 см нет. Что именно означают эти сантиметры, магазин не поясняет, обхват груди тоже не указан. 35 см ближе всего к спинке котика (33 см).",
      facts=[("Бренд", "Croci, Италия"), ("Цвет", "розовый")],
      colors=[("розовый, 35 cm", "https://premiumpet.rs/psi/oprema-za-pse/novogodisnji-program/dzemper-xmas-reindeer-35cm-pink-5951")],
      alts=["Розовый свитер с вышитым оленёнком"]),
 dict(k="bonbon", n=3, shop="Premium Pet", badge=("Помпоны", "soft"), ok="✓ Размер по спинке",
      name="Свитер с помпонами «Bonbon»", sr="Ferribiella: Džemper Bonbon",
      price=4469, size="33", dims="для длины спинки 33 см",
      why="Вязаный свитер с высоким воротом, весь в разноцветных помпонах. Ferribiella подписывает размер длиной спинки питомца: «33» — для спинки 33 см, ровно как у котика. Обхват груди не указан.",
      facts=[("Бренд", "Ferribiella, Италия"), ("Цвета размера 33", "красный, розовый, синий")],
      colors=[("красный", PP + "dzemperi-za-pse/dzemper-bonbon-33-crveni-646"), ("розовый", PP + "dzemperi-za-pse/dzemper-bonbon-33-roze-642"),
              ("синий", PP + "dzemperi-za-pse/dzemper-bonbon-33-plavi-644")],
      alts=["Красный свитер с разноцветными помпонами", "Розовый свитер с помпонами", "Синий свитер с помпонами"]),
 dict(k="wings", n=1, shop="Premium Pet", badge=("👼 Ангелочек", "soft"), ok="✓ Размер по спинке",
      name="Футболка с крылышками ангела «Wings»", sr="Croci: Majica Wings",
      price=4289, size="35 cm", dims="размер 35 cm",
      why="Полосатая футболка с серебристыми крылышками на спине. Размеры идут через 5 см, что именно они означают, магазин не поясняет. Взяла 35 cm как ближайший к спинке котика (33 см). Футболка из летней коллекции, это не тёплая вещь, а для дома и фото.",
      facts=[("Бренд", "Croci, Италия"), ("Цвет", "розово-голубые полоски")],
      colors=[("полоски, 35 cm", PP + "haljine-za-pse/majica-wings-35cm-248")],
      alts=["Полосатая футболка с серебристыми крылышками ангела"]),
 dict(k="premoli", n=3, shop="Premium Pet", badge=("👁 Монстрик", "soft"), ok="✓ Размер по спинке",
      name="Костюм-монстрик с глазом на капюшоне «Premoli»", sr="Ferribiella: Duks Premoli",
      price=4680, size="30", dims="для длины спинки 30 см",
      why="Смешной костюм: на капюшоне большой глаз, все четыре штанины в чёрно-белую полоску, на животе карман. В наличии только размер 30, для спинки 30 см, это на 3 см короче котика. Для костюма со штанинами это немного впритык.",
      facts=[("Бренд", "Ferribiella, Италия"), ("Цвета размера 30", "чёрный с бирюзовым капюшоном, чёрный с розовым")],
      colors=[("бирюзовый капюшон", PP + "duks-za-psa/dduks-premoli-plavi-30-7583"), ("розовый капюшон", PP + "duks-za-psa/dduks-premoli-roze-30-7576")],
      alts=["Костюм Premoli: чёрный с бирюзовым капюшоном и глазом", "Костюм Premoli с розовым капюшоном, детали", "Костюм Premoli с бирюзовым капюшоном, детали"]),
 dict(k="batu", n=3, shop="Premium Pet", badge=("Пушистый", "soft"), ok="✓ Размер по спинке",
      name="Пушистый свитер «Batuffolo»", sr="Ferribiella: Džemper Batuffolo",
      price=4956, size="33", dims="для длины спинки 33 см",
      why="Очень пушистый мягкий свитер, «batuffolo» по-итальянски значит «комочек ваты». Размер 33 для спинки 33 см есть только в ярко-розовом цвете (цикламен). На других фото в карусели тот же свитер в других цветах на манекене.",
      facts=[("Бренд", "Ferribiella, Италия"), ("Цвет размера 33", "цикламен (ярко-розовый)")],
      colors=[("цикламен", PP + "dzemperi-za-pse/dzemper-batuffolo-33-ciklama-6471")],
      alts=["Ярко-розовый пушистый свитер Batuffolo", "Свитер Batuffolo на манекене, розовый", "Свитер Batuffolo на манекене, серый"]),
 dict(k="aurora", n=2, shop="Premium Pet", badge=("🌈 Радуга", "soft"), ok="✓ Размер по спинке",
      name="Радужный свитер «Aurora»", sr="Premium Pet: Džemper Aurora",
      price=3619, size="33 cm", dims="размер 33 см",
      why="Мягкий свитер с плавным переходом цветов: розовый, жёлтый, сиреневый (или оттенки синего) и серый ворот. Размер 33 см совпадает со спинкой котика. Обхват груди не указан. Фото на сайте маленькие.",
      facts=[("Цвета размера 33", "радужный розовый, синий")],
      colors=[("радужный розовый", PP + "dzemperi-za-pse/dzemper-aurora-33cm-pink-801804"), ("синий", PP + "dzemperi-za-pse/dzemper-aurora-33cm-plav-801805")],
      alts=["Радужный розово-жёлтый свитер Aurora на манекене", "Синий свитер Aurora на манекене"]),
 dict(k="kiss", n=1, shop="Premium Pet", badge=("💋 Губки", "soft"), ok="✓ Размер по спинке",
      name="Толстовка «Kiss» с губками и бантиком", sr="Ferribiella: Duks Kiss",
      price=5256, size="35", dims="для длины спинки 35 см",
      why="Толстовка в чёрно-белую полоску с красными губками и бантиком. С капюшоном, ткань мягкая и тянется. В наличии только размер 35, для спинки 35 см, это на 2 см длиннее котика.",
      facts=[("Бренд", "Ferribiella, Италия"), ("Цвет", "чёрно-белая полоска")],
      colors=[("полоска, 35", PP + "duks-za-psa/dduks-kiss-35-1315")],
      alts=["Полосатая толстовка с красными губками и бантиком"]),
]

# ---------- Тёплые по меркам (Pet Market) ----------
WARM = [
 dict(k="kenton", n=8, shop="Pet Market", badge=("★ Лучший по меркам", "best"), ok="✓ Подойдёт",
      name="Trixie Kenton, вязаный свитер с косами", sr="Trixie: Džemper za pse Kenton",
      price=1460, size="S, 33 cm", dims="обхват 40 · длина спинки 33 см",
      why="Длина спинки 33 см, ровно как у котика. Обхват 40 см, на 7 см больше груди котика. Лямки вокруг задних лап помогают подтянуть свитер, чтобы он не болтался. Если хочется плотнее, есть размер «XS, 30 cm»: обхват 38 см, спинка 30 см, 1 370 RSD.",
      facts=[("Материал", "синтетическая шерсть (акрил)"), ("Тепло", "магазин пишет: хорошо греет"), ("Как надевать", "без застёжки, лямки вокруг задних лап")],
      colors=[("красный", PM + "trixie-dzemper-za-pse-kenton-red.html"), ("чёрный", PM + "trixie-dzemper-za-pse-kenton-black.html"),
              ("синий", PM + "trixie-dzemper-za-pse-kenton-blue.html"), ("серый", PM + "trixie-dzemper-za-pse-kenton-grey.html"),
              ("серо-коричневый", PM + "trixie-dzemper-za-pse-kenton-taupe.html")],
      alts=["Красный свитер Trixie Kenton на манекене", "Чёрный свитер Kenton", "Синий свитер Kenton", "Серый свитер Kenton", "Серо-коричневый свитер Kenton", "Вязка косами крупным планом", "Высокий ворот", "Лямка вокруг задней лапы"]),
 dict(k="sand", n=4, shop="Pet Market", badge=("Застёжка-липучка", "soft"), ok="✓ Подойдёт",
      name="Trixie Be Nordic Flensburg, толстовка с капюшоном", sr="Trixie: Dukserica za pse sa kapuljačom Be Nordic Sand",
      price=1570, size="XS, 30 cm", dims="шея 32 · обхват 40 · длина спинки 30 см",
      why="Обхват 40 см, запас 7 см к груди котика. Горло 32 см, свободно для шеи 25 см. Спинка 30 см, на 3 см короче, чем у котика. Липучка на животе: толстовку не надо натягивать через голову.",
      facts=[("Материал", "хлопок и полиэстер, мягкая начёсанная изнанка"), ("Тепло", "1 из 4 по шкале Trixie"), ("Как надевать", "липучка на животе, капюшон на кнопке")],
      colors=[("песочный", PM + "trixie-dukserica-za-pse-sa-kapuljacom-be-nordic-sand.html")],
      alts=["Песочная толстовка Flensburg на манекене", "Собака в песочной толстовке на причале", "Надпись и якорь на спине", "Толстовка, вид спереди"]),
]

ALL = CUTE + WARM

def card(it, i):
    k = it["k"]
    slides = "".join(
        f'<button type="button"><img src="img/{k}-{j}.jpg" alt="{E(a)}" loading="{"eager" if i < 2 and j == 1 else "lazy"}" onerror="this.closest(\'button\').remove()"></button>'
        for j, a in enumerate(it["alts"][: it["n"]], 1))
    badges = f'<span class="badge v-ok">{E(it["ok"])}</span><span class="badge {it["badge"][1]}">{E(it["badge"][0])}</span>'
    colors = " · ".join(f'<a href="{u}" target="_blank" rel="noopener">{E(c)}</a>' for c, u in it["colors"])
    facts = "".join(f'<li><span class="k">{E(a)}</span><span>{E(b)}</span></li>' for a, b in it["facts"])
    shop = "petmarket.rs" if it["shop"] == "Pet Market" else "premiumpet.rs"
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
      <li><span class="k">Магазин</span><span>{E(it["shop"])}</span></li>
      {facts}
      <li><span class="k">Ссылки</span><span>{colors}</span></li>
    </ul>
    <a class="btn" href="{it["colors"][0][1]}" target="_blank" rel="noopener">Заказать на {shop} →</a>
  </div>
</article>'''

def table():
    return "".join(
        f'<tr><td><a href="#{it["k"]}">{E(it["name"])}</a></td><td>{E(it["shop"])}</td><td><b>{E(it["size"])}</b></td>'
        f'<td class="dimcell">{E(it["dims"])}</td><td>{usd(it["price"])}<span class="sub">{rsd(it["price"])}</span></td></tr>' for it in ALL)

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
        <li>Смешные и милые: <b>{{NCUTE}}</b></li>
        <li>Тёплые по меркам: <b>{{NWARM}}</b></li>
      </ul>
    </div>
    <figure class="mycat reveal d2">
      <img src="img/my-cat.jpg" alt="Котик в красной шапочке с оленьими рожками" data-lb>
      <figcaption>Для кого подборка</figcaption>
    </figure>
  </div>
</header>

<main>
<section id="how">
  <div class="wrap">
    <h2 class="reveal">Как заказать</h2>
    <div class="how">
      <div class="card reveal d1">
        <span class="num">Premium Pet</span>
        <h3>Смешные и милые вещи</h3>
        <p>Курьер привозит на дом за 1–7 рабочих дней. Заказы после 13:00 обрабатывают на следующий рабочий день. Доставка бесплатна от 3 000 RSD ({{FREE3_USD}}), иначе 250 RSD ({{SHIP250_USD}}). Оплата картой, через e-banking или наличными.</p>
      </div>
      <div class="card reveal d2">
        <span class="num">Pet Market</span>
        <h3>Тёплые вещи по меркам</h3>
        <p>Курьер AKS привозит на дом за 2–4 рабочих дня и звонит перед приездом. Доставка 390 RSD ({{SHIP390_USD}}), от 6 000 RSD ({{FREE6_USD}}) бесплатно. Оплата картой на сайте, по IPS-коду или наличными курьеру.</p>
      </div>
      <div class="card reveal d3">
        <span class="num">Размер</span>
        <h3>Размер = длина спинки</h3>
        <p>Trixie и Ferribiella прямо пишут, что размер — это длина спинки: «S, 33 cm» или «33». У Croci подписано просто «35 cm». Спинка котика 33 см. Обхват груди есть только у вещей из Pet Market.</p>
      </div>
    </div>
  </div>
</section>

<section id="cute">
  <div class="wrap">
    <h2 class="reveal">Смешные и милые <span class="count">{{NCUTE}}</span></h2>
    <p class="muted reveal sub-h">Все из Premium Pet. Формально это одежда для собак: в разделе для кошек одежды нет.</p>
    <div class="grid2">{{CUTE_CARDS}}</div>
  </div>
</section>

<section id="warm">
  <div class="wrap">
    <h2 class="reveal">Тёплые по меркам <span class="count">{{NWARM}}</span></h2>
    <p class="muted reveal sub-h">Из Pet Market. У этих вещей есть обхват груди, поэтому посадку можно проверить точно.</p>
    <div class="grid2">{{WARM_CARDS}}</div>
  </div>
</section>

<section id="compare">
  <div class="wrap">
    <div class="tablehead">
      <h2 class="reveal">Все {{N}} вещей в одной таблице</h2>
      <img class="sticker" src="img/sticker.jpg" alt="Смешной рыжий котик в вязаной шапке и шарфе" title="Фото: Ms angie gray, CC BY-SA 4.0, Wikimedia Commons">
    </div>
    <div class="tablewrap reveal d1">
      <table>
        <thead><tr><th>Вещь</th><th>Магазин</th><th>Размер</th><th>Мерки размера</th><th>Цена</th></tr></thead>
        <tbody>{{TABLE}}</tbody>
      </table>
    </div>
  </div>
</section>
</main>

<footer>
  <div class="wrap">
    <p>Курс: 1 $ = {{RATE}} RSD, средний курс Национального банка Сербии на 02.12.2026 (курсовая листа № 230). Взят из <a href="https://kurs.resenje.org/api/v1/currencies/usd/rates/2026-12-02" target="_blank" rel="noopener">kurs.resenje.org</a>, сверить можно на <a href="https://www.nbs.rs/" target="_blank" rel="noopener">nbs.rs</a>.</p>
    <p>Цены, размеры, наличие, условия доставки и фото взяты с <a href="https://premiumpet.rs/psi/odeca-za-pse" target="_blank" rel="noopener">premiumpet.rs</a> и <a href="https://petmarket.rs/psi/odeca-za-pse/dukserice-i-dzemperi.html" target="_blank" rel="noopener">petmarket.rs</a> 2 декабря 2026 года.</p>
  </div>
</footer>

'''

tpl = open("../odezhda-dlya-kotika/template.html", encoding="utf-8").read()
head = tpl[: tpl.index("<body>")]
tail = tpl[tpl.index('<div class="lb"'):]
head = head.replace("<title>Одежда для котика по меркам</title>", "<title>Одежда для котика: доставка по Белграду</title>")
head = head.replace("</style>", ".srname{margin:-6px 0 0;color:var(--muted);font-size:14px;font-style:italic}\n.how .num{font-size:14px;letter-spacing:.02em;text-transform:uppercase}\n</style>")
page = head + BODY + tail
page = (page.replace("{{CUTE_CARDS}}", "".join(card(it, i) for i, it in enumerate(CUTE)))
            .replace("{{WARM_CARDS}}", "".join(card(it, i) for i, it in enumerate(WARM)))
            .replace("{{TABLE}}", table()).replace("{{N}}", str(len(ALL)))
            .replace("{{NCUTE}}", str(len(CUTE))).replace("{{NWARM}}", str(len(WARM)))
            .replace("{{FREE3_USD}}", usd(3000)).replace("{{SHIP250_USD}}", usd(250))
            .replace("{{SHIP390_USD}}", usd(390)).replace("{{FREE6_USD}}", usd(6000))
            .replace("{{RATE}}", f"{RATE:.4f}".replace(".", ",")))
assert "{{" not in page
open("index.html", "w", encoding="utf-8").write(page)
print("ok", len(page))
