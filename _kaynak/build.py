# -*- coding: utf-8 -*-
"""Baytak Oto Kurtarma — statik site üretici. Çalıştır: python -I _kaynak/build.py"""
import html, json, os, shutil, sys
from pathlib import Path
from urllib.parse import quote

KAYNAK = Path(__file__).resolve().parent
KOK = KAYNAK.parent
sys.path.insert(0, str(KAYNAK))
from veri import FIRMA, HIZMETLER, ILCELER  # noqa: E402
from metin import HIZMET_METIN, ANA_SSS  # noqa: E402

from PIL import Image, ImageOps  # noqa: E402

E = html.escape
ALAN = FIRMA["alan"].rstrip("/")
TEL = FIRMA["tel"]
TELG = FIRMA["tel_goster"]
WA_MESAJ = "Merhaba, çekici / oto kurtarma hizmeti için yazıyorum."
WA = f"https://wa.me/{FIRMA['wa']}?text={quote(WA_MESAJ)}"
KORU = {"_kaynak", ".git", ".gitignore", "README.md"}

GENISLIK = (480, 800, 1400)
ALT = {
    1: "Çekici kasasında taşınan panelvan araç",
    4: "Kayar kasalı çekici yolda",
    5: "Çekiciye yüklenmiş hafif ticari araç",
    6: "Çekici kasasında taşınan BMW otomobil",
    7: "Çekici ile kamyonet taşıma",
    8: "Çekiciye yüklenmiş otomobil",
    9: "Çekici kasasında minibüs taşıma",
    10: "Baytak Oto Kurtarma kayar kasalı çekici",
    11: "Çekici ile otomobil taşıma",
    12: "Rampadan çekiciye yüklenen siyah otomobil",
    13: "Çekici üzerinde taşınan otomobil",
}
GALERI = [7, 12, 6, 9, 1, 13, 5, 8, 11, 4, 10]
BOYUT = {}


# ---------------------------------------------------------------- görseller
def gorselleri_hazirla():
    ham = sorted((KAYNAK / "ham").glob("*.jp*g"))
    hedef = KOK / "img"
    hedef.mkdir(exist_ok=True)
    for i, yol in enumerate(ham, 1):
        if i not in ALT:
            continue
        ad = f"is-{i:02d}"
        im = ImageOps.exif_transpose(Image.open(yol)).convert("RGB")
        BOYUT[ad] = im.size
        for g in GENISLIK:
            cikti = hedef / f"{ad}-{g}.webp"
            if cikti.exists():
                continue
            k = im if im.width <= g else im.resize((g, round(im.height * g / im.width)), Image.LANCZOS)
            k.save(cikti, "WEBP", quality=78, method=6)
        if i == 7:
            og = hedef / "paylasim.jpg"
            if not og.exists():
                o = ImageOps.fit(im, (1200, 630), Image.LANCZOS)
                o.save(og, "JPEG", quality=82, optimize=True)


def resim(ad, alt, sizes="(max-width: 800px) 100vw, 50vw", sinif="", oncelik=False):
    w, h = BOYUT.get(ad, (1200, 900))
    gorulen, parca = set(), []
    for g in GENISLIK:
        if min(g, w) not in gorulen:
            gorulen.add(min(g, w)); parca.append(f"/img/{ad}-{g}.webp {min(g, w)}w")
    srcset = ", ".join(parca)
    yuk = 'fetchpriority="high"' if oncelik else 'loading="lazy"'
    sc = f' class="{sinif}"' if sinif else ""
    return (f'<img{sc} src="/img/{ad}-800.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{E(alt)}" {yuk} decoding="async">')


# ---------------------------------------------------------------- parçalar
IKON_TEL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1l-2.3 2.2z"/></svg>'
IKON_WA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2c0 1.3.9 2.5 1 2.7.1.2 1.9 2.9 4.6 4 1.7.7 2.4.8 3.2.7.5-.1 1.5-.6 1.8-1.2.2-.6.2-1.1.1-1.2l-.5-.3z"/></svg>'
IKON_CEKICI = '<svg viewBox="0 0 64 40" aria-hidden="true"><path d="M2 28V14h14l6 8h6V10h4l10 18h18v4H2zM20 14l-3-4H6" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round"/><circle cx="14" cy="33" r="5"/><circle cx="50" cy="33" r="5"/></svg>'


def butonlar(ek=""):
    return (f'<div class="bk-cta {ek}"><a class="bk-btn bk-btn--ara" href="tel:{TEL}">{IKON_TEL}<span>Hemen Ara: {TELG}</span></a>'
            f'<a class="bk-btn bk-btn--wa" href="{WA}" target="_blank" rel="noopener">{IKON_WA}<span>WhatsApp\'tan Konum Gönder</span></a></div>')


MENU = [("/", "Ana Sayfa"), ("/hizmetler/", "Hizmetler"), ("/hizmet-bolgeleri/", "Hizmet Bölgeleri"),
        ("/galeri/", "Galeri"), ("/hakkimizda/", "Hakkımızda"), ("/iletisim/", "İletişim")]


def ust(aktif):
    ac = ' aria-current="page"'
    m = "".join(f'<a href="{u}"{ac if u == aktif else ""}>{a}</a>' for u, a in MENU)
    return f'''<div class="bk-ust-serit"><div class="bk-kap">7/24 Gaziantep oto kurtarma ve çekici · Şehir içi ve şehirler arası transfer</div></div>
<header class="bk-header"><div class="bk-kap bk-header-ic">
<a class="bk-logo" href="/" aria-label="{E(FIRMA['ad'])} ana sayfa"><img src="/logo.png" width="440" height="100" alt="Baytak Oto Kurtarma · Yol Yardım logosu"></a>
<button class="bk-menu-ac" aria-label="Menüyü aç" aria-expanded="false" aria-controls="bk-nav"><span></span><span></span><span></span></button>
<nav id="bk-nav" class="bk-nav">{m}</nav>
<a class="bk-header-tel" href="tel:{TEL}">{IKON_TEL}<span>{TELG}</span></a>
</div></header>'''


