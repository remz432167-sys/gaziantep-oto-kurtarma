# -*- coding: utf-8 -*-
"""Baytak Oto Kurtarma — site verisi. Teyitli bilgiler: kartvizit (Baytak Oto Kurtarma Yol Yardım,
Yunus Emre Baytak, 0554 534 90 85, 7/24, şehir içi & şehirler arası transfer) + kullanıcının mesajı (Gaziantep).
Adres: kullanıcı 2026-12-04 (İstiklal Mah. 76124 Nolu Sk. No:17/B, Şahinbey).
Teyitsiz iddia (yıl, fiyat, dakika, sigorta anlaşması, garanti) YAZILMAZ."""

FIRMA = {
    "ad": "Baytak Oto Kurtarma",
    "uzun": "Baytak Oto Kurtarma Yol Yardım",
    "yetkili": "Yunus Emre Baytak",
    "alan": "https://baytakotokurtarma.com.tr",
    "tel": "+905545349085",
    "tel_goster": "0554 534 90 85",
    "wa": "905545349085",               # WhatsApp aynı numara varsayıldı — teyit edilecek
    "il": "Gaziantep",
    "adres": "İstiklal Mah. 76124 Nolu Sk. No:17/B",   # kullanıcı 2026-12-04
    "ilce": "Şahinbey",
    "gtag_ids": ["AW-18613330176", "G-L6KNJD0DTT"],  # Ads 171-215-5196 + GA4 a418626961 p567407130 (yunusemrebaytak410)
    "aw": "AW-18613330176",
    "aw_tel": "nq8pCI36kMUdEIDCw6tF",   # Telefon tıklama
    "aw_wa": "i7_YCJD6kMUdEIDCw6tF",    # WhatsApp tıklama
}

# slug, kısa ad, foto, kart metni
HIZMETLER = [
    ("oto-kurtarma", "Oto Kurtarma", "is-01", "Arıza ya da kaza nedeniyle yolda kalan aracınızı bulunduğu yerden alıp istediğiniz adrese taşıyoruz."),
    ("cekici-hizmeti", "Çekici Hizmeti", "is-13", "Kayar kasalı çekicimizle binek ve hafif ticari araçları güvenle yükleyip taşıyoruz."),
    ("yol-yardim", "Yol Yardım", "is-06", "Şehir içinde ya da yolda kaldığınızda arayın; durumu dinleyip en doğru çözümü birlikte belirleyelim."),
    ("sehirlerarasi-arac-transferi", "Şehirler Arası Araç Transferi", "is-04", "Gaziantep'ten başka illere, başka illerden Gaziantep'e aracınızı çekici ile taşıyoruz."),
    ("kazali-arac-cekme", "Kazalı ve Arızalı Araç Çekme", "is-12", "Kaza sonrası yürümeyen, çalışmayan ya da hasarlı aracınızı servise veya istediğiniz adrese götürüyoruz."),
    ("ticari-arac-tasima", "Hafif Ticari ve Minibüs Taşıma", "is-09", "Kamyonet, panelvan ve minibüs gibi hafif ticari araçların şehir içi ve şehirler arası taşınması."),
]

