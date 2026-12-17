# -*- coding: utf-8 -*-
"""Builds index.html for the Freshly fruit shop from the product data below."""
import html
import os
import re
from urllib.parse import quote

WA = "201145252692"
WA_DISPLAY = "0114 525 2692"

CATS = {
    "citrus": "حمضيات",
    "tropical": "فواكه استوائية",
    "mixed": "فواكه متنوعة",
    "juice": "عصائر",
    "nuts": "مكسرات",
    "boxes": "البوكسات",
}

# label, price (EGP)
W200 = ("200 جرام", None)
W500 = ("500 جرام", None)

PRODUCTS = [
    dict(
        slug="harnkash",
        name="حرنكش ذهبي طازج",
        blurb="حبات حرنكش طازجة بلونها الذهبي المميز، بتجمع بين الحلاوة واللزعة المنعشة اللي بتخليها أمتع سناك شتوي خفيف ومليان فيتامينات.",
        img="img/harnkash.jpg",
        cat="mixed",
        keywords="حرنكش harankash harankash goldenberry golden berry physalis",
        prices=(96, 240),
    ),
    dict(
        slug="kiwi",
        name="كيوي طازج",
        blurb="شرائح كيوي منتقاة بعناية، طعم منعش يجمع بين الحلاوة واللزعة الخفيفة، مليان فيتامينات وطاقة.",
        img="img/kiwi.jpg",
        cat="tropical",
        keywords="كيوي kiwi kewy",
        prices=(112, 280),
    ),
    dict(
        slug="apple",
        name="تفاح مقرمش",
        blurb="شرائح تفاح طازجة ومقرمشة بطعم مسكّر وموزون، خيار خفيف ومنعش في أي وقت من اليوم.",
        img="img/apple.jpg",
        cat="mixed",
        keywords="تفاح apple tofa7 toffah",
        prices=(96, 240),
    ),
    dict(
        slug="guava",
        name="جوافة طازجة",
        blurb="قطع جوافة بلدي طازجة بطعمها الأصلي وريحتها القوية، متقطعة وجاهزة للاستمتاع بيها.",
        img="img/guava.jpg",
        cat="mixed",
        keywords="جوافة guava gawafa gawava",
        prices=(35, 87.5),
    ),
    dict(
        slug="mandarin",
        name="يوسفي طازج مقشر",
        blurb="فصوص يوسفي مسكّرة وريحتها منعشة، متقشرة وجاهزة للأكل كسناك شتوي خفيف.",
        img="img/citrus.jpg",
        cat="citrus",
        keywords="يوسفي mandarin mandarine tangerine clementine youssef",
        prices=(35, 87.5),
    ),
    dict(
        slug="orange",
        name="برتقال بلدي / سكري مقشر",
        blurb="فصوص برتقال طازجة ومقشرة وجاهزة للأكل، طعم منعش ومليان فيتامين C.",
        img="img/citrus.jpg",
        cat="citrus",
        keywords="برتقال orange borto2an bortoaan burtuqal",
        prices=(35, 87.5),
    ),
    dict(
        slug="avocado",
        name="أفوكادو كريمي طازج",
        blurb="قوام كريمي ناعم وطعم غني ومغذي، مثالي لمحبي الأكل الصحي والسموذي، أو كإضافة مميزة لطبقك.",
        img="img/avocado.jpg",
        cat="tropical",
        keywords="افوكادو أفوكادو avocado avokado",
        prices=(210, 525),
    ),
    dict(
        slug="melon",
        name="كنتالوپ طازج",
        blurb="مكعبات كنتالوپ باردة ومنعشة بطعم مسكّر وخفيف، بترطب وتروي في كل قطمة.",
        img="img/melon.jpg",
        cat="mixed",
        keywords="كنتالوب كنتالوپ cantaloupe cantaloup melon kantalop",
        prices=(35, 87.5),
    ),
    dict(
        slug="mango",
        name="مانجو فاخرة",
        blurb="مكعبات مانجو طبيعية طعمها غني وريحتها تفتح النفس، متقطعة وجاهزة للأكل فوراً بدون مجهود.",
        img="img/mango.jpg",
        cat="tropical",
        keywords="مانجو مانجا mango manga",
        prices=(98, 245),
    ),
    dict(
        slug="golden-sun-box",
        name="بوكس الشمس الذهبية (كنتلوب + مانجو - 800 جرام)",
        blurb="تناغم صيفي لا يُقاوم يجمع بين مكعبات الكنتلوب المسكر وقطع المانجو الفاخرة في بوكس واحد غني ومنعش.",
        img="img/golden-sun-box.jpg",
        cat="mixed",
        keywords="بوكس كنتلوب مانجو شمس ذهبية فواكه fruit box mango cantaloupe gift",
        fixed=("800 جرام", 239),
        square=True,
    ),
    dict(
        slug="ruby-gold-box",
        name="بوكس الياقوت الذهبي (فراوله+ رمان - 800 جرام)",
        blurb="مزيج متوازن بين حلاوة الفراوله وحبات الرمان الأحمر المفرط المنعشة، خفيف ومليء بالفيتامينات.",
        img="img/ruby-gold-box.jpg",
        cat="mixed",
        keywords="بوكس فراولة رمان ياقوت ذهبي فواكه fruit box strawberry pomegranate gift",
        fixed=("800 جرام", 219),
        square=True,
    ),
    dict(
        slug="farha-box",
        name="بوكس الفرحة (كيوي + برتقال - 800 جرام)",
        blurb="تشكيلة مبهجة تجمع بين مكعبات وفصوص البرتقال الطازجة، مثالية للضيافة أو سناك خفيف طوال اليوم.",
        img="img/farha-box.jpg",
        cat="mixed",
        keywords="بوكس فرحة كيوي برتقال فواكه fruit box kiwi orange gift",
        fixed=("800 جرام", 215),
        square=True,
    ),
    dict(
        slug="royal-mood-box",
        name="بوكس المزاج الملكي (مانجو + رمان - 800 جرام)",
        blurb="الخلطة المفضلة لعشاق الطعم القوي؛ قطع المانجو الغنية مع حبات الرمان الطازجة في تجربة طعم لا تُنسى.",
        img="img/royal-mood-box.jpg",
        cat="mixed",
        keywords="بوكس مزاج ملكي مانجو رمان فواكه fruit box mango pomegranate gift",
        fixed=("800 جرام", 269),
        square=True,
    ),
    dict(
        slug="tropical-summer-box",
        name="بوكس الصيف الاستوائي (رمان + مانجو + أناناس + كنتالوب - 800 جرام)",
        blurb="تشكيلة الصيف المتكاملة التي تجمع بين حلاوة الكنتالوب والرمان مع قوام المانجو ونكهة الأناناس الاستوائي المنعش.",
        img="img/tropical-summer-box.jpg",
        cat="mixed",
        keywords="بوكس صيف استوائي رمان مانجو أناناس كنتالوب فواكه fruit box pineapple gift",
        fixed=("800 جرام", 369),
        square=True,
    ),
    dict(
        slug="happiness-box",
        name="بوكس السعادة المشكل (مانجو + فراولة + كيوي + رمان - 800 جرام)",
        blurb="بوكس الهدايا والضيافة المميز، يضم تشكيلة فاخرة من قطع المانجو، شرائح الكيوي، الفراولة، وحبات الرمان الطازجة.",
        img="img/happiness-box.jpg",
        cat="mixed",
        keywords="بوكس سعادة مشكل مانجو فراولة كيوي رمان هدايا فواكه fruit box gift",
        fixed=("800 جرام", 299),
        square=True,
    ),
    dict(
        slug="vip-box",
        name="بوكس VIP المشكل (أناناس + كريز + رمان + خوخ - 800 جرام)",
        blurb="أرقى تشكيلة فواكه مختارة بعناية للمناسبات الخاصة والهدايا، تجمع بين الأناناس، الكريز، الرمان، وشرائح الخوخ الطازجة.",
        img="img/vip-box.jpg",
        cat="mixed",
        keywords="بوكس vip مشكل أناناس كريز رمان خوخ هدايا فواكه fruit box premium gift",
        fixed=("800 جرام", 599),
        square=True,
    ),
    dict(
        slug="wahat-box",
        name="بوكس الواحة (رمان + يوسفي - 800 جرام)",
        blurb="مذاق مصري أصيل ومنعش يجمع بين فصوص اليوسفي المقشرة بعناية وحبات الرمان الأحمر الطازجة.",
        img="img/wahat-box.jpg",
        cat="mixed",
        keywords="بوكس واحة رمان يوسفي فواكه fruit box mandarin pomegranate",
        fixed=("800 جرام", 199),
        square=True,
    ),
    dict(
        slug="owais-box",
        name="بوكس العويس الفاخر (مانجو عويس + جوافه - 800 جرام)",
        blurb="أفخم ثنائي صيفي؛ شرائح مانجو العويس الفاخرة مع مكعبات الجوافه لعشاق الجودة العالية.",
        img="img/owais-box.jpg",
        cat="mixed",
        keywords="بوكس عويس مانجو جوافة فواكه fruit box mango guava premium",
        fixed=("800 جرام", 299),
        square=True,
    ),
    dict(
        slug="juice-lemon-mint",
        name="عصير ليمون بالنعناع",
        blurb="مزيج الانتعاش المثالي من الليمون الطازج مع أوراق النعناع الأخضر الفريش، يروي عطشك ويعدل مزاجك.",
        img="img/juice-lemon.jpg",
        cat="juice",
        keywords="عصير ليمون نعناع juice lemon mint عصائر مشروب",
        price=85,
    ),
    dict(
        slug="juice-mango",
        name="عصير مانجو فريش",
        blurb="مانجو طبيعية 100% بقوام ثقيل وطعم مركز لا يُقاوم لعشاق المانجو الحقيقية.",
        img="img/juice-mango.jpg",
        cat="juice",
        keywords="عصير مانجو juice mango عصائر مشروب",
        price=99,
    ),
    dict(
        slug="juice-guava-milk",
        name="عصير جوافة باللبن",
        blurb="تناغم رائع بين الجوافة الفريش والحليب الطبيعي لقوام كريمي ناعم ومذاق غني ومشبع.",
        img="img/juice-guava.jpg",
        cat="juice",
        keywords="عصير جوافة لبن حليب juice guava milk عصائر مشروب",
        price=119,
    ),
    dict(
        slug="juice-strawberry-milk",
        name="عصير فراولة باللبن",
        blurb="فراولة طازجة ممزوجة بالحليب الطبيعي لتعطيك مذاقاً كريمياً لذيذاً ومغذياً في كل وقت.",
        img="img/juice-strawberry.jpg",
        cat="juice",
        keywords="عصير فراولة لبن حليب juice strawberry milk عصائر مشروب",
        price=129,
    ),
    dict(
        slug="juice-kiwi",
        name="عصير كيوي فريش",
        blurb="حبات الكيوي الطازجة بمذاقها الاستوائي المنعش وفوائدها العالية، محضر فريش لانتعاش فوري.",
        img="img/juice-kiwi.jpg",
        cat="juice",
        keywords="عصير كيوي juice kiwi عصائر مشروب",
        price=195,
    ),
    dict(
        slug="juice-karkade",
        name="عصير كركديه فريش",
        blurb="أوراق الكركديه الأسواني الفاخرة محضرة طازجة بمذاق متوازن بين المزازة الطبيعية والحلاوة المظبوطة، ولون ياقوتي غني يروي العطش وينعش الحواس.",
        img="img/juice-karkade.jpg",
        cat="juice",
        keywords="عصير كركديه كركدية juice karkade hibiscus عصائر مشروب",
        price=85,
    ),
    dict(
        slug="juice-avocado-honey",
        name="عصير أفوكادو بالعسل",
        blurb="أفوكادو طازج بقوام كريمي فاخر محلى بعسل النحل الطبيعي، مشروب الطاقة والرفاهية الأول.",
        img="img/juice-avocado-honey.jpg",
        cat="juice",
        keywords="عصير افوكادو أفوكادو عسل juice avocado honey عصائر مشروب",
        price=285,
    ),
    dict(
        slug="juice-pomegranate",
        name="عصير رمان فريش",
        blurb="حبات الرمان الأحمر الطازجة معصورة بعناية لتمنحك مزيجاً متوازناً بين الحلاوة واللوذعة الخفيفة.",
        img="img/juice-pomegranate.jpg",
        cat="juice",
        keywords="عصير رمان juice pomegranate rumman عصائر مشروب",
        price=120,
    ),
    dict(
        slug="juice-strawberry-mint",
        name="عصير فراولة بالنعناع",
        blurb="فراولة طازجة مع أوراق النعناع الأخضر الفريش، مزيج يجمع بين الطعم الحلو والانتعاش الفوري في كل رشفة.",
        img="img/juice-strawberry-mint.jpg",
        cat="juice",
        keywords="عصير فراولة نعناع juice strawberry mint عصائر مشروب",
        price=119,
    ),
    dict(
        slug="juice-cantaloupe",
        name="عصير كنتالوب فريش",
        blurb="كنتالوب طازج منتقى بعناية ومعصور فريش بقوام ناعم وحلاوة طبيعية خفيفة ومنعشة.",
        img="img/juice-cantaloupe.jpg",
        cat="juice",
        keywords="عصير كنتالوب كنتالوپ juice cantaloupe melon عصائر مشروب",
        price=95,
    ),
    dict(
        slug="juice-sobia",
        name="عصير سوبيا فريش",
        blurb="سوبيا طبيعية بقوام كريمي ناعم ومذاق جوز الهند الغني، محضرة طازجة ومثلجة تروي العطش وتعدّل المزاج.",
        img="img/juice-sobia.jpg",
        cat="juice",
        keywords="عصير سوبيا جوز الهند juice sobia coconut عصائر مشروب",
        price=95,
    ),
    dict(
        slug="juice-plum",
        name="عصير برقوق فريش",
        blurb="برقوق أحمر طازج بمذاقه المميز الذي يجمع بين الحلاوة واللوذعة الطبيعية المنعشة، محضر فريش بدون أي إضافات.",
        img="img/juice-plum.jpg",
        cat="juice",
        keywords="عصير برقوق juice plum عصائر مشروب",
        price=119,
    ),
    dict(
        slug="cashew",
        name="كاجو جامبو محمص",
        blurb="حبات الكاجو الفاخرة كبيرة الحجم، محمصة بعناية لتمنحك قرمشة مثالية ومذاقاً غنياً يذوب في الفم، سناك صحي ولذيذ في كل وقت.",
        img="img/cashew.jpg",
        cat="nuts",
        keywords="كاجو كاجو جامبو cashew cashews nuts مكسرات محمص",
        weights=(("125 جرام", 289), ("250 جرام", 569)),
    ),
    dict(
        slug="pistachio",
        name="فستق فريشلي فاخر",
        blurb="فستق منتقى بعناية بقرمشة مميزة ونكهة أصلية غنية، محمص بدرجة مثالية ليكون رفيقك المفضل مع القهوة أو للضيافة.",
        img="img/pistachio.jpg",
        cat="nuts",
        keywords="فستق pistachio pistachios nuts مكسرات محمص",
        weights=(("125 جرام", 289), ("250 جرام", 569)),
    ),
    dict(
        slug="walnut",
        name="عين جمل فريشلي",
        blurb="عين الجمل الطازجة بقوامها المقرمش ومذاقها الغني بأوميجا 3، مثالية للأكل مباشرة أو للإضافة على الحلويات والسلطات.",
        img="img/walnut.jpg",
        cat="nuts",
        keywords="عين جمل جوز عين الجمل walnut walnuts nuts مكسرات",
        weights=(("125 جرام", 215), ("250 جرام", 419)),
    ),
    dict(
        slug="white-seeds",
        name="لب أبيض فريشلي",
        blurb="حبات اللب الأبيض كبيرة الحجم والممتلئة، محمصة ومملحة بعناية لتمنحك قرمشة مثالية ومذاقاً غنياً لا يُقاوم.",
        img="img/white-seeds.jpg",
        cat="nuts",
        keywords="لب ابيض لب سوري white seeds pumpkin seeds مكسرات محمص مملح",
        weights=(("125 جرام", 135), ("250 جرام", 265)),
    ),
    dict(
        slug="peanuts",
        name="فول سوداني محمص مقشر",
        blurb="حبات الفول السوداني البلدي الفاخرة، محمصة طازجة بقرمشة رائعة ونكهة غنية ومغذية تناسب كل الأوقات.",
        img="img/peanuts.jpg",
        cat="nuts",
        keywords="فول سوداني فول سودانى سوداني peanuts مكسرات محمص مقشر",
        weights=(("125 جرام", 75), ("250 جرام", 145)),
    ),
    dict(
        slug="sunflower-seeds",
        name="لب سوري محمص",
        blurb="حبات اللب السوري الطازجة والمقرمشة، محمصة يومياً لتحتفظ بطعمها الغني وقرمشتها المميزة في كل حبة",
        img="img/sunflower-seeds.jpg",
        cat="nuts",
        keywords="لب سوري لب sunflower seeds مكسرات محمص",
        weights=(("125 جرام", 85), ("250 جرام", 165)),
    ),
    dict(
        slug="royal-box",
        name="بوكس المكسرات الملكي (5 أقسام)",
        blurb="بوكس الضيافة والهدايا الفاخر يضم 5 أصناف منتقاة بعناية ومحمصة بدرجة مثالية (كاجو جامبو، فستق حلبي، لوز أمريكي، عين جمل قلب، وبندق محمص)، قرمشة مثالية وطعم غني يليق بمناسباتك وضيوفك.",
        img="img/royal-box.jpg",
        cat="nuts",
        keywords="بوكس مكسرات ملكي ضيافة هدايا هدية royal box gift nuts",
        weights=(("500 جرام", 949), ("1 كيلو", 1879)),
        square=True,
    ),
    dict(
        slug="snack-box",
        name="بوكس التسالي الفاخر (4 أقسام)",
        blurb="تشكيلة مقرمشة وطازجة تجمع 4 من أفضل أنواع التسالي في بوكس واحد مقسم بعناية (لب أبيض سوبر، لب سوبر، لب سوري محمص، وفول سوداني مقشر)، محمصة يومياً لتكمل سهراتك ولمّة العيلة والأصحاب.",
        img="img/snack-box.jpg",
        cat="nuts",
        keywords="بوكس تسالي مكسرات ضيافة هدايا لب فول سوداني snack box gift",
        weights=(("500 جرام", 355), ("1 كيلو", 695)),
        square=True,
    ),
]