def alt():
    hz = "".join(f'<li><a href="/{s}/">{E(a)}</a></li>' for s, a, *_ in HIZMETLER)
    il = "".join(f'<li><a href="/{s}-oto-kurtarma/">{E(a)} Oto Çekici</a></li>' for s, a, *_ in ILCELER)
    return f'''<footer class="bk-footer"><div class="bk-kap bk-footer-grid">
<div><a class="bk-logo bk-logo--alt" href="/"><img src="/logo.png" width="440" height="100" alt="Baytak Oto Kurtarma · Yol Yardım logosu"></a>
<p>Gaziantep ve ilçelerinde 7/24 oto kurtarma, çekici, yol yardım ve şehirler arası araç transferi.</p>
<p class="bk-footer-tel"><a href="tel:{TEL}">{TELG}</a></p><p>Yetkili: {E(FIRMA['yetkili'])}</p><p>{E(ADRES_TAM)}</p></div>
<div><h2>Hizmetler</h2><ul>{hz}</ul></div>
<div><h2>İlçeler</h2><ul>{il}</ul></div>
</div><div class="bk-kap bk-footer-alt">© {FIRMA['ad']} · Gaziantep · <a href="/iletisim/">İletişim</a> · <a href="/gizlilik/">Gizlilik ve Çerezler</a></div></footer>
<div class="bk-sabit"><a class="bk-sabit-ara" href="tel:{TEL}">{IKON_TEL}<span>Ara</span></a><a class="bk-sabit-wa" href="{WA}" target="_blank" rel="noopener">{IKON_WA}<span>WhatsApp</span></a></div>'''


def gtag_blok():
    ids = [i for i in FIRMA.get("gtag_ids", []) if i]
    if not ids:
        return ""
    aw = FIRMA.get("aw", "")
    lbl_tel, lbl_wa = FIRMA.get("aw_tel", ""), FIRMA.get("aw_wa", "")
    conf = "".join(f"gtag('config','{i}');" for i in ids)
    donusum = ""
    if aw and (lbl_tel or lbl_wa):
        donusum = (f"document.addEventListener('click',function(e){{var a=e.target.closest('a');if(!a)return;var h=a.getAttribute('href')||'';"
                   f"var l=h.indexOf('tel:')===0?'{lbl_tel}':(h.indexOf('wa.me/')>-1?'{lbl_wa}':'');"
                   f"if(l)gtag('event','conversion',{{send_to:'{aw}/'+l,value:1,currency:'TRY'}});}});")
    return (f'<script async src="https://www.googletagmanager.com/gtag/js?id={ids[0]}"></script>'
            f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());{conf}{donusum}</script>")


ISLETME_ID = f"{ALAN}/#isletme"
ADRES_TAM = f"{FIRMA['adres']} {FIRMA['ilce']}/Gaziantep"
HARITA = "https://www.google.com/maps/search/?api=1&query=" + __import__("urllib.parse").parse.quote(ADRES_TAM)


def isletme_schema():
    return {
        "@type": ["AutomotiveBusiness", "EmergencyService"], "@id": ISLETME_ID,
        "name": FIRMA["uzun"], "alternateName": FIRMA["ad"], "url": ALAN + "/", "telephone": TEL,
        "image": f"{ALAN}/img/paylasim.jpg", "founder": {"@type": "Person", "name": FIRMA["yetkili"]},
        "address": {"@type": "PostalAddress", "streetAddress": FIRMA["adres"], "addressLocality": FIRMA["ilce"], "addressRegion": "Gaziantep", "addressCountry": "TR"},
        "areaServed": [{"@type": "City", "name": "Gaziantep"}] + [{"@type": "AdministrativeArea", "name": f"{a}, Gaziantep"} for _, a, *_ in ILCELER],
        "openingHoursSpecification": {"@type": "OpeningHoursSpecification",
                                       "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
                                       "opens": "00:00", "closes": "23:59"},
        "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": a, "url": f"{ALAN}/{s}/"}} for s, a, *_ in HIZMETLER],
    }


def sss_html(sss):
    return "".join(f'<details class="bk-sss"><summary>{E(s)}</summary><p>{E(c)}</p></details>' for s, c in sss)


def sss_schema(sss):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": s, "acceptedAnswer": {"@type": "Answer", "text": c}} for s, c in sss]}


def kirinti(yol):
    lis = "".join((f'<li><a href="{u}">{E(a)}</a></li>' if u else f'<li aria-current="page">{E(a)}</li>') for a, u in yol)
    return f'<nav class="bk-kirinti" aria-label="Sayfa yolu"><ol class="bk-kap">{lis}</ol></nav>'


def kirinti_schema(yol, url):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": a, "item": ALAN + (u or url)} for i, (a, u) in enumerate(yol, 1)]}


SAYFALAR = []


