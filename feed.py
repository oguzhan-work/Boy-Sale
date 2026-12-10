import re, urllib.request

KAYNAK = "https://superstep.ru/upload/yandex_direct_feed.xml"
CIKTI = "yandex_direct_feed_indirimli.xml"

istek = urllib.request.Request(KAYNAK, headers={"User-Agent": "Mozilla/5.0"})
metin = urllib.request.urlopen(istek, timeout=120).read().decode("utf-8")

def duzenle(m):
    urun = m.group(0)
    p = re.search(r"<price>([\d.]+)</price>", urun)
    op = re.search(r"<oldprice>([\d.]+)</oldprice>", urun)
    if not (p and op) or float(op.group(1)) <= 0:
        return ""
    oran = int((1 - float(p.group(1)) / float(op.group(1))) * 100) // 5 * 5
    if oran < 5:
        return ""
    return urun.replace("<sales_notes>", "<sales_notes>Скидка %d%%. " % oran, 1)

sonuc = re.sub(r"[ \t]*<offer\b.*?</offer>\s*\n?", duzenle, metin, flags=re.S)
if sonuc.count("<offer") < 100:
    raise SystemExit("Çok az ürün kaldı, feed yayınlanmadı.")

with open(CIKTI, "w", encoding="utf-8") as f:
    f.write(sonuc)
print("Tamam:", sonuc.count("<offer"), "ürün")