# every gift box also lives in its own «البوكسات» category, on top of its food category
for _p in PRODUCTS:
    if "بوكس" in _p["name"]:
        _p["extra_cats"] = ("boxes",)
        if "بوكسات" not in _p["keywords"]:
            _p["keywords"] = _p["keywords"] + " بوكسات بوكس"


def fmt_price(value):
    if float(value).is_integer():
        return str(int(value))
    return ("%.2f" % value).rstrip("0").rstrip(".")


def img_dims(p):
    """Bottles and the gift boxes are square shots; fruit tubs are 4:3."""
    if p.get("price") or p.get("square") or p.get("fixed"):
        return 'width="1100" height="1100"'
    return 'width="1100" height="825"'


def card_weights(p):
    """The weight options printed on a card, and the price of the smallest one."""
    if p.get("price"):
        return ["زجاجة"], p["price"]
    if p.get("fixed"):
        return [p["fixed"][0]], p["fixed"][1]
    if p.get("weights"):
        return [label for label, _ in p["weights"]], p["weights"][0][1]
    return ["200 جرام", "500 جرام"], p["prices"][0]


def card_info(p):
    """Name, weight options, and the smallest weight's price."""
    name = html.escape(p["name"])
    labels, low = card_weights(p)
    pills = "".join("<span>%s</span>" % html.escape(label) for label in labels)
    unit = ' data-unit="%s"' % fmt_price(p["price"]) if p.get("price") else ""
    return (
        '          <h3 class="tile-name">' + name + '</h3>\n'
        '          <p class="tile-weights">' + pills + '</p>\n'
        '          <p class="tile-price"' + unit + '><b>' + fmt_price(low) + '</b> <span class="tile-cur">ج.م</span></p>'
    )