def sablon(yol_url, title, desc, govde, aktif="", schema=None, og_img="/img/paylasim.jpg", noindex=False):
    graf = [isletme_schema()] + (schema or [])
    ld = json.dumps({"@context": "https://schema.org", "@graph": graf}, ensure_ascii=False, separators=(",", ":"))
    robots = '<meta name="robots" content="noindex">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">'
    sayfa = f'''<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">{robots}
<link rel="canonical" href="{ALAN}{yol_url}"><meta name="theme-color" content="#1b1d21">
<meta property="og:type" content="website"><meta property="og:locale" content="tr_TR"><meta property="og:site_name" content="{E(FIRMA['ad'])}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{ALAN}{yol_url}">
<meta property="og:image" content="{ALAN}{og_img}"><meta name="twitter:card" content="summary_large_image">
<meta name="geo.region" content="TR-27"><meta name="geo.placename" content="Gaziantep">
<link rel="icon" href="/favicon.png" sizes="48x48" type="image/png"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="stylesheet" href="/stil.css?v={SURUM}">
<script type="application/ld+json">{ld}</script>{gtag_blok()}
<script src="https://anticlick.com.tr/anticlick.js" data-key="cf_live_48d9e646d0151e1a3f56fc6d3511a37029a5" data-campaign="yaz-kampanyasi" data-protect-forms="true" data-protect-gtag="true" data-honeypot="false" data-ga4-event="true" async></script>
</head><body>
<a class="bk-atla" href="#icerik">İçeriğe geç</a>
{ust(aktif)}
<main id="icerik">{govde}</main>
{alt()}
<script src="/site.js?v={SURUM}" defer></script>
</body></html>'''
    hedef = KOK / yol_url.strip("/") / "index.html" if yol_url.endswith("/") else KOK / yol_url.lstrip("/")
    hedef.parent.mkdir(parents=True, exist_ok=True)
    hedef.write_text(sayfa, encoding="utf-8")
    if not noindex:
        SAYFALAR.append(yol_url)


SURUM = "2"


# ---------------------------------------------------------------- bloklar
def hizmet_kartlari(baslik="Hizmetlerimiz", alt_metin="", ilce="", haric=None):
    on = f"{ilce} " if ilce else ""
    k = "".join(f'''<a class="bk-kart" href="/{s}/">{resim(f, on + a, "(max-width: 700px) 100vw, 33vw")}<div><h3>{E(on + a)}</h3><p>{E(m)}</p><span class="bk-ok">Detaylı bilgi →</span></div></a>'''
                for s, a, f, m in HIZMETLER if s != haric)
    am = f"<p class=\"bk-bolum-alt\">{E(alt_metin)}</p>" if alt_metin else ""
    return f'<section class="bk-bolum"><div class="bk-kap"><h2>{E(baslik)}</h2>{am}<div class="bk-kartlar">{k}</div></div></section>'


def ilce_izgara(haric=None, baslik="Gaziantep'in tüm ilçelerindeyiz"):
    k = "".join(f'<a href="/{s}-oto-kurtarma/"><b>{E(a)} Oto Çekici</b><small>{E(y)}</small></a>' for s, a, b, y, *_ in ILCELER if s != haric)
    return f'<section class="bk-bolum bk-bolum--koyu"><div class="bk-kap"><h2>{E(baslik)}</h2><div class="bk-ilceler">{k}</div></div></section>'


ADIMLAR = [
    ("Arayın ya da yazın", f"{TELG} numarasını arayın veya WhatsApp'tan yazın. Aracınızın durumunu ve nereye gideceğini kısaca anlatın."),
    ("Konumunuzu paylaşın", "WhatsApp'tan konum gönderin ya da yakınınızdaki bir yer adını söyleyin; çekici size doğru yoldan ulaşsın."),
    ("Aracınızı yükleyelim", "Aracınızı kayar kasalı çekiciye dikkatle yükleyip tekerlek bağlarıyla sabitliyoruz."),
    ("İstediğiniz adrese teslim", "Servis, sanayi, galeri, ev ya da başka bir şehir; aracınızı istediğiniz adrese teslim ediyoruz."),
]


def adimlar_blok(baslik="Nasıl çalışıyoruz?"):
    k = "".join(f'<li><span>{i}</span><h3>{E(a)}</h3><p>{E(m)}</p></li>' for i, (a, m) in enumerate(ADIMLAR, 1))
    return f'<section class="bk-bolum"><div class="bk-kap"><h2>{E(baslik)}</h2><ol class="bk-adimlar">{k}</ol></div></section>'


def galeri_blok(adet=6, baslik="Çekicimizden kareler"):
    k = "".join(f'<figure>{resim(f"is-{n:02d}", ALT[n], "(max-width: 700px) 50vw, 33vw")}</figure>' for n in GALERI[:adet])
    return (f'<section class="bk-bolum"><div class="bk-kap"><h2>{E(baslik)}</h2><div class="bk-galeri">{k}</div>'
            f'<p class="bk-orta"><a class="bk-link" href="/galeri/">Tüm fotoğraflar →</a></p></div></section>')


def cta_blok(baslik="Yolda mı kaldınız? Hemen arayın.", metin="7 gün 24 saat çağrı alıyoruz. Konumunuzu WhatsApp'tan gönderin, çekicimiz yola çıksın."):
    return f'<section class="bk-cta-bant"><div class="bk-kap"><h2>{E(baslik)}</h2><p>{E(metin)}</p>{butonlar("bk-cta--orta")}</div></section>'


def guven_seridi():
    k = [("7/24 açık", "Gece, hafta sonu ve tatil günleri dahil"),
         ("Fiyat baştan", "Telefonda konuşulur, sürpriz ek ücret yok"),
         ("Yetkili", FIRMA["yetkili"]),
         ("Adres", ADRES_TAM)]
    li = "".join(f"<li><b>{E(a)}</b><span>{E(b)}</span></li>" for a, b in k)
    return f'<section class="bk-guven" aria-label="Neden Baytak"><ul class="bk-kap">{li}</ul></section>'


UCGEN = ('<div class="bk-ucgen" aria-hidden="true"><svg viewBox="0 0 120 106"><path class="bk-ucgen-dis" d="M60 6 114 100H6z"/>'
         '<path class="bk-ucgen-ic" d="M60 30 92 86H28z"/></svg></div>')


ROZET = ["7/24 çağrı", "Kayar kasalı çekici", "Şehir içi & şehirler arası"]