# slug, ad, bulunma eki, yön/konum, öne çıkan yerler (teyitli), ilçeye özel paragraf
ILCELER = [
    ("sahinbey", "Şahinbey", "Şahinbey'de", "şehrin güney ve merkez kesimi",
     ["Karataş", "Bey", "Yeditepe", "Yeşilevler", "Yeşilkent", "60. Yıl", "23 Nisan", "25 Aralık", "Çağdaş", "İstiklal"],
     "Şahinbey, Gaziantep'in en kalabalık ilçesi ve şehir merkezinin büyük kısmını kapsıyor. Tarihi kale ve çarşı çevresinin dar sokakları, Karataş ve çevresindeki yoğun konut bölgeleri, ana bulvarlar boyunca sanayi ve oto tamir dükkânları ilçede çekici işlerinin büyük bölümünü oluşturuyor. Dar sokaklarda ve kalabalık caddelerde aracı güvenli şekilde yüklemek için çekiciyi doğru konumlandırmak önemli; telefonda tarif ettiğiniz yere göre yaklaşma yönünü önceden planlıyoruz."),
    ("sehitkamil", "Şehitkamil", "Şehitkamil'de", "şehrin kuzey ve batı kesimi",
     ["Aydınlar", "Güvenevler", "Belkız", "Değirmiçem", "Yaprak", "Beylerbeyi", "Atakent", "Yunusemre", "Zeytinli", "Sanayi"],
     "Şehitkamil, Gaziantep'in kuzey ve batısındaki yeni yerleşim alanlarını, büyük alışveriş merkezlerini ve Başpınar yönündeki organize sanayi bölgesini kapsıyor. Sanayi ve oto galericilerinin yoğun olduğu bölgelerde servise, ekspertize ya da galeriye araç taşıma; yeni sitelerde ise kapalı otoparkta çalışmayan aracın çıkarılması sık karşılaştığımız işler. Ana yollara yakınlığı sayesinde şehirler arası transferlerde de çoğu zaman bu bölgeden yola çıkıyoruz."),
    ("oguzeli", "Oğuzeli", "Oğuzeli'nde", "şehrin güneydoğusu, havalimanı yönü",
     [],
     "Oğuzeli, Gaziantep Havalimanı'nın bulunduğu ilçe; şehir merkezi ile havalimanı arasındaki yol ve ilçenin köy yolları sık kullanılan güzergâhlar. Havalimanına giderken ya da dönüşte yolda kalan araçlar, köy yollarında arızalanan tarım ve hafif ticari araçlar ile ilçe merkezinden şehre servis için taşınan araçlar burada en sık yaptığımız işler arasında. Köy ve tarla yollarında konumu tarif ederken yakındaki bir yer adını ya da konum paylaşımını kullanmanız işimizi kolaylaştırır."),
    ("nizip", "Nizip", "Nizip'te", "şehrin doğusu, Şanlıurfa yönü",
     [],
     "Nizip, Gaziantep'in doğusunda, Şanlıurfa yönündeki ana güzergâh üzerinde yer alıyor; antik Zeugma kenti ve Fırat kıyısındaki yerleşimler de ilçe sınırlarında. Fıstık bahçeleri arasındaki yollar, Şanlıurfa'ya giden ana yol ve ilçe merkezindeki sanayi, çekici çağrılarının geldiği başlıca yerler. Gaziantep merkeze ya da başka bir ile servis için taşınacak araçlarda yükleme ve varış adresini önceden konuşarak transferi tek seferde planlıyoruz."),
    ("islahiye", "İslahiye", "İslahiye'de", "şehrin batısı, Hatay ve Osmaniye yönü",
     [],
     "İslahiye, Gaziantep'in batısında, Hatay ve Osmaniye yönlerine giden yolların üzerinde yer alan bir ilçe; Yesemek Açık Hava Müzesi de ilçe sınırlarında. Dağlık ve virajlı bölümleri olan yollarda arızalanan ya da kaza yapan araçlar, ilçe merkezinden Gaziantep'e servis için taşınan araçlar ve komşu illere transferler en sık yaptığımız işler. Uzun yol mesafesi nedeniyle yola çıkmadan önce aracın durumunu ve varış adresini netleştiriyoruz."),
    ("nurdagi", "Nurdağı", "Nurdağı'nda", "şehrin kuzeybatısı, Adana ve Osmaniye yönü",
     [],
     "Nurdağı, Gaziantep'i Adana ve Osmaniye yönüne bağlayan ana güzergâh üzerinde yer alıyor; şehirler arası yolculukta en çok kullanılan geçiş noktalarından biri. Uzun yolda arızalanan ya da kaza yapan araçlar, otoyol ve ana yol üzerinde yolda kalan sürücüler bu bölgeden en sık aldığımız çağrılar. Yolda kaldığınızda önce güvenliğinizi sağlayın: aracı mümkünse yol kenarına çekin, dörtlüleri yakın, reflektörü koyun ve bariyerin arkasında bekleyin."),
    ("araban", "Araban", "Araban'da", "şehrin kuzeydoğusu, Adıyaman yönü",
     [],
     "Araban, Gaziantep'in kuzeydoğusunda, Adıyaman yönündeki yol üzerinde yer alan, fıstık bahçeleri ve köy yerleşimleriyle bilinen bir ilçe. Köy yollarında arızalanan binek ve hafif ticari araçlar, ilçe merkezinden Gaziantep'e servise götürülecek araçlar ve Adıyaman yönüne yapılan transferler burada en sık karşılaştığımız işler. Uzak köylerde konum paylaşımı, çekicinin doğru noktaya en kısa yoldan ulaşmasını sağlar."),
    ("yavuzeli", "Yavuzeli", "Yavuzeli'nde", "şehrin kuzeydoğusu, Fırat kıyısı",
     [],
     "Yavuzeli, Gaziantep'in kuzeydoğusunda, Fırat Nehri'ne yakın, tarihi Rumkale'nin de bulunduğu bir ilçe. İlçe merkezi ile köyler arasındaki yollar ve Fırat kıyısına inen güzergâhlarda yolda kalan araçlar, Gaziantep merkeze servis için taşınan araçlar burada en sık yaptığımız işler arasında. Hafta sonu ve tatil dönemlerinde Rumkale çevresine gelen ziyaretçilerin araçları için de çağrı alabiliyoruz."),
    ("karkamis", "Karkamış", "Karkamış'ta", "şehrin güneydoğusu, Fırat kıyısı",
     [],
     "Karkamış, Gaziantep'in güneydoğusunda, Fırat kıyısında yer alan ve antik Kargamış kentine ev sahipliği yapan bir ilçe. İlçe merkezi ile köyler arasındaki yollar, Nizip ve Gaziantep yönündeki güzergâhlarda yolda kalan araçlar en sık aldığımız çağrılar. Merkeze uzak bir ilçe olduğu için çağrı sırasında aracın durumunu, yükleme yerini ve varış adresini netleştirip yola öyle çıkıyoruz."),
]