def qty_box(cls, word="زجاجة", size=""):
    """Count control: minus, the number, plus. `word` is the unit, `size` an optional fixed size."""
    attrs = ' data-word="' + html.escape(word) + '"'
    if size:
        attrs += ' data-size="' + html.escape(size) + '"'
    return (
        '<div class="qty-box ' + cls + '" role="group" aria-label="الكمية"' + attrs + '>\n'
        '            <button type="button" class="qty-btn" data-step="-1" aria-label="قلّل الكمية" aria-disabled="true">&minus;</button>\n'
        '            <span class="qty-num" aria-live="polite">1</span>\n'
        '            <button type="button" class="qty-btn" data-step="1" aria-label="زوّد الكمية">+</button>\n'
        '          </div>'
    )


def card_body(p, actions):
    return (
        '        <div class="tile-body">\n' + card_info(p) + '\n'
        '        </div>\n'
        '        <div class="tile-actions">\n'
        '          ' + actions + '\n'
        '        </div>'
    )


def card(p):
    name = html.escape(p["name"])
    blurb = html.escape(p["blurb"], quote=True)
    href = "p/{0}.html".format(p["slug"])
    if p.get("fixed"):
        actions = '<a class="tile-cta" href="' + href + '">اختار الكمية</a>'
    elif p.get("price"):
        actions = '<a class="tile-cta" href="' + href + '">اختار الكمية</a>'
    else:
        actions = '<a class="tile-cta" href="' + href + '">اختار الوزن</a>'
    return f"""      <div class="card tile" data-name="{name}" data-cat="{p['cat']}" data-cats="{' '.join((p['cat'],) + tuple(p.get('extra_cats', ())))}" data-slug="{p['slug']}" data-keywords="{html.escape(p['keywords'], quote=True)}" data-blurb="{blurb}">
        <a class="tile-link" href="{href}" aria-label="{name}">
        <div class="card-media">
          <img src="{p['img']}" alt="{name}" loading="lazy" {img_dims(p)}>
        </div>
{card_body(p, actions)}
        </a>
      </div>"""