def sayfa_bas(h1, giris, foto=None, alt_yazi="", kucuk="", rozet=None):
    f = f'<div class="bk-sb-foto">{UCGEN}{resim(foto, alt_yazi, "(max-width: 900px) 100vw, 45vw", oncelik=True)}</div>' if foto else UCGEN
    k = f'<p class="bk-ust-etiket">{E(kucuk)}</p>' if kucuk else ""
    return f'''<section class="bk-sb{' bk-sb--foto' if foto else ''}"><div class="bk-kap bk-sb-ic"><div>{k}<h1>{E(h1)}</h1><p class="bk-sb-giris">{E(giris)}</p>{butonlar()}
<ul class="bk-rozet">{"".join(f"<li>{E(r)}</li>" for r in (rozet or ROZET))}</ul></div>{f}</div></section>'''


# ---------------------------------------------------------------- sayfalar
def ana_sayfa():
    giris_metin = [
        ("Gaziantep'te 7/24 oto kurtarma ve çekici", [
            "Baytak Oto Kurtarma Yol Yardım olarak Gaziantep'in merkez ilçeleri Şahinbey ve Şehitkamil başta olmak üzere tüm ilçelerde arızalı, kazalı ya da yolda kalan araçlar için çekici hizmeti veriyoruz. Gece ya da gündüz, hafta içi ya da hafta sonu fark etmeksizin bir telefonla ulaşabileceğiniz bir çekici hizmeti sunmayı amaçlıyoruz.",
            "Aracınız çalışmıyorsa, kaza sonrası yürümüyorsa ya da yolda güvenle süremeyeceğiniz bir arıza yaşıyorsanız aracı zorlamayın. Bizi arayın, aracın bulunduğu yeri ve gitmesi gereken adresi söyleyin; aracınızı kayar kasalı çekicimize yükleyip servise, sanayiye, galeriye ya da evinize götürelim.",
        ]),
        ("Şehir içi ve şehirler arası araç transferi", [
            "Yalnızca şehir içinde değil, Gaziantep'ten başka illere ve başka illerden Gaziantep'e de araç taşıyoruz. Başka bir şehirden aldığınız aracı getirmek, taşınırken aracınızı götürmek ya da uzun yolda arızalanan aracınızı güvendiğiniz servise ulaştırmak için şehirler arası transfer hizmetimizden yararlanabilirsiniz. Fiyatı ve yola çıkış zamanını önceden konuşarak transferi birlikte planlıyoruz.",
        ]),
        ("Hangi araçları taşıyoruz?", [
            "Binek otomobiller, SUV'lar, panelvan ve kamyonet gibi hafif ticari araçlar ile minibüsler çekicimizle taşıdığımız araçlar arasında. Sayfadaki fotoğraflar kendi çekicimizle yaptığımız taşımalardan. Aracınızın ölçüsü ya da ağırlığı konusunda emin değilseniz marka ve modelini söylemeniz yeterli; taşımaya uygun olup olmadığını baştan söylüyoruz.",
        ]),
    ]
    metin = "".join(f"<h2>{E(b)}</h2>" + "".join(f"<p>{E(p)}</p>" for p in ps) for b, ps in giris_metin)
    govde = (sayfa_bas("Gaziantep Oto Kurtarma ve Çekici 7/24",
                       "Yolda mı kaldınız? Arızalı ya da kazalı aracınızı bulunduğu yerden alıp istediğiniz adrese taşıyoruz. Şehir içi ve şehirler arası transfer için tek numara.",
                       "is-07", ALT[7], "Baytak Oto Kurtarma Yol Yardım")
             + hizmet_kartlari("Hizmetlerimiz", "Arıza, kaza ya da transfer; aracınız için doğru çekici hizmeti.")
             + f'<section class="bk-bolum bk-bolum--acik"><div class="bk-kap bk-metin">{metin}</div></section>'
             + adimlar_blok()
             + ilce_izgara()
             + galeri_blok()
             + f'<section class="bk-bolum"><div class="bk-kap bk-metin"><h2>Sık sorulan sorular</h2>{sss_html(ANA_SSS)}</div></section>'
             + cta_blok())
    sablon("/", "Gaziantep Oto Kurtarma ve Çekici 7/24 | Baytak Oto Kurtarma",
           "Gaziantep oto kurtarma ve çekici: Şahinbey, Şehitkamil ve tüm ilçelerde 7/24 yol yardım, kazalı araç çekme, şehirler arası araç transferi. 0554 534 90 85",
           govde, "/", [sss_schema(ANA_SSS), {"@type": "WebSite", "url": ALAN + "/", "name": FIRMA["ad"], "inLanguage": "tr"}])


def hizmetler_sayfasi():
    yol = [("Ana Sayfa", "/"), ("Hizmetler", None)]
    metin = ('<p>Baytak Oto Kurtarma olarak Gaziantep ve ilçelerinde arızalı, kazalı ya da yolda kalan araçlar için çekici ve yol yardım hizmeti veriyoruz. '
             'Aşağıdaki hizmetlerin her birinin sayfasında nasıl çalıştığımızı, hangi durumlarda bizi aramanız gerektiğini ve sık sorulan soruların cevaplarını bulabilirsiniz.</p>'
             '<p>Hangi hizmete ihtiyacınız olduğundan emin değilseniz sorun değil: arayın, durumu anlatın, birlikte karar verelim.</p>')
    govde = (kirinti(yol) + sayfa_bas("Oto Kurtarma ve Çekici Hizmetlerimiz", "Gaziantep'te 7/24 oto kurtarma, çekici, yol yardım, kazalı araç çekme ve şehirler arası araç transferi.")
             + f'<section class="bk-bolum"><div class="bk-kap bk-metin">{metin}</div></section>' + hizmet_kartlari("Tüm hizmetler") + adimlar_blok() + cta_blok())
    sablon("/hizmetler/", "Oto Kurtarma ve Çekici Hizmetleri | Baytak Oto Kurtarma Gaziantep",
           "Gaziantep'te oto kurtarma, çekici hizmeti, yol yardım, kazalı araç çekme, ticari araç taşıma ve şehirler arası araç transferi. 7/24: 0554 534 90 85",
           govde, "/hizmetler/", [kirinti_schema(yol, "/hizmetler/")])