TEMPLATE = """<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>فريشلي | فواكه مقطعة طازة وجاهزة للأكل</title>
<meta name="description" content="فريشلي: فواكه طازة مقطعة وجاهزة للأكل. تختار الوزن، تطلب على واتساب، وتدفع كاش عند الاستلام.">
<meta name="theme-color" content="#22361b">
<meta property="og:type" content="website">
<meta property="og:title" content="فريشلي | ببساطة طبيعي">
<meta property="og:description" content="فواكه مقطعة طازة وجاهزة للأكل. الطلب على واتساب والدفع كاش عند الاستلام.">
<meta property="og:image" content="img/mango.jpg">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%2322361b'/%3E%3Ctext x='32' y='45' font-family='Georgia,serif' font-size='38' font-weight='bold' fill='%23c9a24a' text-anchor='middle'%3EF%3C/text%3E%3C/svg%3E">
<link rel="preload" as="font" type="font/woff2" href="fonts/lobster-latin.woff2" crossorigin>
<link rel="preload" as="font" type="font/woff2" href="fonts/el-messiri-700-arabic.woff2" crossorigin>
<link rel="stylesheet" href="fonts/fonts.css">
<link rel="stylesheet" href="styles.css?v=24">
<script>try{if(sessionStorage.getItem("freshly-splash-v1")==="1"){document.documentElement.className+=" no-splash";}}catch(e){}setTimeout(function(){if(!window.__freshlySplash){var s=document.getElementById("splash");if(s){s.style.display="none";}}},5000);</script>
<style>html:not(.no-splash){background:#22361b}.no-splash .splash{display:none}</style>
<noscript><style>.splash{display:none}</style></noscript>
</head>
<body>

<div class="splash" id="splash" aria-hidden="true">
  <div class="splash-mark" id="splash-mark">
    <span class="splash-word">Freshly</span>
    <span class="splash-tag">ببساطة طبيعي !!</span>
  </div>
</div>

<div class="topbar"><span class="dot" aria-hidden="true"></span><span>الدفع كاش عند الاستلام</span><span class="sep" aria-hidden="true">|</span><span>توصيل مجاني فوق ١٠٠٠ ج.م</span></div>

<header class="site-head" id="top">
  <div class="head-inner">
    <a class="brand" href="#top" aria-label="Freshly، الصفحة الرئيسية">
      <span class="brand-script">Freshly</span>
    </a>
  </div>
</header>

<nav class="tabbar" aria-label="تنقل">
  <a class="tab" data-tab="home" href="#top">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 10.6 12 3.4l9 7.2"/><path d="M5.6 9.4V20.6h12.8V9.4"/></svg>
    <span>الرئيسية</span>
  </a>
  <button type="button" class="tab" data-tab="cats" id="menu-open" aria-controls="drawer" aria-expanded="false">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4h6.4v6.4H4zM13.6 4H20v6.4h-6.4zM4 13.6h6.4V20H4zM13.6 13.6H20V20h-6.4z"/></svg>
    <span>الأقسام</span>
  </button>
  <a class="tab" data-tab="search" id="search-jump" href="#find">
    <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.6-3.6"/></svg>
    <span>بحث</span>
  </a>
  <a class="tab" data-tab="cart" href="cart.html">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 7h12l-1.2 12.1a2 2 0 0 1-2 1.9H9.2a2 2 0 0 1-2-1.9L6 7Z"/><path d="M9 7V5.6a3 3 0 0 1 6 0V7"/></svg>
    <span>السلة</span>
    <span class="tab-count" id="cart-count" hidden>0</span>
  </a>
</nav>

<div class="scrim" id="scrim" hidden></div>
<aside class="drawer" id="drawer" aria-label="قايمة الموقع" aria-hidden="true">
  <div class="drawer-head">
    <span class="brand-script brand-script-sm">Freshly</span>
    <button type="button" class="icon-btn icon-btn-dark" id="menu-close" aria-label="اقفل القايمة">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg>
    </button>
  </div>
  <nav class="drawer-nav">
    <a href="#top" data-close>الرئيسية</a>
    <a href="#products" data-cat-link="all" data-close>كل الفواكه</a>
    <a href="#products" data-cat-link="citrus" data-close>حمضيات</a>
    <a href="#products" data-cat-link="tropical" data-close>فواكه استوائية</a>
    <a href="#products" data-cat-link="mixed" data-close>فواكه متنوعة</a>
    <a href="#products" data-cat-link="juice" data-close>عصائر</a>
    <a href="#products" data-cat-link="nuts" data-close>مكسرات</a>
    <a href="#products" data-cat-link="boxes" data-close>البوكسات</a>
    <a href="#why" data-close>ليه فريشلي</a>
    <a href="#how" data-close>إزاي تطلب</a>
  </nav>
  <a class="drawer-wa" href="https://wa.me/201145252692" target="_blank" rel="noopener">اطلب</a>
  <p class="drawer-note">الدفع كاش عند الاستلام.</p>
</aside>

<main>
  <section class="hero">
    <h1 class="hero-title">فواكه طازة متقطعة وجاهزة للأكل</h1>
    <div class="hero-media hero-logo">
      <span class="hero-wordmark">Freshly</span>
      <span class="hero-tagline">ببساطة طبيعي !!</span>
    </div>
    <p class="hero-note"><span id="hero-count">{n_products}</span> أصناف متاحة دلوقتي</p>
  </section>

  <section class="find" id="find">
    <div class="find-inner">
      <label class="search" for="search">
        <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.6-3.6"/></svg>
        <input id="search" type="search" placeholder="دوّر على صنف: مانجا، بوكس، كيوي…" autocomplete="off">
      </label>
      <div class="filter-chips" role="group" aria-label="فلتر الأقسام">
        <button type="button" class="fchip is-on" data-cat="all" aria-pressed="true">الكل</button>
        <button type="button" class="fchip" data-cat="boxes" aria-pressed="false">البوكسات</button>
        <button type="button" class="fchip" data-cat="citrus" aria-pressed="false">حمضيات</button>
        <button type="button" class="fchip" data-cat="tropical" aria-pressed="false">فواكه استوائية</button>
        <button type="button" class="fchip" data-cat="mixed" aria-pressed="false">فواكه متنوعة</button>
        <button type="button" class="fchip" data-cat="juice" aria-pressed="false">عصائر</button>
        <button type="button" class="fchip" data-cat="nuts" aria-pressed="false">مكسرات</button>
      </div>
    </div>
  </section>

  <section class="products" id="products">
    <div class="section-head">
      <h2>الأصناف</h2>
      <p class="count" id="count">{n_products} أصناف</p>
    </div>
    <div class="grid" id="grid">
{cards}
    </div>
    <div class="empty" id="empty" hidden>
      <p>مفيش فاكهة بالاسم ده دلوقتي.</p>
      <p class="empty-sub">ابعتلنا على واتساب وقولنا عايز إيه، ولو موجودة نجهزهالك.</p>
      <a class="btn btn-primary" href="https://wa.me/201145252692" target="_blank" rel="noopener">كلّمنا على واتساب</a>
    </div>
  </section>

  <section class="why" id="why">
    <h2>ليه فريشلي؟</h2>
    <div class="why-grid">
      <div class="why-item">
        <span class="why-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.5 19 2c1 2 2 4.2 2 8 0 5.5-4.8 10-10 10Z"/><path d="M2 21c0-3 1.9-5.4 5.1-6"/></svg></span>
        <h3>طازة ومقطّعة</h3>
        <p>فواكه بتتقطّع طازة ومتغلّفة في علبة جاهزة للأكل على طول.</p>
      </div>
      <div class="why-item">
        <span class="why-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0L2 12V2h10l8.6 8.6a2 2 0 0 1 0 2.8Z"/><circle cx="7" cy="7" r="1.2"/></svg></span>
        <h3>الوزن والسعر واضح</h3>
        <p>الفواكه ليها وزنين: 200 جرام و500 جرام، والعصائر بزجاجة بسعر واحد. والسعر بيتغير قدامك أول ما تختار.</p>
      </div>
      <div class="why-item">
        <span class="why-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 2 4 5v6c0 5 3.4 8.6 8 11 4.6-2.4 8-6 8-11V5l-8-3Z"/><path d="m8.5 12 2.5 2.5 4.5-5"/></svg></span>
        <h3>من غير حساب ولا دفع أونلاين</h3>
        <p>تطلب على واتساب في دقيقة، وتدفع كاش لما تستلم.</p>
      </div>
    </div>
  </section>

  <section class="how" id="how">
    <h2>إزاي تطلب</h2>
    <ol class="steps">
      <li>
        <span class="step-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 8h12l-1 12H7L6 8Z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg></span>
        <h3>اختار الصنف</h3>
        <p>فاكهة بوزن 200 ولا 500 جرام، عصير بزجاجة، أو بوكس جاهز.</p>
      </li>
      <li>
        <span class="step-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8l9-4 9 4v8l-9 4-9-4V8Z"/><path d="M3 8l9 4 9-4"/><path d="M12 12v8"/></svg></span>
        <h3>اختار الكمية</h3>
        <p>ادخل جوه صفحة الصنف، واختار الوزن أو الحجم، وزوّد الكمية اللي تحبها والسعر بيتغيّر قدامك.</p>
      </li>
      <li>
        <span class="step-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 11.5a8.4 8.4 0 0 1-8.5 8.4 8.9 8.9 0 0 1-3.9-.9L3 21l1.9-5.1a8.4 8.4 0 0 1-1-4A8.5 8.5 0 0 1 12.4 3 8.4 8.4 0 0 1 21 11.5Z"/></svg></span>
        <h3>أكد الطلب</h3>
        <p>دوس «اطلب» من جوه الصفحة، أو ضيف أكتر من صنف للسلة وابعتهم في طلب واحد. الرسالة بتتكتب لوحدها وفيها الأصناف والكمية والسعر، وإحنا بنرد عليك ونأكد.</p>
      </li>
    </ol>
  </section>
</main>

<footer class="site-foot">
  <p class="foot-brand brand-script">Freshly</p>
  <p class="foot-tag">ببساطة طبيعي !!</p>
  <p class="foot-line"><a href="https://wa.me/201145252692" target="_blank" rel="noopener">واتساب</a> &middot; <a href="tel:+201145252692">اتصل بينا</a></p>
  <p class="foot-line foot-small">الطلب على واتساب فقط &middot; الدفع كاش عند الاستلام</p>
  <p class="foot-line foot-small">&copy; 2026 فريشلي</p>
</footer>

<a class="wa-float" href="https://wa.me/201145252692" target="_blank" rel="noopener" aria-label="اطلب">
  <svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16.04 4C9.9 4 4.92 8.98 4.92 15.12c0 1.96.51 3.87 1.49 5.56L4.8 28l7.49-1.97a11.1 11.1 0 0 0 3.75.65h.01c6.14 0 11.12-4.98 11.12-11.12C27.17 8.98 22.18 4 16.04 4Zm0 20.3h-.01a9.2 9.2 0 0 1-3.36-.63l-.24-.09-3.99 1.05 1.07-3.89-.16-.25a9.17 9.17 0 0 1-1.4-4.87c0-5.07 4.12-9.19 9.2-9.19a9.19 9.19 0 0 1 0 18.38Zm5.05-6.88c-.28-.14-1.64-.81-1.9-.9-.25-.09-.44-.14-.62.14-.18.28-.71.9-.87 1.08-.16.18-.32.2-.6.07-.28-.14-1.17-.43-2.23-1.38-.82-.73-1.38-1.64-1.54-1.92-.16-.28-.02-.43.12-.57.13-.13.28-.32.42-.49.14-.16.18-.28.28-.46.09-.18.05-.35-.02-.49-.07-.14-.62-1.5-.85-2.05-.22-.54-.45-.47-.62-.47h-.53c-.18 0-.48.07-.73.35-.25.28-.96.94-.96 2.29 0 1.35.98 2.65 1.12 2.83.14.18 1.93 2.95 4.68 4.13.65.28 1.16.45 1.56.58.66.21 1.25.18 1.72.11.53-.08 1.64-.67 1.87-1.32.23-.65.23-1.2.16-1.32-.07-.11-.25-.18-.53-.32Z"/></svg>
</a>


<script src="app.js?v=15"></script>
</body>
</html>
"""



PRODUCT_MAIN = """<main>
  <nav class="crumbs" aria-label="مسار التصفح">
    <a href="../index.html">الرئيسية</a><span class="sep2" aria-hidden="true">/</span><a href="../index.html#products">{crumb_cat}</a><span class="sep2" aria-hidden="true">/</span><span aria-current="page">{name}</span>
  </nav>

  <section class="product" id="product" data-name="{name}" data-slug="{slug}" data-img="{img}">
    <div class="p-media">
      <img src="../{img}" alt="{name}" {dims}>
    </div>
    <div class="p-info">
      <p class="p-eyebrow"><span class="dot2" aria-hidden="true"></span>{eyebrow}</p>
      <h1 class="p-name">{name}</h1>
      <p class="p-blurb">{blurb}</p>
      <p class="p-price"><b id="p-price">{p200}</b><span> ج.م</span></p>
{options_block}
      <div class="p-actions">
        <a class="p-cta" id="p-cta" href="{cta}" target="_blank" rel="noopener">اطلب</a>
        <button type="button" class="p-add" id="p-add">أضف للسلة</button>
      </div>

      <div class="trust">
        <div>&#10003; {trust1}</div>
        <div>&#10003; توصيل مجاني فوق ١٠٠٠ ج.م</div>
        <div>&#10003; الدفع كاش عند الاستلام</div>
      </div>
    </div>
  </section>

  <section class="related">
    <h2>أصناف تانية</h2>
    <div class="grid">
{related}
    </div>
  </section>
</main>"""