ORTAK_HIZMET = [
    ("Gaziantep'in tüm ilçelerinde", "Şahinbey ve Şehitkamil başta olmak üzere Oğuzeli, Nizip, İslahiye, Nurdağı, Araban, Yavuzeli ve Karkamış'ta da hizmet veriyoruz. Aracınızın bulunduğu ilçeyi ve mümkünse konumunu paylaşın; çekici size doğru güzergâhtan ulaşsın. Merkeze uzak ilçelerde aracın durumunu ve varış adresini çağrı sırasında netleştirerek yola çıkıyoruz."),
    ("Fiyatı baştan konuşuyoruz", "Ücret; aracın bulunduğu yer ile gideceği adres arasındaki mesafeye, aracın tipine ve durumuna göre değişir. Telefonda ya da WhatsApp'ta bu bilgileri aldıktan sonra fiyatı size baştan söylüyoruz; sürpriz bir ek ücretle karşılaşmamanız için taşımadan önce her şeyi netleştiriyoruz."),
]


def hizmet_sayfasi(s, ad, foto, kart):
    m = HIZMET_METIN[s]
    url = f"/{s}/"
    yol = [("Ana Sayfa", "/"), ("Hizmetler", "/hizmetler/"), (ad, None)]
    bol = "".join(f"<h2>{E(b)}</h2><p>{E(p)}</p>" for b, p in m["bolumler"] + ORTAK_HIZMET)
    govde = (kirinti(yol) + sayfa_bas(m["h1"], m["giris"], foto, ALT[int(foto[3:])], "Baytak Oto Kurtarma · Gaziantep 7/24")
             + guven_seridi()
             + f'<section class="bk-bolum bk-bolum--acik"><div class="bk-kap bk-metin">{bol}</div></section>'
             + adimlar_blok()
             + galeri_blok(6)
             + f'<section class="bk-bolum"><div class="bk-kap bk-metin"><h2>Sık sorulan sorular</h2>{sss_html(m["sss"])}</div></section>'
             + ilce_izgara(None, f"{ad}: Gaziantep'in tüm ilçelerinde")
             + hizmet_kartlari("Diğer hizmetlerimiz", haric=s)
             + cta_blok())
    sch = [kirinti_schema(yol, url), sss_schema(m["sss"]),
           {"@type": "Service", "name": m["h1"], "serviceType": ad, "provider": {"@id": ISLETME_ID}, "areaServed": {"@type": "City", "name": "Gaziantep"}, "url": ALAN + url}]
    sablon(url, m["title"], m["desc"], govde, "/hizmetler/", sch, og_img=f"/img/{foto}-1400.webp")