def order_text(p, price):
    return ("أهلاً فريشلي \U0001F44B\n"
            "عايز أطلب: " + p["name"] + " — زجاجة — " + price + " ج.م\n"
            "الدفع كاش عند الاستلام.")


def fixed_order_text(p):
    label, val = p["fixed"]
    return ("أهلاً فريشلي \U0001F44B\n"
            "عايز أطلب: " + p["name"] + " — " + label + " — " + fmt_price(val) + " ج.م\n"
            "الدفع كاش عند الاستلام.")


def product_page(p, base):
    name = html.escape(p["name"])
    blurb = html.escape(p["blurb"])
    single = bool(p.get("price"))
    weights = p.get("weights")
    if single:
        p200 = p500 = fmt_price(p["price"])
        crumb_cat = CATS["juice"]
        eyebrow = "فريشلي سلكت"
        options_block = (
            '<p class="p-note">السعر بيتغيّر مع عدد الزجاجات.</p>\n'
            '      <p class="p-label">الكمية</p>\n'
            '      ' + qty_box("p-qty")
        )
        cta = "https://wa.me/{0}?text={1}".format(WA, quote(order_text(p, p200), safe=""))
        trust1 = "فريش في زجاجة"
    elif p.get("fixed"):
        label, val = p["fixed"]
        p200 = p500 = val
        crumb_cat = CATS.get(p["cat"], "الفواكه")
        eyebrow = "فريشلي سلكت &middot; بوكس جاهز"
        options_block = (
            '<p class="p-note">البوكس ' + html.escape(label) + ' بسعر واحد، والسعر بيتغيّر مع عدد البوكسات.</p>\n'
            '      <p class="p-label">الكمية</p>\n'
            '      ' + qty_box("p-qty", word="بوكس", size=label)
        )
        cta = "https://wa.me/{0}?text={1}".format(WA, quote(fixed_order_text(p), safe=""))
        trust1 = "بوكس " + label
    elif weights:
        p200 = weights[0][1]
        p500 = weights[-1][1]
        crumb_cat = CATS.get(p["cat"], "الفواكه")
        eyebrow = "فريشلي سلكت &middot; محمّص بعناية"
        chips = []
        for i, (label, val) in enumerate(weights):
            chips.append(
                '        <button type="button" class="wchip{on}" data-weight="{label}" data-price="{price}" aria-pressed="{pressed}">{label}<span class="wchip-price">&middot; {price} ج.م</span></button>'.format(
                    on=" is-on" if i == 0 else "", label=html.escape(label), price=fmt_price(val),
                    pressed="true" if i == 0 else "false"))
        options_block = (
            '<p class="p-note">السعر بيتغيّر أول ما تختار العبوة.</p>\n'
            '      <p class="p-label">العبوة</p>\n'
            '      <div class="p-weights" role="group" aria-label="اختار العبوة">\n'
            + "\n".join(chips) +
            '\n      </div>'
        )
        cta = "https://wa.me/" + WA
        unit_word = "بوكس" if "بوكس" in p["name"] else "عبوة"
        trust1 = "{0} {1} و{0} {2}".format(unit_word, weights[0][0], weights[-1][0])
    else:
        p200, p500 = p["prices"]
        p200s, p500s = fmt_price(p200), fmt_price(p500)
        crumb_cat = "الفواكه"
        eyebrow = "فريشلي سلكت &middot; مقطّعة وجاهزة للأكل"
        options_block = (
            '<p class="p-note">السعر بيتغيّر أول ما تختار الوزن.</p>\n'
            '      <p class="p-label">الوزن</p>\n'
            '      <div class="p-weights" role="group" aria-label="اختار الوزن">\n'
            '        <button type="button" class="wchip is-on" data-weight="200 جرام" data-price="' + p200s + '" aria-pressed="true">200 جرام<span class="wchip-price">&middot; ' + p200s + ' ج.م</span></button>\n'
            '        <button type="button" class="wchip" data-weight="500 جرام" data-price="' + p500s + '" aria-pressed="false">500 جرام<span class="wchip-price">&middot; ' + p500s + ' ج.م</span></button>\n'
            '      </div>'
        )
        cta = "https://wa.me/" + WA
        trust1 = "مقطّعة طازة ومتغلّفة في علبة جاهزة"
    related = []
    for other in PRODUCTS:
        if other["slug"] == p["slug"]:
            continue
        related.append(
            '      <a class="card tile" href="{slug}.html">\n'
            '        <div class="card-media"><img src="../{img}" alt="{name}" loading="lazy" {dims}></div>\n'
            '        <div class="tile-body">\n{info}\n        </div>\n'
            '        <div class="tile-actions"><span class="tile-cta">{cta_label}</span></div>\n'
            '      </a>'.format(slug=other["slug"], img=other["img"], name=html.escape(other["name"]), dims=img_dims(other), info=card_info(other),
                                cta_label="اختار الكمية" if (other.get("price") or other.get("fixed")) else "اختار الوزن")
        )
    related = "\n".join(related[:4])

    main_html = PRODUCT_MAIN.format(
        name=name, blurb=blurb, img=p["img"], slug=p["slug"], p200=fmt_price(p200), p500=fmt_price(p500),
        wa=WA, related=related, crumb_cat=crumb_cat, eyebrow=eyebrow,
        options_block=options_block, cta=cta, dims=img_dims(p), trust1=trust1,
    )

    page = re.sub(r"<main>.*?</main>", lambda m: main_html, base, flags=re.S)
    page = page.replace("<title>فريشلي | فواكه مقطعة طازة وجاهزة للأكل</title>",
                        "<title>{0} | فريشلي</title>".format(name))
    desc = blurb or (name + " من فريشلي")
    page = page.replace('<meta name="description" content="فريشلي: فواكه طازة مقطعة وجاهزة للأكل. تختار الوزن، تطلب على واتساب، وتدفع كاش عند الاستلام.">',
                        '<meta name="description" content="{0}">'.format(desc))
    page = page.replace('<meta property="og:title" content="فريشلي | ببساطة طبيعي">',
                        '<meta property="og:title" content="{0} | فريشلي">'.format(name))
    page = page.replace('<meta property="og:image" content="img/mango.jpg">',
                        '<meta property="og:image" content="../{0}">'.format(p["img"]))
    for attr in ('href="styles.css', 'href="fonts/', 'src="app.js', 'href="index.html', 'href="cart.html', 'src="img/', 'href="img/'):
        page = page.replace(attr, attr.replace('"', '"../', 1))
    page = page.replace('href="#', 'href="../index.html#')
    mi = page.find('<div class="modal" id="modal"')
    si = page.find('<script src="../app.js')
    if mi > -1 and si > mi:
        page = page[:mi] + page[si:]
    return page


CART_MAIN = """<main class="cart-main">
  <h1 class="cart-title">السلة</h1>
  <p class="cart-sub" id="cart-empty">السلة فاضية لسه. اختار اللي يعجبك من الأصناف، وكل حاجة تختارها بتتحفظ هنا لوحدها.</p>
  <ul class="cart-lines" id="cart-lines"></ul>
  <div class="cart-foot" id="cart-foot" hidden>
    <div class="cart-total-row"><span>الإجمالي</span><span><b id="cart-total">0</b> ج.م</span></div>
    <a class="p-cta" id="cart-wa" href="https://wa.me/{WA}" target="_blank" rel="noopener">اطلب</a>
  </div>
  <p class="cart-note">الدفع كاش عند الاستلام &middot; التوصيل بيتأكد معاك في الشات.</p>
  <a class="cart-back" id="cart-back" href="index.html#products">كمّل تسوق من الأصناف</a>
</main>"""


def cart_page(base):
    """The cart page: same shell as the home page, with the cart as its main."""
    page = re.sub(r"<main>.*?</main>", lambda m: CART_MAIN.format(WA=WA), base, flags=re.S)
    page = page.replace("<title>فريشلي | فواكه مقطعة طازة وجاهزة للأكل</title>", "<title>السلة | فريشلي</title>")
    page = page.replace('<meta name="description" content="فريشلي: فواكه طازة مقطعة وجاهزة للأكل. تختار الوزن، تطلب على واتساب، وتدفع كاش عند الاستلام.">',
                        '<meta name="description" content="سلة فريشلي: راجع أصنافك والكميات، وابعت الطلب كله على واتساب مرة واحدة.">')
    page = page.replace('href="#', 'href="index.html#')
    mi = page.find('<div class="modal" id="modal"')
    si = page.find('<script src="app.js')
    if mi > -1 and si > mi:
        page = page[:mi] + page[si:]
    return page