def ilce_sayfasi(s, ad, bulunma, yon, mahalle, paragraf):
    url = f"/{s}-oto-kurtarma/"
    yol = [("Ana Sayfa", "/"), ("Hizmet Bölgeleri", "/hizmet-bolgeleri/"), (f"{ad} Oto Çekici", None)]
    ayr = bulunma + "n"  # Nizip'te -> Nizip'ten, Oğuzeli'nde -> Oğuzeli'nden
    sira = [i[0] for i in ILCELER].index(s)
    foto = GALERI[sira % len(GALERI)]
    mah = ""
    if mahalle:
        mah = (f"<p>{E(ad)}'in tüm mahallelerine gidiyoruz: {E(', '.join(mahalle[:-1]))} ve {E(mahalle[-1])} gibi mahallelerde yolda kalan, "
               f"otoparkta çalışmayan ya da servise götürülmesi gereken aracınız için arayabilirsiniz.</p>")
    sss = [
        (f"{ad} oto çekici numarası nedir?", f"{ad} ve çevresi için 7/24 çekici numaramız {TELG}. Arayabilir ya da aynı numaraya WhatsApp'tan konum gönderebilirsiniz."),
        (f"{bulunma} gece de çekici geliyor mu?", f"Evet. {ad} ve çevresinde 7 gün 24 saat çağrı alıyoruz; gece, hafta sonu ve tatil günleri dahil."),
        (f"{bulunma} oto kurtarma ücreti ne kadar?", "Ücret; aracın bulunduğu yer, gideceği adres ve aracın tipine göre değişir. Bilgileri aldıktan sonra fiyatı telefonda baştan söylüyoruz."),
        (f"{ayr} Gaziantep merkeze araç taşıyor musunuz?", f"Evet. Aracınızı {ayr} Şahinbey ve Şehitkamil'deki servislere, sanayiye ya da istediğiniz adrese taşıyoruz."),
        (f"{ayr} başka bir ile araç transferi yapıyor musunuz?", "Evet. Şehirler arası araç transferi için adresleri ve aracın durumunu iletin; tarih ve fiyatı birlikte planlayalım."),
        ("Hangi araçları çekiyorsunuz?", "Binek otomobil, SUV, panelvan, kamyonet gibi hafif ticari araçlar ve minibüsleri kayar kasalı çekicimizle taşıyoruz."),
    ]
    metin = f'''<h2>{E(bulunma)} oto çekici ve oto kurtarma</h2>
<p>{E(ad)} ve çevresinde yolda kalan, arızalanan ya da kaza yapan araçlar için 7/24 oto çekici, oto kurtarma ve yol yardım hizmeti veriyoruz. {E(ad)}, Gaziantep'in {E(yon)} tarafında yer alıyor; aradığınızda aracın yerini ve durumunu öğrenip size en uygun güzergâhtan ulaşıyoruz.</p>
<p>{E(paragraf)}</p>{mah}
<h2>{E(ayr)} nereye taşıyoruz?</h2>
<p>Aracınızı {E(ad)} içinde bir servise ya da ustaya, Gaziantep merkezdeki sanayi bölgelerine, yetkili servislere, galeriye, ekspertize ya da ev adresinize götürüyoruz. Başka bir şehre gitmesi gereken araçlar için şehirler arası transfer yapıyoruz.</p>
<h2>Çekiciyi beklerken güvenliğiniz</h2>
<p>Aracı mümkünse yol kenarına ya da güvenli bir alana çekin, dörtlüleri yakın ve reflektörü trafiğin geldiği yöne doğru yeterli mesafeye koyun. Ana yol ve hızlı yollarda aracın içinde değil, bariyerin arkasında bekleyin. Kaza durumunda yaralı varsa önce 112'yi arayın.</p>'''
    govde = (kirinti(yol)
             + sayfa_bas(f"{ad} Oto Çekici ve Oto Kurtarma 7/24",
                         f"{bulunma} yolda mı kaldınız? Arızalı, kazalı ya da çalışmayan aracınızı bulunduğu yerden alıp servise, sanayiye ya da istediğiniz adrese taşıyoruz. {ad} çekici için tek numara: {TELG}",
                         f"is-{foto:02d}", f"{ad} oto çekici: {ALT[foto]}", f"Gaziantep · {ad} · 7/24",
                         ["7/24 çağrı", "Kayar kasalı çekici", f"{ad} ve köyleri", "Fiyat baştan söylenir"])
             + guven_seridi()
             + hizmet_kartlari(f"{bulunma} oto çekici hizmetlerimiz", f"{ad} ve çevresinde arıza, kaza ya da transfer; aracınız için doğru çekici hizmeti.", ilce=ad)
             + f'<section class="bk-bolum bk-bolum--acik"><div class="bk-kap bk-metin">{metin}</div></section>'
             + adimlar_blok(f"{bulunma} çekici çağırmak: 4 adım")
             + galeri_blok(6, "Çekicimizden kareler")
             + f'<section class="bk-bolum"><div class="bk-kap bk-metin"><h2>{E(ad)} oto çekici hakkında sık sorulanlar</h2>{sss_html(sss)}</div></section>'
             + ilce_izgara(s, "Diğer ilçelerde de yanınızdayız")
             + cta_blok(f"{bulunma} yolda mı kaldınız? Hemen arayın."))
    sch = [kirinti_schema(yol, url), sss_schema(sss),
           {"@type": "Service", "name": f"{ad} Oto Çekici ve Oto Kurtarma", "serviceType": "Oto kurtarma ve çekici", "provider": {"@id": ISLETME_ID},
            "areaServed": {"@type": "AdministrativeArea", "name": f"{ad}, Gaziantep"}, "url": ALAN + url}]
    sablon(url, f"{ad} Oto Çekici ve Oto Kurtarma 7/24 | Baytak",
           f"{ad} oto çekici ve oto kurtarma: 7/24 yol yardım, arızalı ve kazalı araç çekme, şehirler arası transfer. Fiyat baştan, hemen arayın: {TELG}",
           govde, "/hizmet-bolgeleri/", sch, og_img=f"/img/is-{foto:02d}-1400.webp")


def bolgeler_sayfasi():
    yol = [("Ana Sayfa", "/"), ("Hizmet Bölgeleri", None)]
    lst = "".join(f'<li><a href="/{s}-oto-kurtarma/"><b>{E(a)} Oto Kurtarma</b></a><p>{E(p.split(". ")[0])}.</p></li>' for s, a, b, y, m, p in ILCELER)
    metin = ('<h2>Gaziantep genelinde oto kurtarma</h2>'
             '<p>Baytak Oto Kurtarma olarak Gaziantep\'in dokuz ilçesinin tamamında çekici ve yol yardım hizmeti veriyoruz. Şehir merkezini oluşturan Şahinbey ve Şehitkamil\'de yoğun trafik, dar sokaklar ve kapalı otoparklar; Nizip, İslahiye, Nurdağı ve Araban gibi ilçelerde ise şehirler arası ana yollar ve köy yolları çağrıların büyük kısmını oluşturuyor.</p>'
             '<p>Her ilçenin sayfasında o bölgeye özel bilgileri, nasıl çalıştığımızı ve sık sorulan soruları bulabilirsiniz. Bulunduğunuz ilçe listede olsun ya da olmasın, yolda kaldıysanız arayın; aracınızın yerini ve durumunu öğrenip size nasıl yardımcı olabileceğimizi hemen söyleyelim.</p>'
             '<h2>Komşu illere ve şehirler arası</h2>'
             '<p>Gaziantep\'ten çıkan ya da Gaziantep\'e gelen araçlar için şehirler arası transfer de yapıyoruz. Adana ve Osmaniye yönüne Nurdağı, Hatay yönüne İslahiye, Şanlıurfa yönüne Nizip, Adıyaman yönüne Araban üzerinden giden güzergâhlarda aracınızı istediğiniz adrese taşıyabiliriz.</p>')
    govde = (kirinti(yol) + sayfa_bas("Hizmet Bölgelerimiz", "Gaziantep'in tüm ilçelerinde 7/24 oto kurtarma, çekici ve yol yardım.")
             + f'<section class="bk-bolum"><div class="bk-kap bk-metin">{metin}<ul class="bk-bolge-liste">{lst}</ul></div></section>' + cta_blok())
    sablon("/hizmet-bolgeleri/", "Gaziantep Oto Kurtarma Hizmet Bölgeleri | Baytak Oto Kurtarma",
           "Şahinbey, Şehitkamil, Oğuzeli, Nizip, İslahiye, Nurdağı, Araban, Yavuzeli ve Karkamış'ta 7/24 oto kurtarma ve çekici. 0554 534 90 85",
           govde, "/hizmet-bolgeleri/", [kirinti_schema(yol, "/hizmet-bolgeleri/")])


def galeri_sayfasi():
    yol = [("Ana Sayfa", "/"), ("Galeri", None)]
    k = "".join(f'<figure>{resim(f"is-{n:02d}", ALT[n], "(max-width: 700px) 100vw, 33vw")}<figcaption>{E(ALT[n])}</figcaption></figure>' for n in GALERI)
    govde = (kirinti(yol) + sayfa_bas("Galeri: Çekicimizden Kareler", "Buradaki fotoğraflar kendi çekicimizle yaptığımız taşımalardan: binek otomobil, hafif ticari araç ve minibüs.")
             + f'<section class="bk-bolum"><div class="bk-kap"><div class="bk-galeri bk-galeri--tam">{k}</div></div></section>' + cta_blok())
    sablon("/galeri/", "Galeri — Çekici ile Araç Taşıma Fotoğrafları | Baytak Oto Kurtarma",
           "Baytak Oto Kurtarma çekicisiyle yapılan otomobil, hafif ticari araç ve minibüs taşımalarından fotoğraflar. Gaziantep 7/24: 0554 534 90 85",
           govde, "/galeri/", [kirinti_schema(yol, "/galeri/")])


def hakkimizda_sayfasi():
    yol = [("Ana Sayfa", "/"), ("Hakkımızda", None)]
    metin = f'''<h2>Baytak Oto Kurtarma Yol Yardım</h2>
<p>Baytak Oto Kurtarma Yol Yardım, Gaziantep'te oto kurtarma, çekici ve yol yardım hizmeti veren bir işletmedir. İşletmenin yetkilisi {E(FIRMA['yetkili'])}'tır. 7 gün 24 saat çağrı alıyor; şehir içinde ve şehirler arasında araç transferi yapıyoruz.</p>
<h2>Nasıl çalışıyoruz?</h2>
<p>Bizim için en önemli şey, yolda kalan bir sürücünün ne olacağını bilmesi. Bu yüzden çağrı sırasında aracın durumunu, nerede olduğunu ve nereye gideceğini öğrenip fiyatı baştan söylüyoruz. Aracı kayar kasalı çekicimize dikkatle yüklüyor, sabitliyor ve istediğiniz adrese teslim ediyoruz.</p>
<p>Sitemizdeki fotoğraflar kendi çekicimizle yaptığımız taşımalardan. Binek otomobillerden hafif ticari araçlara ve minibüslere kadar farklı araçları taşıyoruz.</p>
<h2>Hizmet verdiğimiz yerler</h2>
<p>Gaziantep'in merkez ilçeleri Şahinbey ve Şehitkamil ile Oğuzeli, Nizip, İslahiye, Nurdağı, Araban, Yavuzeli ve Karkamış'ta çağrılara gidiyoruz. Ayrıca Gaziantep'ten diğer illere ve diğer illerden Gaziantep'e şehirler arası araç transferi yapıyoruz.</p>
<h2>Bize ulaşın</h2>
<p>Yolda kaldığınızda, aracınızı servise götürmeniz gerektiğinde ya da şehirler arası bir transfer planlıyorsanız {E(TELG)} numarasını arayabilir veya WhatsApp'tan yazabilirsiniz.</p>'''
    govde = (kirinti(yol) + sayfa_bas("Hakkımızda", "Gaziantep'te 7/24 oto kurtarma, çekici ve yol yardım.", "is-10", ALT[10])
             + f'<section class="bk-bolum"><div class="bk-kap bk-metin">{metin}</div></section>' + galeri_blok(3) + cta_blok())
    sablon("/hakkimizda/", "Hakkımızda | Baytak Oto Kurtarma Yol Yardım Gaziantep",
           "Baytak Oto Kurtarma Yol Yardım: Gaziantep'te 7/24 oto kurtarma, çekici ve şehirler arası araç transferi. Yetkili: Yunus Emre Baytak.",
           govde, "/hakkimizda/", [kirinti_schema(yol, "/hakkimizda/")])


def iletisim_sayfasi():
    yol = [("Ana Sayfa", "/"), ("İletişim", None)]
    metin = f'''<div class="bk-iletisim">
<a class="bk-il-kutu" href="tel:{TEL}">{IKON_TEL}<span><small>Telefon (7/24)</small><b>{TELG}</b></span></a>
<a class="bk-il-kutu bk-il-kutu--wa" href="{WA}" target="_blank" rel="noopener">{IKON_WA}<span><small>WhatsApp</small><b>Mesaj / konum gönder</b></span></a>
</div>
<h2>Bizi ararken</h2>
<p>Daha hızlı yardımcı olabilmemiz için şu bilgileri hazır tutun:</p>
<ul class="bk-liste"><li>Aracın bulunduğu yer (WhatsApp konumu en kolayı)</li><li>Aracın marka ve modeli</li><li>Aracın çalışıp çalışmadığı, kaza ya da arıza durumu</li><li>Aracın götürüleceği adres</li></ul>
<h2>Yetkili</h2><p>{E(FIRMA['yetkili'])} — {E(FIRMA['uzun'])}</p>
<h2>Adres</h2><p>{E(ADRES_TAM)}<br><a href="{HARITA}" target="_blank" rel="noopener">Haritada aç</a></p>
<h2>Hizmet bölgesi</h2><p>Gaziantep ve tüm ilçeleri: Şahinbey, Şehitkamil, Oğuzeli, Nizip, İslahiye, Nurdağı, Araban, Yavuzeli, Karkamış. Şehirler arası araç transferi.</p>'''
    govde = (kirinti(yol) + sayfa_bas("İletişim", "7 gün 24 saat arayabilir ya da WhatsApp'tan konum gönderebilirsiniz.")
             + f'<section class="bk-bolum"><div class="bk-kap bk-metin">{metin}</div></section>')
    sablon("/iletisim/", "İletişim | Baytak Oto Kurtarma Gaziantep 7/24",
           "Baytak Oto Kurtarma iletişim: 7/24 telefon ve WhatsApp 0554 534 90 85. Gaziantep ve tüm ilçelerinde çekici hizmeti.",
           govde, "/iletisim/", [kirinti_schema(yol, "/iletisim/")])