IMG_V = "12"


def bump_img(s):
    """Append a cache-busting version to every local photo reference."""
    return re.sub(r'img/([A-Za-z0-9_\-]+\.jpg)(?!\?)', r'img/\1?v=' + IMG_V, s)


def mark_tab(html_text, tab):
    """Highlight the bottom-bar tab for the page being written."""
    return html_text.replace('class="tab" data-tab="%s"' % tab, 'class="tab is-on" data-tab="%s"' % tab)


def main():
    cards = "\n".join(card(p) for p in PRODUCTS)
    out = (TEMPLATE.replace("{cards}", cards)
           .replace("{WA_DISPLAY}", WA_DISPLAY)
           .replace("{WA}", WA)
           .replace("{n_products}", str(len(PRODUCTS))))
    out = bump_img(out)
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(mark_tab(out, "home"))
    os.makedirs("p", exist_ok=True)
    for p in PRODUCTS:
        page = bump_img(product_page(p, out))
        with open(os.path.join("p", p["slug"] + ".html"), "w", encoding="utf-8") as f:
            f.write(page)
    with open("cart.html", "w", encoding="utf-8") as f:
        f.write(mark_tab(cart_page(out), "cart"))
    print("wrote index.html", len(out), "bytes;", len(PRODUCTS), "products +", len(PRODUCTS), "product pages")


if __name__ == "__main__":
    main()