def gizlilik_sayfasi():
    yol = [("Ana Sayfa", "/"), ("Gizlilik ve Çerezler", None)]
    metin = f'''<h2>Veri sorumlusu</h2>
<p>{E(FIRMA['uzun'])} — Yetkili: {E(FIRMA['yetkili'])}. Adres: {E(ADRES_TAM)}. Telefon: {E(TELG)}.</p>
<h2>Hangi bilgileri topluyoruz?</h2>
<p>Sitemizde form yoktur; adınızı, telefonunuzu ya da adresinizi site üzerinden toplamayız. Bizi telefonla aradığınızda veya WhatsApp'tan yazdığınızda paylaştığınız bilgiler (aracın konumu, marka-modeli, varış adresi) yalnızca çekici hizmetini vermek için kullanılır.</p>
<h2>Çerezler ve ölçüm</h2>
<p>Sitemizin nasıl kullanıldığını anlamak ve reklamlarımızın sonuçlarını ölçmek için Google Analytics ve Google Ads hizmetlerini kullanıyoruz. Bu hizmetler tarayıcınıza çerez bırakabilir ve ziyaret edilen sayfa, cihaz türü, yaklaşık konum ve telefon/WhatsApp düğmelerine tıklama gibi anonim kullanım bilgilerini toplar. Çerezleri tarayıcı ayarlarınızdan silebilir ya da engelleyebilirsiniz; Google'ın verileri nasıl kullandığını <a href="https://policies.google.com/technologies/partner-sites?hl=tr" target="_blank" rel="noopener">Google'ın bu sayfasında</a> görebilirsiniz.</p>
<h2>Haklarınız</h2>
<p>6698 sayılı Kişisel Verilerin Korunması Kanunu'nun 11. maddesi kapsamındaki talepleriniz için {E(TELG)} numarasından bize ulaşabilirsiniz.</p>'''
    govde = (kirinti(yol) + sayfa_bas("Gizlilik ve Çerezler", "Sitemizde hangi bilgilerin işlendiğini ve çerezleri nasıl kullandığımızı açıklıyoruz.")
             + f'<section class="bk-bolum"><div class="bk-kap bk-metin">{metin}</div></section>')
    sablon("/gizlilik/", "Gizlilik ve Çerez Politikası | Baytak Oto Kurtarma",
           "Baytak Oto Kurtarma gizlilik ve çerez politikası: site üzerinden form ile veri toplanmaz; Google Analytics ve Google Ads ölçümü kullanılır.",
           govde, "", [kirinti_schema(yol, "/gizlilik/")])


def sayfa_404():
    govde = (sayfa_bas("Sayfa bulunamadı", "Aradığınız sayfa taşınmış ya da hiç var olmamış olabilir. Yolda kaldıysanız bizi hemen arayın.")
             + hizmet_kartlari("Hizmetlerimiz"))
    sablon("/404.html", "Sayfa bulunamadı | Baytak Oto Kurtarma", "Aradığınız sayfa bulunamadı.", govde, noindex=True)


# ---------------------------------------------------------------- ana akış
def temizle():
    for p in KOK.iterdir():
        if p.name in KORU or p.name == "img":
            continue
        shutil.rmtree(p) if p.is_dir() else p.unlink()


def logo_hazirla():
    from PIL import Image
    L = Image.open(KAYNAK / "foto" / "logo.png").convert("RGBA")
    L.resize((440, round(L.height * 440 / L.width)), Image.LANCZOS).save(KOK / "logo.png", optimize=True)
    S = Image.open(KAYNAK / "foto" / "simge.png").convert("RGBA")
    for boyut, ad in ((48, "favicon.png"), (180, "apple-touch-icon.png")):
        z = Image.new("RGBA", (boyut, boyut), (255, 255, 255, 255))
        k = S.copy(); k.thumbnail((round(boyut * .9), round(boyut * .9)), Image.LANCZOS)
        z.alpha_composite(k, ((boyut - k.width) // 2, (boyut - k.height) // 2))
        z.convert("RGB").save(KOK / ad, optimize=True)


def main():
    temizle()
    gorselleri_hazirla()
    shutil.copy(KAYNAK / "stil.css", KOK / "stil.css")
    shutil.copy(KAYNAK / "site.js", KOK / "site.js")
    logo_hazirla()
    (KOK / "favicon.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#1b1d21"/>'
        '<path d="M8 40V28h12l5 6h5V20h4l8 16h14v4z" fill="#f39200"/><circle cx="19" cy="44" r="5" fill="#ffc400"/><circle cx="47" cy="44" r="5" fill="#ffc400"/></svg>',
        encoding="utf-8")
    ana_sayfa()
    hizmetler_sayfasi()
    for h in HIZMETLER:
        hizmet_sayfasi(*h)
    bolgeler_sayfasi()
    for i in ILCELER:
        ilce_sayfasi(*i)
    galeri_sayfasi()
    hakkimizda_sayfasi()
    iletisim_sayfasi()
    gizlilik_sayfasi()
    sayfa_404()
    sm = "".join(f"<url><loc>{ALAN}{u}</loc></url>" for u in SAYFALAR)
    (KOK / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>', encoding="utf-8")
    (KOK / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {ALAN}/sitemap.xml\n", encoding="utf-8")
    (KOK / ".nojekyll").write_text("", encoding="utf-8")
    if "ALANADI" not in ALAN:
        (KOK / "CNAME").write_text(ALAN.split("//", 1)[1] + "\n", encoding="utf-8")
    print(f"{len(SAYFALAR)} sayfa üretildi.")


if __name__ == "__main__":
    main()
