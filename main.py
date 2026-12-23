import tkinter as tk
import random
from collections import deque

# --- Sabitler ---
PENCERE_GENISLIGI = 900
PENCERE_YUKSEKLIGI = 650
KARO_BOYUTU = 40

HARITA_GENISLIGI = 25
HARITA_YUKSEKLIGI = 20

KAMERA_GENISLIGI = PENCERE_GENISLIGI // KARO_BOYUTU
KAMERA_YUKSEKLIGI = PENCERE_YUKSEKLIGI // KARO_BOYUTU

CIM = 0
TOPRAK = 1
SU = 2
YOL = 3
PAZAR = 4
CAYIR = 5
POSTA = 6
KUYU = 7

SU_KAPASITESI = 5

RENKLER = {
    CIM: "#5a9e3a",
    TOPRAK: "#8b5a2b",
    SU: "#3a7ca5",
    YOL: "#c9b382",
    PAZAR: "#d4a017",
    CAYIR: "#b5a06b",
    POSTA: "#8b4513",
    KUYU: "#4a8f3c",
}

MEVSIM_RENKLERI = {
    "İlkbahar": "#5a9e3a",
    "Yaz": "#6aa83a",
    "Sonbahar": "#b08a3c",
    "Kış": "#b8c7c4",
}

MEVSIM_DETAY_RENKLERI = {
    "İlkbahar": ("#3f7828", "#8ccf55"),
    "Yaz": ("#4b7d25", "#a5dd5c"),
    "Sonbahar": ("#7d5c24", "#d6b45a"),
    "Kış": ("#849693", "#e6f0ee"),
}

TOHUM = 1
FILIZ = 2
OLGUN = 3

# Hayvan türleri
HAYVAN_TAVUK = "tavuk"
HAYVAN_ORDEK = "ördek"
HAYVAN_HINDI = "hindi"
HAYVAN_INEK = "inek"
HAYVAN_KOYUN = "koyun"
HAYVAN_KECI = "keçi"

KUMES_HAYVANLARI = [HAYVAN_TAVUK, HAYVAN_ORDEK, HAYVAN_HINDI]
AHIR_HAYVANLARI = [HAYVAN_INEK, HAYVAN_KOYUN, HAYVAN_KECI]

HAYVAN_BILGILERI = {
    HAYVAN_TAVUK: {"ad": "Tavuk", "fiyat": 65, "urun": "Yumurta", "renk": "#ffffff", "cizgi": "#8b0000"},
    HAYVAN_ORDEK: {"ad": "Ördek", "fiyat": 90, "urun": "Yumurta", "renk": "#fff59d", "cizgi": "#f57f17"},
    HAYVAN_HINDI: {"ad": "Hindi", "fiyat": 125, "urun": "Yumurta", "renk": "#d7ccc8", "cizgi": "#4e342e"},
    HAYVAN_INEK:  {"ad": "İnek", "fiyat": 210, "urun": "Süt", "renk": "#8b5a2b", "cizgi": "#2b1a0a"},
    HAYVAN_KOYUN: {"ad": "Koyun", "fiyat": 160, "urun": "Yün", "renk": "#e0e0e0", "cizgi": "#424242"},
    HAYVAN_KECI:  {"ad": "Keçi", "fiyat": 145, "urun": "Süt", "renk": "#a1887f", "cizgi": "#3e2723"},
}

HAYVAN_BESLENME = {
    HAYVAN_TAVUK: {"yiyecek": "Buğday", "miktar": 1, "sure": 4},
    HAYVAN_ORDEK: {"yiyecek": "Buğday", "miktar": 2, "sure": 6},
    HAYVAN_HINDI: {"yiyecek": "Mısır", "miktar": 2, "sure": 8},
    HAYVAN_INEK: {"yiyecek": "Saman", "miktar": 3, "sure": 12},
    HAYVAN_KOYUN: {"yiyecek": "Saman", "miktar": 2, "sure": 9},
    HAYVAN_KECI: {"yiyecek": "Saman", "miktar": 2, "sure": 7},
}

URUN_SATIS_FIYATLARI = {
    "Buğday": 28, "Mısır": 40, "Havuç": 25, "Patates": 46,
    "Domates": 60, "Çilek": 78, "Ayçiçeği": 54,
    "Yumurta": 20, "Süt": 62, "Yün": 52,
}

EKIN_BILGILERI = {
    "Buğday": {"tohum": 8, "adim": 3}, "Mısır": {"tohum": 12, "adim": 4},
    "Havuç": {"tohum": 10, "adim": 2}, "Patates": {"tohum": 14, "adim": 4},
    "Domates": {"tohum": 18, "adim": 5}, "Çilek": {"tohum": 22, "adim": 6},
    "Ayçiçeği": {"tohum": 16, "adim": 5},
}
ALINABILIR_TOHUMLAR = [
    {"ad": f"{ad} Tohumu", "urun": ad, "tur": "tohum", "fiyat": bilgi["tohum"]}
    for ad, bilgi in EKIN_BILGILERI.items()
]
ALINABILIR_TOHUMLAR.append(
    {"ad": "Saman", "urun": "Saman", "tur": "urun", "fiyat": 18}
)

KUMES_MALIYET = 160
AHIR_MALIYET = 420
YAPI_BILGILERI = {
    "kumes": {"ad": "Kümes", "maliyet": KUMES_MALIYET, "genislik": 3, "yukseklik": 3, "pad": 0},
    "ahir": {"ad": "Ahır", "maliyet": AHIR_MALIYET, "genislik": 3, "yukseklik": 3, "pad": 0},
}

MEKTUP_METNI = (
    "Sevgili dostum,\n\n"
    "Umarım bu mektup eline ulaştığında yeni evine biraz olsun alışmışsındır.\n\n"
    "Oraları nasıl buldun bilmiyorum ama eminim zamanla o eski evi, bahçeyi ve çevresindeki bütün güzellikleri seveceksin.\n\n"
    "Sana küçük bir şey göndermek istedim. Paketin içinde birkaç çeşit tohum var. Belki ilk başta pek bir şey ifade etmezler ama inan bana, küçücük bir tohumdan koskoca bir hayat filizlenebilir.\n\n"
    "Hepsini aynı gün ekmek zorunda değilsin. Acele etme. Önce toprağını tanı, güneşin nereden doğduğuna bak, yağmuru bekle. Her şey kendi zamanında güzelleşiyor.\n\n"
    "Keşke yanında olup ilk hasadını birlikte görebilseydim. Ama şimdilik bu tohumlar sana benden küçük bir hatıra olsun.\n\n"
    "Bu arada, eski değirmenin oradan geçersen dikkatli bak. Orası eskisi kadar sessiz olmayabilir. Belki bir gün nedenini anlatırım.\n\n"
    "Kendine iyi bak. Yeni hayatında bol şans!\n\n"
    "Eski dostun."
)


class Bitki:
    def __init__(self, x, y, urun):
        self.x = x
        self.y = y
        self.urun = urun
        self.asama = TOHUM
        self.sulanmis = False
        self.buyume_sayaci = 0

    def buyu(self):
        if self.asama < OLGUN:
            self.asama += 1


class Hayvan:
    def __init__(self, x, y, tur, isim):
        self.x = x
        self.y = y
        self.tur = tur
        self.isim = isim
        self.isim_ozellestirildi = False
        self.urun_hazir = False
        self.beslendi = False
        self.uretim_sayaci = 0


class Oyun:
    def __init__(self, root):
        self.root = root
        self.root.title("Çiftlik Simülasyonu 🌾")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(
            root,
            width=PENCERE_GENISLIGI,
            height=PENCERE_YUKSEKLIGI,
            bg="black",
            highlightthickness=0
        )
        self.canvas.pack()

        # Kuyu konumu (harita oluşturulmadan önce belli olmalı)
        self.kuyu_x, self.kuyu_y = 8, 9

        self.harita = self.harita_olustur()
        self.oyuncu_x, self.oyuncu_y = self.bos_yer_bul()

        self.kamera_x = 0
        self.kamera_y = 0

        # Hareket / etkileşim
        self.hedef_x = None
        self.hedef_y = None
        self.hedef_tip = None
        self.hedef_hedef = None
        self.hareket_plan = []
        self.hareket_zamanlayici = None

        # Ekonomi
        self.para = 100

        # --- 12 YUVALI ENVANTER ---
        self.envanter = [None] * 12
        self.envanter_maks = 99
        self.envanter[0] = {"ad": "Sulama Kabı", "tur": "arac", "miktar": 1, "maks": 1, "su": 0}
        self.secili_yuva = None

        # Mektup ödülü kontrolü
        self.mektup_odulu_alindi = False

        # Tarım
        self.bitkiler = {}

        # --- HAYVANLAR (BAŞLANGIÇTA BOŞ) ---
        self.hayvanlar = []
        self.hayvan_isim_sayaci = 1
        self.isim_duzenlenen_hayvan = None
        self.isim_entry = None
        self.kumes_insa = False
        self.ahir_insa = False
        self.yapilar = {"kumes": None, "ahir": None}
        self.yapi_kapilari = {"kumes": False, "ahir": False}
        self.yapi_yerlestirme_turu = None
        self.yapi_onizleme_konum = None

        # Pazar & Posta konumları
        self.pazar_x, self.pazar_y = 20, 15
        self.posta_x, self.posta_y = 9, 6

        # Zaman
        self.gun = 1
        self.saat = 6
        self.mevsim = "İlkbahar"
        self.mevsim_sayaci = 0
        self.zaman_zamanlayici = None

        # UI durumları
        self.menu_acik = False
        self.mektup_acik = False
        self.hayvan_panel = None
        self.pazar_panel = None

        # Pazar seçimleri
        self.secili_sat_urun = None
        self.sat_adet = 1
        self.secili_al_urun = None
        self.al_adet = 1
        self.secili_hayvan = None
        self.hayvan_adet = 1

        # Bildirim
        self.bildirim_metni = ""
        self.bildirim_zamanlayici = None
        self.musteri_siparisi = None
        self.musteri_arayuzu = False
        self.son_musteri_saati = 0

        # Tuşlar
        self.root.bind("<Up>", lambda e: self.hareket(0, -1))
        self.root.bind("<Down>", lambda e: self.hareket(0, 1))
        self.root.bind("<Left>", lambda e: self.hareket(-1, 0))
        self.root.bind("<Right>", lambda e: self.hareket(1, 0))
        self.root.bind("<Escape>", lambda e: self.esc_bas())

        self.root.bind("m", lambda e: self.menu_ac_kapa())
        self.root.bind("M", lambda e: self.menu_ac_kapa())

        self.canvas.bind("<Button-1>", self.tikla)
        self.canvas.bind("<Button-3>", self.yerlestirmeyi_iptal_et)
        self.canvas.bind("<Motion>", self.fare_hareket)

        self.buyume_zamanlayici = self.root.after(3000, self.bitkileri_buyut)
        self.zaman_zamanlayici = self.root.after(10000, self.zaman_ilerle)

        self.ciz()
        # İlk girişte posta kutusuna dikkat çeken kısa bir karşılama bildirimi.
        self.root.after(450, lambda: self.bildir("Yeni posta! Posta kutusunu kontrol et.", 5000))

    # ---------------- ENVANTER ----------------
    def envanter_toplam(self, ad):
        toplam = 0
        for yuva in self.envanter:
            if yuva and yuva["ad"] == ad:
                toplam += yuva["miktar"]
        return toplam

    def envanter_kapasitesi(self, ad):
        kapasite = 0
        for yuva in self.envanter:
            if yuva is None:
                kapasite += self.envanter_maks
            elif yuva["ad"] == ad and yuva["miktar"] < yuva["maks"]:
                kapasite += yuva["maks"] - yuva["miktar"]
        return kapasite

    def envanter_ekle(self, ad, tur, miktar, sessiz=False):
        kalan = miktar
        for yuva in self.envanter:
            if kalan <= 0:
                break
            if yuva and yuva["ad"] == ad and yuva["miktar"] < yuva["maks"]:
                bosluk = yuva["maks"] - yuva["miktar"]
                eklenen = min(bosluk, kalan)
                yuva["miktar"] += eklenen
                kalan -= eklenen
        for i in range(len(self.envanter)):
            if kalan <= 0:
                break
            if self.envanter[i] is None:
                eklenen = min(self.envanter_maks, kalan)
                self.envanter[i] = {
                    "ad": ad, "tur": tur, "miktar": eklenen, "maks": self.envanter_maks
                }
                kalan -= eklenen
        eklenen_toplam = miktar - kalan
        if kalan > 0 and not sessiz:
            self.bildir("⚠️ Envanter dolu! " + str(kalan) + " adet sığmadı.")
        return eklenen_toplam

    def envanter_cikar(self, ad, miktar):
        kalan = miktar
        for i in range(len(self.envanter) - 1, -1, -1):
            yuva = self.envanter[i]
            if kalan <= 0:
                break
            if yuva and yuva["ad"] == ad:
                alinan = min(yuva["miktar"], kalan)
                yuva["miktar"] -= alinan
                kalan -= alinan
                if yuva["miktar"] <= 0:
                    self.envanter[i] = None
        return miktar - kalan

    def secili_esya(self):
        if self.secili_yuva is None:
            return None
        return self.envanter[self.secili_yuva]

    def envanter_yuvasi_bul(self, x, y):
        for i in range(12):
            x1 = 142 + i * 50
            if self.icerde(x, y, x1, 588, x1 + 44, 632):
                return i
        return None

    def yuva_sec(self, i):
        if self.envanter[i] is None:
            self.secili_yuva = None
        elif self.secili_yuva == i:
            self.secili_yuva = None
        else:
            self.secili_yuva = i
        self.ciz()

    # ---------------- HARİTA ----------------
    def harita_olustur(self):
        harita = [[CIM for _ in range(HARITA_GENISLIGI)] for _ in range(HARITA_YUKSEKLIGI)]

        for y in range(8, 12):
            for x in range(10, 15):
                harita[y][x] = TOPRAK

        for y in range(2, 5):
            for x in range(2, 6):
                harita[y][x] = SU

        for x in range(18, 24):
            harita[3][x] = YOL

        for y in range(14, 18):
            for x in range(18, 23):
                harita[y][x] = CAYIR

        harita[15][20] = PAZAR
        harita[6][9] = POSTA
        harita[self.kuyu_y][self.kuyu_x] = KUYU
        return harita

    def bos_yer_bul(self):
        return 11, 9

    # ---------------- DURUM / BİLDİRİM ----------------
    def esc_bas(self):
        if self.isim_duzenlenen_hayvan:
            self.isim_penceresini_kapat()
            return
        if self.yapi_yerlestirme_turu:
            self.yerlestirmeyi_iptal_et()
            return
        if self.mektup_acik or self.pazar_panel or self.menu_acik or self.hayvan_panel:
            self.mektup_acik = False
            self.pazar_panel = None
            self.menu_acik = False
            self.hayvan_panel = None
            self.ciz()
        else:
            self.root.destroy()

    def menu_ac_kapa(self):
        if self.mektup_acik or self.pazar_panel or self.hayvan_panel:
            return
        self.menu_acik = not self.menu_acik
        if self.menu_acik:
            self.yurumeyi_durdur()
        self.ciz()

    def mektup_ac_kapa(self):
        self.mektup_acik = not self.mektup_acik
        self.ciz()

    def pazar_ac(self):
        self.yurumeyi_durdur()
        self.pazar_panel = "ana"
        self.ciz()

    def musteri_siparisini_teslim_et(self):
        if not self.musteri_siparisi:
            return
        urun = self.musteri_siparisi["urun"]
        miktar = self.musteri_siparisi["miktar"]
        if self.envanter_toplam(urun) < miktar:
            self.bildir(f"Yeterli {urun} yok. Gerekli miktar: {miktar}.")
            return
        odeme = URUN_SATIS_FIYATLARI[urun] * miktar
        self.envanter_cikar(urun, miktar)
        self.para += odeme
        self.musteri_siparisi = None
        self.musteri_arayuzu = False
        self.son_musteri_saati = (self.gun - 1) * 18 + self.saat - 6
        self.bildir(f"Sipariş teslim edildi! +{odeme} TL")
        self.ciz()

    def musteri_sprite_ciz(self, x, y):
        c = self.canvas
        c.create_oval(x+5,y+33,x+36,y+40,fill="#35502b",outline="")
        # Oyuncudan farklı saç, yeşil ceket ve mor pantolon giyen kasaba müşterisi.
        c.create_rectangle(x+13,y+11,x+30,y+23,fill="#392d29",outline="#211d1b")
        c.create_rectangle(x+15,y+13,x+29,y+24,fill="#efc49a",outline="#815a42")
        c.create_rectangle(x+18,y+18,x+20,y+20,fill="#211d1b",outline="")
        c.create_rectangle(x+25,y+18,x+27,y+20,fill="#211d1b",outline="")
        c.create_rectangle(x+10,y+8,x+32,y+12,fill="#526b55",outline="#354738",width=2)
        c.create_rectangle(x+14,y+4,x+29,y+9,fill="#647d62",outline="#354738",width=2)
        c.create_polygon(x+14,y+24,x+28,y+24,x+33,y+35,x+9,y+35,fill="#718b56",outline="#34482e",width=2)
        c.create_rectangle(x+17,y+25,x+21,y+34,fill="#e2c784",outline="")
        c.create_rectangle(x+12,y+34,x+19,y+39,fill="#66527d",outline="")
        c.create_rectangle(x+23,y+34,x+30,y+39,fill="#66527d",outline="")

    def bildir(self, metin, sure=2200):
        self.bildirim_metni = metin
        if self.bildirim_zamanlayici:
            self.root.after_cancel(self.bildirim_zamanlayici)
        self.bildirim_zamanlayici = self.root.after(sure, self.bildirim_sil)

    def bildirim_sil(self):
        self.bildirim_metni = ""
        self.ciz()

    # ---------------- ÇARPIŞMA ----------------
    def hucre_engelli_mi(self, x, y):
        if not (0 <= x < HARITA_GENISLIGI and 0 <= y < HARITA_YUKSEKLIGI):
            return True
        if self.musteri_siparisi and (x, y) == (self.pazar_x - 1, self.pazar_y + 1):
            return True
        if self.harita[y][x] == SU:
            return True
        return False

    def hucrede_hayvan_var_mi(self, x, y):
        for h in self.hayvanlar:
            if h.x == x and h.y == y:
                return h
        return None

    def hucrede_bitki_var_mi(self, x, y):
        return (x, y) in self.bitkiler

    def hucre_pazar_mi(self, x, y):
        return (x, y) == (self.pazar_x, self.pazar_y)

    def hucre_posta_mi(self, x, y):
        return (x, y) == (self.posta_x, self.posta_y)

    def hucre_kuyu_mu(self, x, y):
        return (x, y) == (self.kuyu_x, self.kuyu_y)

    def yapi_kapisini_bul(self, x, y):
        for tur, konum in self.yapilar.items():
            if konum is None:
                continue
            bilgi = YAPI_BILGILERI[tur]
            bx, by = konum
            sol = bx - bilgi["pad"]
            sag = bx + bilgi["genislik"] - 1 + bilgi["pad"]
            alt = by + bilgi["yukseklik"] - 1 + bilgi["pad"]
            kapi = ((sol + sag) // 2, alt + 1)
            if (x, y) == kapi:
                return tur
        return None

    def yapi_kapisini_degistir(self, tur):
        self.yapi_kapilari[tur] = not self.yapi_kapilari[tur]
        durum = "açıldı" if self.yapi_kapilari[tur] else "kapandı"
        self.bildir(f"{YAPI_BILGILERI[tur]['ad']} kapısı {durum}.")
        self.ciz()

    def yapi_alan_hucreleri(self, tur, x, y):
        bilgi = YAPI_BILGILERI[tur]
        pad = bilgi["pad"]
        sol, ust = x - pad, y - pad
        sag = x + bilgi["genislik"] - 1 + pad
        alt = y + bilgi["yukseklik"] - 1 + pad
        return [(hx, hy) for hy in range(ust, alt + 1) for hx in range(sol, sag + 1)]

    def yapi_yeri_uygun_mu(self, tur, x, y):
        bilgi = YAPI_BILGILERI[tur]
        for hx, hy in self.yapi_alan_hucreleri(tur, x, y):
            if not (0 <= hx < HARITA_GENISLIGI and 0 <= hy < HARITA_YUKSEKLIGI):
                return False
            # Sürülmüş tarla toprağı da yapı zemini olarak kullanılabilir.
            if self.harita[hy][hx] in (SU, YOL, PAZAR, POSTA, KUYU):
                return False
            if self.hucrede_bitki_var_mi(hx, hy) or self.hucrede_hayvan_var_mi(hx, hy):
                return False
            if (hx, hy) == (self.oyuncu_x, self.oyuncu_y):
                return False
        pad = bilgi["pad"]
        alan = (x - pad, y - pad, x + bilgi["genislik"] - 1 + pad,
                y + bilgi["yukseklik"] - 1 + pad)
        if alan[0] < 0 or alan[1] < 0 or alan[2] >= HARITA_GENISLIGI or alan[3] >= HARITA_YUKSEKLIGI:
            return False
        kapi_x = (alan[0] + alan[2]) // 2
        kapi_y = alan[3] + 1
        if not (0 <= kapi_x < HARITA_GENISLIGI and 0 <= kapi_y < HARITA_YUKSEKLIGI):
            return False
        if self.harita[kapi_y][kapi_x] in (SU, YOL, PAZAR, POSTA, KUYU):
            return False
        if self.hucrede_bitki_var_mi(kapi_x, kapi_y) or self.hucrede_hayvan_var_mi(kapi_x, kapi_y):
            return False
        if (kapi_x, kapi_y) == (self.oyuncu_x, self.oyuncu_y):
            return False
        for diger_tur, konum in self.yapilar.items():
            if konum is None:
                continue
            dx, dy = konum
            db = YAPI_BILGILERI[diger_tur]
            dpad = db["pad"]
            diger_alan = (dx - dpad, dy - dpad, dx + db["genislik"] - 1 + dpad,
                          dy + db["yukseklik"] - 1 + dpad)
            if not (alan[2] < diger_alan[0] or alan[0] > diger_alan[2]
                    or alan[3] < diger_alan[1] or alan[1] > diger_alan[3]):
                return False
            diger_kapi = ((diger_alan[0] + diger_alan[2]) // 2, diger_alan[3] + 1)
            if (diger_alan[0] <= kapi_x <= diger_alan[2]
                    and diger_alan[1] <= kapi_y <= diger_alan[3]):
                return False
            if alan[0] <= diger_kapi[0] <= alan[2] and alan[1] <= diger_kapi[1] <= alan[3]:
                return False
        return True

    def yapi_yerlestir(self, x, y):
        tur = self.yapi_yerlestirme_turu
        if tur is None:
            return
        if not self.yapi_yeri_uygun_mu(tur, x, y):
            self.bildir("Buraya yapı inşa edemezsin!")
            self.ciz()
            return
        bilgi = YAPI_BILGILERI[tur]
        if self.para < bilgi["maliyet"]:
            self.bildir("❌ Yeterli paran yok!")
            self.yerlestirmeyi_iptal_et()
            return
        self.yapilar[tur] = (x, y)
        self.para -= bilgi["maliyet"]
        if tur == "kumes":
            self.kumes_insa = True
        else:
            self.ahir_insa = True
        if self.secili_hayvan is None:
            acik = self.acik_hayvanlar()
            self.secili_hayvan = acik[0] if acik else None
        self.yapi_yerlestirme_turu = None
        self.yapi_onizleme_konum = None
        self.bildir(f"{bilgi['ad']} başarıyla inşa edildi!")
        self.ciz()

    def yerlestirmeyi_iptal_et(self, event=None):
        if self.yapi_yerlestirme_turu is None:
            return
        self.yapi_yerlestirme_turu = None
        self.yapi_onizleme_konum = None
        self.bildir("Yapı yerleştirme iptal edildi. Para düşülmedi.")
        self.ciz()

    def hucre_gecilir_mi(self, x, y):
        if self.hucre_engelli_mi(x, y):
            return False
        if self.hucrede_hayvan_var_mi(x, y):
            return False
        if self.hucrede_bitki_var_mi(x, y):
            return False
        if self.hucre_pazar_mi(x, y):
            return False
        if self.hucre_posta_mi(x, y):
            return False
        if self.hucre_kuyu_mu(x, y):
            return False
        return True

    def adim_gecilir_mi(self, x, y, nx, ny):
        if not self.hucre_gecilir_mi(nx, ny):
            return False
        return self.yapi_sinir_adimi_uygun_mu(x, y, nx, ny)

    def yapi_sinir_adimi_uygun_mu(self, x, y, nx, ny):
        for tur, konum in self.yapilar.items():
            if konum is None:
                continue
            bilgi = YAPI_BILGILERI[tur]
            bx, by = konum
            sol, ust = bx - bilgi["pad"], by - bilgi["pad"]
            sag = bx + bilgi["genislik"] - 1 + bilgi["pad"]
            alt = by + bilgi["yukseklik"] - 1 + bilgi["pad"]
            kaynak_icerde = sol <= x <= sag and ust <= y <= alt
            hedef_icerde = sol <= nx <= sag and ust <= ny <= alt
            if kaynak_icerde == hedef_icerde:
                continue
            kapi_satiri = alt + 1
            kapidan_gecis = (
                (y == alt and ny == kapi_satiri or y == kapi_satiri and ny == alt)
                and x == nx and sol <= x <= sag
            )
            if not self.yapi_kapilari[tur] or not kapidan_gecis:
                return False
        return True

    # ---------------- HAREKET ----------------
    def hedefi_temizle(self):
        self.hedef_x = None
        self.hedef_y = None
        self.hedef_tip = None
        self.hedef_hedef = None

    def yurumeyi_durdur(self):
        self.hareket_plan = []
        self.hedefi_temizle()
        if self.hareket_zamanlayici:
            self.root.after_cancel(self.hareket_zamanlayici)
            self.hareket_zamanlayici = None

    def hareket(self, dx, dy):
        if self.menu_acik or self.mektup_acik or self.pazar_panel or self.hayvan_panel:
            return
        self.yurumeyi_durdur()

        yeni_x = self.oyuncu_x + dx
        yeni_y = self.oyuncu_y + dy
        if not self.adim_gecilir_mi(self.oyuncu_x, self.oyuncu_y, yeni_x, yeni_y):
            self.ciz()
            return

        self.oyuncu_x = yeni_x
        self.oyuncu_y = yeni_y
        self.ciz()

    def fare_hareket(self, event):
        if self.yapi_yerlestirme_turu:
            if 42 < event.y < 575 and event.x < PENCERE_GENISLIGI:
                self.yapi_onizleme_konum = (
                    event.x // KARO_BOYUTU + self.kamera_x,
                    event.y // KARO_BOYUTU + self.kamera_y,
                )
                self.ciz()
            return
        if self.menu_acik or self.mektup_acik or self.pazar_panel or self.hayvan_panel:
            return
        if event.y <= 42 or self.icerde(event.x, event.y, 130, 575, 770, 645):
            return
        kare_x = event.x // KARO_BOYUTU
        kare_y = event.y // KARO_BOYUTU
        hx = kare_x + self.kamera_x
        hy = kare_y + self.kamera_y
        if self.hucre_pazar_mi(hx, hy):
            mesafe = abs(self.oyuncu_x - hx) + abs(self.oyuncu_y - hy)
            if mesafe <= 2:
                self.pazar_ac()

    def tikla(self, event):
        if self.mektup_acik:
            if self.icerde(event.x, event.y, 330, 555, 570, 592):
                self.mektup_acik = False
                self.ciz()
            return

        if self.musteri_arayuzu:
            if self.icerde(event.x, event.y, 350, 390, 550, 445):
                self.musteri_siparisini_teslim_et()
            elif self.icerde(event.x, event.y, 350, 455, 550, 500) or event.x < 300 or event.x > 600:
                self.musteri_arayuzu = False
                self.ciz()
            return

        if self.isim_duzenlenen_hayvan:
            if self.icerde(event.x, event.y, 305, 385, 425, 430):
                self.hayvan_ismini_kaydet()
            elif self.icerde(event.x, event.y, 475, 385, 595, 430):
                self.isim_penceresini_kapat()
            return

        if self.hayvan_panel:
            self.hayvan_panel_tikla(event.x, event.y)
            return

        if self.yapi_yerlestirme_turu:
            if self.icerde(event.x, event.y, 775, 45, 890, 78):
                self.yerlestirmeyi_iptal_et()
            elif 42 < event.y < 575:
                hx = event.x // KARO_BOYUTU + self.kamera_x
                hy = event.y // KARO_BOYUTU + self.kamera_y
                self.yapi_yerlestir(hx, hy)
            return

        if self.pazar_panel:
            self.pazar_ui_tikla(event.x, event.y)
            return

        if self.menu_acik:
            self.menu_acik = False
            self.ciz()
            return

        if 780 <= event.x <= 890 and 10 <= event.y <= 35:
            self.menu_ac_kapa()
            return

        if event.y <= 42:
            return

        if self.icerde(event.x, event.y, 130, 575, 770, 645):
            yuva = self.envanter_yuvasi_bul(event.x, event.y)
            if yuva is not None:
                self.yuva_sec(yuva)
            return

        harita_x = event.x // KARO_BOYUTU + self.kamera_x
        harita_y = event.y // KARO_BOYUTU + self.kamera_y

        if not (0 <= harita_x < HARITA_GENISLIGI and 0 <= harita_y < HARITA_YUKSEKLIGI):
            return
        if self.harita[harita_y][harita_x] == SU:
            return

        musteri_px = (self.pazar_x - self.kamera_x) * KARO_BOYUTU
        musteri_py = (self.pazar_y - self.kamera_y) * KARO_BOYUTU
        if self.musteri_siparisi and self.icerde(event.x, event.y,
                                                  musteri_px-43, musteri_py+7,
                                                  musteri_px-3, musteri_py+48):
            self.musteri_arayuzu = True
            self.ciz()
            return

        kapi_turu = self.yapi_kapisini_bul(harita_x, harita_y)
        if kapi_turu is not None:
            self.yapi_kapisini_degistir(kapi_turu)
            return

        if self.hucre_posta_mi(harita_x, harita_y):
            self.hedefe_yuru(harita_x, harita_y, "posta", None)
            return

        if self.hucre_kuyu_mu(harita_x, harita_y):
            self.hedefe_yuru(harita_x, harita_y, "kuyu", None)
            return

        if self.hucre_pazar_mi(harita_x, harita_y):
            mesafe = abs(self.oyuncu_x - harita_x) + abs(self.oyuncu_y - harita_y)
            if mesafe <= 2:
                self.pazar_ac()
            else:
                self.hedefe_yuru(harita_x, harita_y, "pazar", (harita_x, harita_y))
            return

        h = self.hucrede_hayvan_var_mi(harita_x, harita_y)
        if h is not None:
            self.hedefe_yuru(harita_x, harita_y, "hayvan", h)
            return

        if self.hucrede_bitki_var_mi(harita_x, harita_y):
            self.hedefe_yuru(harita_x, harita_y, "bitki", (harita_x, harita_y))
            return

        if self.harita[harita_y][harita_x] == TOPRAK:
            self.hedefe_yuru(harita_x, harita_y, "tarim", (harita_x, harita_y))
            return

        if self.hucre_gecilir_mi(harita_x, harita_y):
            self.hedefe_yuru(harita_x, harita_y, "yuru", None)

    def hedefe_yuru(self, hedef_x, hedef_y, tip, hedef_obj):
        self.yurumeyi_durdur()
        mesafe = abs(self.oyuncu_x - hedef_x) + abs(self.oyuncu_y - hedef_y)
        if mesafe == 1 and tip != "yuru":
            if tip != "hayvan" or self.yapi_sinir_adimi_uygun_mu(
                    self.oyuncu_x, self.oyuncu_y, hedef_x, hedef_y):
                self.etkilesim_yap(tip, hedef_obj)
                return

        plan = self.yol_bul_hedefe(hedef_x, hedef_y, tip == "yuru")
        if not plan:
            if mesafe > 0 or tip != "yuru":
                if tip == "hayvan":
                    yapi_turu = "kumes" if hedef_obj.tur in KUMES_HAYVANLARI else "ahir"
                    if not self.yapi_kapilari[yapi_turu]:
                        self.bildir("Önce barınak kapısını açmalısın.")
                    else:
                        self.bildir("🚧 Buraya ulaşacak yol yok.")
                else:
                    self.bildir("🚧 Buraya ulaşacak yol yok.")
            self.ciz()
            return

        self.hedef_x = hedef_x
        self.hedef_y = hedef_y
        self.hedef_tip = tip
        self.hedef_hedef = hedef_obj
        self.hareket_plan = plan
        self.otomatik_hareket()

    def yol_bul_hedefe(self, hedef_x, hedef_y, hedef_gecilir):
        baslangic = (self.oyuncu_x, self.oyuncu_y)
        if hedef_gecilir and baslangic == (hedef_x, hedef_y):
            return []

        kuyruk = deque([baslangic])
        geldi = {baslangic: None}
        yonler = [(0, -1), (0, 1), (-1, 0), (1, 0)]
        varis = None

        while kuyruk:
            x, y = kuyruk.popleft()

            if hedef_gecilir:
                if (x, y) == (hedef_x, hedef_y):
                    varis = (x, y)
                    break
            else:
                if (abs(x - hedef_x) + abs(y - hedef_y) == 1
                        and self.yapi_sinir_adimi_uygun_mu(x, y, hedef_x, hedef_y)):
                    varis = (x, y)
                    break

            for dx, dy in yonler:
                nx, ny = x + dx, y + dy
                if not (0 <= nx < HARITA_GENISLIGI and 0 <= ny < HARITA_YUKSEKLIGI):
                    continue
                if (nx, ny) in geldi:
                    continue
                if hedef_gecilir:
                    if not self.adim_gecilir_mi(x, y, nx, ny):
                        continue
                else:
                    if (nx, ny) == (hedef_x, hedef_y):
                        continue
                    if not self.adim_gecilir_mi(x, y, nx, ny):
                        continue
                geldi[(nx, ny)] = (x, y)
                kuyruk.append((nx, ny))

        if varis is None:
            return []

        yol = []
        simdiki = varis
        while simdiki != baslangic:
            yol.append(simdiki)
            simdiki = geldi[simdiki]
        yol.reverse()
        return yol

    def otomatik_hareket(self):
        if not self.hareket_plan:
            self.hareket_zamanlayici = None
            self.hedefe_vardi()
            return

        sonraki_x, sonraki_y = self.hareket_plan.pop(0)
        if not self.adim_gecilir_mi(self.oyuncu_x, self.oyuncu_y, sonraki_x, sonraki_y):
            self.hareket_zamanlayici = None
            self.yurumeyi_durdur()
            self.ciz()
            return

        self.oyuncu_x = sonraki_x
        self.oyuncu_y = sonraki_y
        self.ciz()

        if self.hareket_plan:
            self.hareket_zamanlayici = self.root.after(120, self.otomatik_hareket)
        else:
            self.hareket_zamanlayici = None
            self.hedefe_vardi()

    def hedefe_vardi(self):
        tip, obj = self.hedef_tip, self.hedef_hedef
        hx, hy = self.hedef_x, self.hedef_y
        self.hedefi_temizle()
        if tip is not None and tip != "yuru":
            mesafe = abs(self.oyuncu_x - hx) + abs(self.oyuncu_y - hy)
            if mesafe <= 1:
                self.etkilesim_yap(tip, obj)
        self.ciz()

    # ---------------- ETKİLEŞİM ----------------
    def etkilesim_yap(self, tip, hedef_obj):
        if tip == "posta":
            self.mektup_acik = True
            if not self.mektup_odulu_alindi:
                if self.envanter_kapasitesi("Buğday Tohumu") >= 5:
                    self.mektup_odulu_alindi = True
                    self.envanter_ekle("Buğday Tohumu", "tohum", 5, sessiz=True)
        elif tip == "pazar":
            self.pazar_ac()
        elif tip == "kuyu":
            self.kabi_doldur()
        elif tip == "hayvan":
            self.hayvan_islem(hedef_obj)
        elif tip == "bitki":
            self.bitki_islem(hedef_obj)
        elif tip == "tarim":
            self.tohum_ek(hedef_obj)
        self.ciz()

    def kabi_doldur(self):
        esya = self.secili_esya()
        if not esya or esya["tur"] != "arac":
            self.bildir("ℹ️ Doldurmak için envanterden sulama kabını seç.")
        elif esya["su"] >= SU_KAPASITESI:
            self.bildir("💧 Sulama kabı zaten dolu.")
        else:
            esya["su"] = SU_KAPASITESI
            self.bildir(f"💧 Sulama kabı dolduruldu! ({SU_KAPASITESI}/{SU_KAPASITESI})")

    def bitki_islem(self, konum):
        bitki = self.bitkiler.get(konum)
        if not bitki:
            return

        if bitki.asama == OLGUN:
            if self.envanter_ekle(bitki.urun, "urun", 1) > 0:
                del self.bitkiler[konum]
                self.bildir(f"🌾 {bitki.urun} hasat edildi!")
            return

        esya = self.secili_esya()
        if not esya or esya["tur"] != "arac":
            self.bildir("⏳ Henüz olgunlaşmadı. Sulamak için sulama kabını seç.")
        elif bitki.sulanmis:
            self.bildir("💧 Zaten sulanmış.")
        elif esya["su"] <= 0:
            self.bildir("❌ Sulama kabı boş! Kuyudan doldur.")
        else:
            esya["su"] -= 1
            bitki.sulanmis = True
            self.bildir(f"💧 Bitki sulandı! Kalan su: {esya['su']}/{SU_KAPASITESI}")

    def tohum_ek(self, konum):
        tx, ty = konum
        esya = self.secili_esya()
        if konum in self.bitkiler:
            self.bildir("🌱 Burada zaten bitki var.")
        elif not esya or esya["tur"] != "tohum":
            if any(self.envanter_toplam(u["ad"]) > 0 for u in ALINABILIR_TOHUMLAR):
                self.bildir("ℹ️ Ekmek için envanterden tohumu seç.")
            else:
                self.bildir("❌ Tohum yok! Mektubu oku veya pazardan al.")
        else:
            urun = esya["ad"].removesuffix(" Tohumu")
            esya["miktar"] -= 1
            if esya["miktar"] <= 0:
                self.envanter[self.secili_yuva] = None
                self.secili_yuva = None
            self.bitkiler[konum] = Bitki(tx, ty, urun)
            self.bildir(f"🌱 {urun} tohumu ekildi!")

    def hayvan_islem(self, hayvan):
        self.hayvan_panel = hayvan
        self.ciz()

    def hayvan_varsayilan_isim(self, tur):
        tur_adi = HAYVAN_BILGILERI[tur]["ad"]
        while True:
            isim = f"{tur_adi} {self.hayvan_isim_sayaci}"
            self.hayvan_isim_sayaci += 1
            if all(h.isim.casefold() != isim.casefold() for h in self.hayvanlar):
                return isim

    def isim_penceresini_ac(self, hayvan):
        self.isim_duzenlenen_hayvan = hayvan
        self.isim_entry = tk.Entry(self.canvas, font=("Courier", 12), justify="center",
                                   bg="#fff8e1", fg="#2b1a0a", relief="solid", bd=2)
        self.isim_entry.bind("<Return>", lambda event: self.hayvan_ismini_kaydet())
        self.isim_entry.insert(0, hayvan.isim)
        self.ciz()
        self.isim_entry.focus_set()
        self.isim_entry.selection_range(0, tk.END)

    def isim_penceresini_kapat(self):
        if self.isim_entry:
            self.isim_entry.destroy()
        self.isim_entry = None
        self.isim_duzenlenen_hayvan = None
        self.ciz()

    def hayvan_ismini_kaydet(self):
        hayvan = self.isim_duzenlenen_hayvan
        if hayvan is None or self.isim_entry is None:
            return
        yeni_isim = self.isim_entry.get().strip()
        if not yeni_isim:
            self.bildir("Hayvanın ismi boş bırakılamaz.")
            self.isim_entry.focus_set()
            return
        if len(yeni_isim) > 16:
            self.bildir("Hayvan ismi en fazla 16 karakter olabilir.")
            self.isim_entry.focus_set()
            return
        if any(h is not hayvan and h.isim.casefold() == yeni_isim.casefold()
               for h in self.hayvanlar):
            self.bildir("Bu isim başka bir hayvan tarafından kullanılıyor. Lütfen farklı bir isim seç.")
            self.isim_entry.focus_set()
            return
        hayvan.isim = yeni_isim
        hayvan.isim_ozellestirildi = True
        self.bildir(f"Hayvanın yeni ismi: {yeni_isim}")
        self.isim_penceresini_kapat()

    def hayvani_besle(self, hayvan):
        if hayvan.urun_hazir or hayvan.beslendi:
            self.bildir("Bu üretim döngüsünde hayvan zaten beslendi.")
            self.ciz()
            return
        yem = HAYVAN_BESLENME[hayvan.tur]
        mevcut = self.envanter_toplam(yem["yiyecek"])
        if mevcut < yem["miktar"]:
            self.bildir(f"Yetersiz yem! {yem['miktar']} {yem['yiyecek']} gerekiyor; envanterde {mevcut} var.")
            self.ciz()
            return
        self.envanter_cikar(yem["yiyecek"], yem["miktar"])
        hayvan.beslendi = True
        hayvan.uretim_sayaci = 0
        self.bildir(f"{HAYVAN_BILGILERI[hayvan.tur]['ad']} beslendi.")
        self.ciz()

    def hayvandan_urun_topla(self, hayvan):
        if not hayvan.urun_hazir:
            return
        urun = HAYVAN_BILGILERI[hayvan.tur]["urun"]
        if self.envanter_ekle(urun, "urun", 1) > 0:
            hayvan.urun_hazir = False
            hayvan.beslendi = False
            hayvan.uretim_sayaci = 0
            self.bildir(f"{urun} toplandı! Hayvan yeniden beslenebilir.")
        self.ciz()

    def hayvan_panel_tikla(self, x, y):
        hayvan = self.hayvan_panel
        if hayvan is None:
            return
        if self.icerde(x, y, 590, 170, 640, 205):
            self.hayvan_panel = None
        elif self.icerde(x, y, 330, 242, 570, 280) and not hayvan.isim_ozellestirildi:
            self.isim_penceresini_ac(hayvan)
            return
        elif self.icerde(x, y, 330, 420, 570, 465):
            if hayvan.urun_hazir:
                self.hayvandan_urun_topla(hayvan)
            else:
                self.hayvani_besle(hayvan)
            return
        self.ciz()

    # ---------------- PAZAR UI ----------------
    @staticmethod
    def icerde(x, y, x1, y1, x2, y2):
        return x1 <= x <= x2 and y1 <= y <= y2

    def satilabilir_urunler(self):
        sonuc = []
        for ad in URUN_SATIS_FIYATLARI:
            miktar = self.envanter_toplam(ad)
            if miktar > 0:
                sonuc.append((ad, miktar, URUN_SATIS_FIYATLARI[ad]))
        return sonuc

    def acik_hayvanlar(self):
        liste = []
        if self.kumes_insa:
            for t in KUMES_HAYVANLARI:
                liste.append(t)
        if self.ahir_insa:
            for t in AHIR_HAYVANLARI:
                liste.append(t)
        return liste

    def yapi_yerlestirme_baslat(self, tur):
        bilgi = YAPI_BILGILERI[tur]
        if self.para < bilgi["maliyet"]:
            self.bildir("❌ Yeterli paran yok!")
            self.ciz()
            return
        self.pazar_panel = None
        self.yurumeyi_durdur()
        self.yapi_yerlestirme_turu = tur
        self.yapi_onizleme_konum = (self.kamera_x, self.kamera_y)
        self.ciz()

    def pazar_ui_tikla(self, x, y):
        if self.icerde(x, y, 720, 60, 785, 92):
            self.pazar_panel = None
            self.ciz()
            return True

        if self.pazar_panel == "ana":
            if self.icerde(x, y, 160, 180, 420, 280):
                self.pazar_panel = "sat"
                urunler = self.satilabilir_urunler()
                self.secili_sat_urun = urunler[0][0] if urunler else None
                self.sat_adet = 1
                self.ciz()
                return True
            if self.icerde(x, y, 480, 180, 740, 280):
                self.pazar_panel = "satinal"
                self.secili_al_urun = ALINABILIR_TOHUMLAR[0]["ad"]
                self.al_adet = 1
                self.ciz()
                return True
            if self.icerde(x, y, 270, 330, 630, 420):
                self.pazar_panel = "insa"
                acik = self.acik_hayvanlar()
                self.secili_hayvan = acik[0] if acik else None
                self.hayvan_adet = 1
                self.ciz()
                return True
            return self.icerde(x, y, 100, 50, 800, 600)

        if self.pazar_panel == "sat":
            urunler = self.satilabilir_urunler()
            for i, (ad, miktar, fiyat) in enumerate(urunler):
                y1 = 140 + i * 34
                y2 = y1 + 30
                if self.icerde(x, y, 130, y1, 520, y2):
                    self.secili_sat_urun = ad
                    self.sat_adet = 1
                    self.ciz()
                    return True
            if self.icerde(x, y, 540, 250, 585, 295):
                if self.secili_sat_urun:
                    self.sat_adet = max(1, self.sat_adet - 1)
                    self.ciz()
                return True
            if self.icerde(x, y, 675, 250, 720, 295):
                if self.secili_sat_urun:
                    maks = self.envanter_toplam(self.secili_sat_urun)
                    self.sat_adet = min(maks, self.sat_adet + 1)
                    self.ciz()
                return True
            if self.icerde(x, y, 540, 390, 720, 445):
                self.satis_onayla()
                return True
            if self.icerde(x, y, 130, 520, 250, 565):
                self.pazar_panel = "ana"
                self.ciz()
                return True
            return self.icerde(x, y, 100, 50, 800, 600)

        if self.pazar_panel == "satinal":
            for i, urun in enumerate(ALINABILIR_TOHUMLAR):
                y1 = 140 + i * 36
                y2 = y1 + 32
                if self.icerde(x, y, 130, y1, 520, y2):
                    self.secili_al_urun = urun["ad"]
                    self.al_adet = 1
                    self.ciz()
                    return True
            if self.icerde(x, y, 540, 250, 585, 295):
                self.al_adet = max(1, self.al_adet - 1)
                self.ciz()
                return True
            if self.icerde(x, y, 675, 250, 720, 295):
                self.al_adet += 1
                self.ciz()
                return True
            if self.icerde(x, y, 540, 390, 720, 445):
                self.satin_al_onayla()
                return True
            if self.icerde(x, y, 130, 520, 250, 565):
                self.pazar_panel = "ana"
                self.ciz()
                return True
            return self.icerde(x, y, 100, 50, 800, 600)

        if self.pazar_panel == "insa":
            if not self.kumes_insa and self.icerde(x, y, 130, 155, 350, 195):
                self.yapi_yerlestirme_baslat("kumes")
                return True
            if not self.ahir_insa and self.icerde(x, y, 450, 155, 670, 195):
                self.yapi_yerlestirme_baslat("ahir")
                return True

            acik = self.acik_hayvanlar()
            for i, tur in enumerate(acik):
                y1 = 205 + i * 48
                y2 = y1 + 42
                if self.icerde(x, y, 130, y1, 500, y2):
                    self.secili_hayvan = tur
                    self.hayvan_adet = 1
                    self.ciz()
                    return True

            if self.icerde(x, y, 540, 310, 585, 355):
                self.hayvan_adet = max(1, self.hayvan_adet - 1)
                self.ciz()
                return True
            if self.icerde(x, y, 675, 310, 720, 355):
                self.hayvan_adet += 1
                self.ciz()
                return True
            if self.icerde(x, y, 540, 415, 720, 465):
                self.hayvan_al_onayla()
                return True
            if self.icerde(x, y, 130, 520, 250, 565):
                self.pazar_panel = "ana"
                self.ciz()
                return True
            return self.icerde(x, y, 100, 50, 800, 600)

        return False

    def satis_onayla(self):
        if not self.secili_sat_urun:
            self.bildir("⚠️ Önce satılacak ürün seç!")
            self.ciz()
            return
        mevcut = self.envanter_toplam(self.secili_sat_urun)
        if self.sat_adet <= 0 or self.sat_adet > mevcut:
            self.bildir("⚠️ Yetersiz ürün miktarı!")
            self.ciz()
            return
        self.envanter_cikar(self.secili_sat_urun, self.sat_adet)
        kazanc = self.sat_adet * URUN_SATIS_FIYATLARI[self.secili_sat_urun]
        self.para += kazanc
        self.bildir(f"💰 {self.sat_adet} {self.secili_sat_urun} satıldı: +{kazanc} TL")
        self.sat_adet = 1
        if self.envanter_toplam(self.secili_sat_urun) == 0:
            urunler = self.satilabilir_urunler()
            self.secili_sat_urun = urunler[0][0] if urunler else None
        self.ciz()

    def satin_al_onayla(self):
        urun = None
        for t in ALINABILIR_TOHUMLAR:
            if t["ad"] == self.secili_al_urun:
                urun = t
                break
        if not urun:
            self.bildir("⚠️ Önce ürün seç!")
            self.ciz()
            return
        toplam = urun["fiyat"] * self.al_adet
        if self.para < toplam:
            self.bildir("❌ Yeterli paran yok!")
            self.ciz()
            return
        if self.envanter_kapasitesi(urun["ad"]) < self.al_adet:
            self.bildir("⚠️ Envanterde yeterli yer yok!")
            self.ciz()
            return
        self.para -= toplam
        self.envanter_ekle(urun["ad"], urun["tur"], self.al_adet)
        self.bildir(f"🛒 {self.al_adet} {urun['ad']} alındı (-{toplam} TL)")
        self.ciz()

    def hayvan_al_onayla(self):
        if not self.secili_hayvan:
            self.bildir("⚠️ Önce hayvan türü seç!")
            self.ciz()
            return
        bilgi = HAYVAN_BILGILERI[self.secili_hayvan]
        toplam = bilgi["fiyat"] * self.hayvan_adet
        if self.para < toplam:
            self.bildir("❌ Yeterli paran yok!")
            self.ciz()
            return
        if self.secili_hayvan in KUMES_HAYVANLARI and not self.kumes_insa:
            self.bildir("❌ Önce Kümes inşa etmelisin!")
            self.ciz()
            return
        if self.secili_hayvan in AHIR_HAYVANLARI and not self.ahir_insa:
            self.bildir("❌ Önce Ahır inşa etmelisin!")
            self.ciz()
            return
        eklenen = 0
        for _ in range(self.hayvan_adet):
            yer = self.hayvan_icin_yer_bul(self.secili_hayvan)
            if yer is None:
                break
            isim = self.hayvan_varsayilan_isim(self.secili_hayvan)
            self.hayvanlar.append(Hayvan(yer[0], yer[1], self.secili_hayvan, isim))
            eklenen += 1
        self.para -= eklenen * bilgi["fiyat"]
        if eklenen < self.hayvan_adet:
            self.bildir(f"⚠️ Yer kalmadı! {eklenen} {bilgi['ad']} alındı.")
        else:
            self.bildir(f"🐄 {eklenen} {bilgi['ad']} satın alındı!")
        self.ciz()

    def hayvan_icin_yer_bul(self, hayvan_turu):
        """Hayvanı barınağın avlusuna sol üstten başlayarak yerleştir."""
        yapi_turu = "kumes" if hayvan_turu in KUMES_HAYVANLARI else "ahir"
        konum = self.yapilar[yapi_turu]
        if konum is None:
            return None
        bilgi = YAPI_BILGILERI[yapi_turu]
        x, y = konum
        pad = bilgi["pad"]
        sol, ust = x - pad, y - pad
        sag = x + bilgi["genislik"] - 1 + pad
        alt = y + bilgi["yukseklik"] - 1 + pad

        # Çitler hücre kenarlarında durur; avlunun dokuz karesi de kullanılabilir.
        for hy in range(ust, alt + 1):
            for hx in range(sol, sag + 1):
                if not (0 <= hx < HARITA_GENISLIGI and 0 <= hy < HARITA_YUKSEKLIGI):
                    continue
                if self.harita[hy][hx] not in (CIM, CAYIR):
                    continue
                if self.hucre_gecilir_mi(hx, hy) and (hx, hy) != (self.oyuncu_x, self.oyuncu_y):
                    return hx, hy
        return None

    # ---------------- ZAMAN ----------------
    def bitkileri_buyut(self):
        for bitki in list(self.bitkiler.values()):
            if not bitki.sulanmis:
                continue
            bitki.buyume_sayaci += 1
            esik = EKIN_BILGILERI[bitki.urun]["adim"]
            if bitki.buyume_sayaci >= esik:
                bitki.buyu()
                bitki.buyume_sayaci = 0
                bitki.sulanmis = False
        self.ciz()
        self.buyume_zamanlayici = self.root.after(3000, self.bitkileri_buyut)

    def zaman_ilerle(self):
        self.saat += 1
        gecen_saat = (self.gun - 1) * 18 + self.saat - 6
        if self.musteri_siparisi is None and gecen_saat - self.son_musteri_saati >= 4:
            mevcut_urunler = [ad for ad in EKIN_BILGILERI if self.envanter_toplam(ad) > 0]
            if mevcut_urunler:
                secilen = random.choice(mevcut_urunler)
                miktar = random.randint(1, min(3, self.envanter_toplam(secilen)))
                self.musteri_siparisi = {"urun": secilen, "miktar": miktar}
                self.son_musteri_saati = gecen_saat
                self.bildir(f"Müşteri geldi! {miktar} {secilen} istiyor. Tezgâhtaki müşteriye tıkla!")
        for h in self.hayvanlar:
            if h.beslendi and not h.urun_hazir:
                h.uretim_sayaci += 1
                if h.uretim_sayaci >= HAYVAN_BESLENME[h.tur]["sure"]:
                    h.urun_hazir = True
        if self.saat >= 24:
            self.saat = 6
            self.gun += 1
            self.mevsim_sayaci += 1
            if self.mevsim_sayaci >= 3:
                self.mevsim_sayaci = 0
                sira = ["İlkbahar", "Yaz", "Sonbahar", "Kış"]
                self.mevsim = sira[(sira.index(self.mevsim) + 1) % 4]
        if self.saat == 6:
            self.bildir("Gün doğuyor. Yeni bir gün başladı!")
        elif self.saat == 17:
            self.bildir("Gün batımı. Akşam ışığı çiftliğe vuruyor.")
        elif self.saat == 20:
            self.bildir("Gece oldu. Çiftlik dinlenmeye geçiyor.")
        self.ciz()
        self.zaman_zamanlayici = self.root.after(10000, self.zaman_ilerle)

    def saat_str(self):
        saat_str = f"{self.saat:02d}:00"
        if 6 <= self.saat < 8:
            donem = "Gün Doğumu"
        elif 17 <= self.saat < 20:
            donem = "Gün Batımı"
        elif self.saat >= 20 or self.saat < 6:
            donem = "Gece"
        elif 8 <= self.saat < 12:
            donem = "Sabah"
        else:
            donem = "Öğle"
        return f"{donem} {saat_str}"

    # ---------------- ÇİZİM ----------------
    def yapilari_ciz(self):
        for tur, konum in self.yapilar.items():
            if konum is None:
                continue
            x, y = konum
            bilgi = YAPI_BILGILERI[tur]
            pad = bilgi["pad"]
            sol = (x - pad - self.kamera_x) * KARO_BOYUTU
            ust = (y - pad - self.kamera_y) * KARO_BOYUTU
            sag = (x + bilgi["genislik"] + pad - self.kamera_x) * KARO_BOYUTU
            alt = (y + bilgi["yukseklik"] + pad - self.kamera_y) * KARO_BOYUTU
            ic_renk = "#789b4a" if tur == "kumes" else "#9a8351"
            cit_renk = "#a34f35" if tur == "kumes" else "#68452e"
            direk_renk = "#cf7650" if tur == "kumes" else "#98704a"
            self.canvas.create_rectangle(sol, ust, sag, alt, fill=ic_renk, outline="")
            # İç zemini küçük ot tutamlarıyla zenginleştir; konuma bağlı olduğu
            # için her çizimde aynı yerde kalır.
            ic_sol, ic_ust = sol + 10, ust + 10
            ic_sag, ic_alt = sag - 10, alt - 10
            if ic_sag > ic_sol and ic_alt > ic_ust:
                for gy in range(ic_ust + 12, ic_alt - 4, 22):
                    for gx in range(ic_sol + 12, ic_sag - 4, 27):
                        motif = ((gx * 31 + gy * 17 + x * 7 + y * 13) % 5)
                        if motif == 0:
                            self.canvas.create_rectangle(gx, gy, gx + 3, gy + 5,
                                                         fill="#a5b85a", outline="")
                            self.canvas.create_rectangle(gx - 3, gy + 2, gx, gy + 4,
                                                         fill="#bfd06b", outline="")
                        elif motif == 1:
                            self.canvas.create_rectangle(gx, gy, gx + 2, gy + 3,
                                                         fill="#d5c879", outline="")
                # Az sayıda çiçekli çalı, merayı referanstaki canlı piksel
                # sanatına yaklaştırır; aralıklı yerleşim hayvanları görünür tutar.
                for by in range(ic_ust + 24, ic_alt - 20, 76):
                    for bx in range(ic_sol + 24, ic_sag - 24, 92):
                        secim = ((bx * 19 + by * 23 + x * 11 + y * 5) % 4)
                        if secim == 0:
                            self.canvas.create_oval(bx - 10, by + 8, bx + 11, by + 13,
                                                    fill="#52623a", outline="")
                            self.canvas.create_rectangle(bx - 9, by, bx + 8, by + 10,
                                                         fill="#23743a", outline="#18532d")
                            self.canvas.create_rectangle(bx - 5, by - 4, bx + 11, by + 6,
                                                         fill="#319447", outline="")
                            for fx, fy in ((bx - 5, by - 2), (bx + 5, by + 2), (bx, by + 6)):
                                self.canvas.create_rectangle(fx, fy, fx + 3, fy + 3,
                                                             fill="#f3c7dc", outline="")
            # Kümes ve ahırın içine yemlik ve su teknesi ekle.
            tekne_x, tekne_y = sag - 47, ust + 24
            tekne_renk = "#567f9b" if tur == "kumes" else "#95663c"
            self.canvas.create_rectangle(tekne_x, tekne_y, tekne_x + 30, tekne_y + 10,
                                         fill="#4e3827", outline="#36271e", width=1)
            self.canvas.create_rectangle(tekne_x + 2, tekne_y + 2, tekne_x + 28, tekne_y + 7,
                                         fill=tekne_renk, outline="")
            for yem_x in range(tekne_x + 5, tekne_x + 26, 7):
                self.canvas.create_rectangle(yem_x, tekne_y + 3, yem_x + 3, tekne_y + 5,
                                             fill="#e6c46d", outline="")
            orta = (sol + sag) // 2
            # Ahşap çitlere aydınlık üst kenar, hacimli bir görünüm verir.
            self.canvas.create_line(sol, ust, sag, ust, fill=cit_renk, width=5)
            self.canvas.create_line(sol + 2, ust - 2, sag - 2, ust - 2, fill="#d39a5a", width=1)
            self.canvas.create_line(sol, ust, sol, alt, fill=cit_renk, width=5)
            self.canvas.create_line(sag, ust, sag, alt, fill=cit_renk, width=5)
            if self.yapi_kapilari[tur]:
                self.canvas.create_line(sol, alt, orta, alt - 22, fill=cit_renk, width=5)
                self.canvas.create_line(sag, alt, orta, alt - 22, fill=cit_renk, width=5)
            else:
                self.canvas.create_line(sol, alt, sag, alt, fill=cit_renk, width=5)
            for px in range(sol, sag + 1, KARO_BOYUTU):
                self.canvas.create_rectangle(px - 3, ust - 5, px + 3, ust + 5,
                                             fill=direk_renk, outline="#4e2b17")
                self.canvas.create_rectangle(px - 3, alt - 5, px + 3, alt + 5,
                                             fill=direk_renk, outline="#4e2b17")
            for py in range(ust, alt + 1, KARO_BOYUTU):
                self.canvas.create_rectangle(sol - 5, py - 3, sol + 5, py + 3,
                                             fill=direk_renk, outline="#4e2b17")
                self.canvas.create_rectangle(sag - 5, py - 3, sag + 5, py + 3,
                                             fill=direk_renk, outline="#4e2b17")
            self.canvas.create_rectangle(orta - 25, alt + 3, orta + 25, alt + 20,
                                         fill="#4e2b17", outline=direk_renk)
            self.canvas.create_text(orta, alt + 11,
                                    text="AÇIK" if self.yapi_kapilari[tur] else "KAPALI",
                                    fill="#fff8e1", font=("Courier", 6, "bold"))

    def yapi_yerlestirme_ciz(self):
        tur = self.yapi_yerlestirme_turu
        self.canvas.create_rectangle(10, 48, 490, 78, fill="#1e1e1e", outline="#ffcc00", width=2)
        self.canvas.create_text(20, 63,
                                text=f"{YAPI_BILGILERI[tur]['ad']} yerleştir: yeşil alan uygun, sağ tık/İPTAL vazgeç",
                                fill="#ffdd88", font=("Courier", 9, "bold"), anchor="w")
        self.canvas.create_rectangle(775, 45, 890, 78, fill="#8b0000", outline="#ffcc00", width=2)
        self.canvas.create_text(832, 62, text="İPTAL", fill="white", font=("Courier", 10, "bold"))
        if self.yapi_onizleme_konum is None:
            return
        x, y = self.yapi_onizleme_konum
        uygun = self.yapi_yeri_uygun_mu(tur, x, y)
        renk = "#36d64a" if uygun else "#ed3030"
        for hx, hy in self.yapi_alan_hucreleri(tur, x, y):
            ex = (hx - self.kamera_x) * KARO_BOYUTU
            ey = (hy - self.kamera_y) * KARO_BOYUTU
            self.canvas.create_rectangle(ex + 1, ey + 1, ex + KARO_BOYUTU - 1, ey + KARO_BOYUTU - 1,
                                         fill=renk, stipple="gray50", outline=renk, width=2)

    def hayvan_sprite_ciz(self, x, y, tur, urun_hazir=False):
        c = self.canvas
        # Her çağrıda kullanılan ortak, belirgin piksel-art hayvan çizimleri.
        c.create_rectangle(x+7, y+36, x+38, y+40, fill="#35502b", outline="")
        if tur == HAYVAN_TAVUK:
            c.create_polygon(x+5,y+25,x+1,y+18,x+13,y+24,x+17,y+31,fill="#a96a39",outline="#603820",width=2)
            c.create_oval(x+7,y+16,x+32,y+35,fill="#fff4d7",outline="#69452c",width=2)
            c.create_oval(x+24,y+8,x+39,y+24,fill="#fff4d7",outline="#69452c",width=2)
            c.create_oval(x+12,y+21,x+25,y+31,fill="#e9d2a4",outline="#c3a879")
            c.create_polygon(x+27,y+8,x+28,y+2,x+32,y+7,x+36,y+2,x+37,y+9,fill="#d84539",outline="#872b27",width=1)
            c.create_polygon(x+38,y+15,x+46,y+18,x+38,y+21,fill="#f0b52f",outline="#80551b")
            c.create_rectangle(x+34,y+13,x+36,y+15,fill="#241d18",outline="")
            c.create_rectangle(x+13,y+33,x+16,y+38,fill="#c77b24",outline="")
            c.create_rectangle(x+27,y+33,x+30,y+38,fill="#c77b24",outline="")
            c.create_rectangle(x+10,y+38,x+19,y+40,fill="#f0b52f",outline="")
            c.create_rectangle(x+25,y+38,x+34,y+40,fill="#f0b52f",outline="")
        elif tur == HAYVAN_ORDEK:
            c.create_oval(x+4,y+17,x+34,y+35,fill="#9b5a2e",outline="#49301d",width=2)
            c.create_polygon(x+8,y+23,x+20,y+19,x+30,y+27,x+19,y+31,fill="#c58343",outline="")
            c.create_rectangle(x+28,y+13,x+34,y+24,fill="#23653d",outline="#244c2d")
            c.create_oval(x+26,y+6,x+40,y+20,fill="#287849",outline="#244c2d",width=2)
            c.create_rectangle(x+29,y+9,x+37,y+12,fill="#68ae5e",outline="")
            c.create_rectangle(x+38,y+14,x+47,y+18,fill="#edb936",outline="#80551b")
            c.create_rectangle(x+34,y+11,x+36,y+13,fill="#211b17",outline="")
            c.create_rectangle(x+12,y+34,x+17,y+38,fill="#d98e24",outline="")
            c.create_rectangle(x+27,y+34,x+32,y+38,fill="#d98e24",outline="")
        elif tur == HAYVAN_HINDI:
            for i,col in enumerate(("#a94737","#d58a32","#e2bd4d","#65894a","#73517f")):
                c.create_oval(x+i*4,y+10-(i%2)*3,x+17+i*4,y+30+(i%2)*3,fill=col,outline="#513322",width=1)
            c.create_oval(x+8,y+18,x+34,y+36,fill="#76513a",outline="#49301d",width=2)
            c.create_oval(x+26,y+9,x+40,y+23,fill="#96613e",outline="#49301d",width=2)
            c.create_oval(x+29,y+4,x+37,y+13,fill="#c9433b",outline="#792722",width=1)
            c.create_polygon(x+39,y+14,x+47,y+17,x+39,y+20,fill="#e5ad35",outline="#80551b")
            c.create_rectangle(x+35,y+12,x+37,y+14,fill="#201a16",outline="")
            c.create_rectangle(x+14,y+34,x+18,y+39,fill="#b9792d",outline="")
            c.create_rectangle(x+28,y+34,x+32,y+39,fill="#b9792d",outline="")
        elif tur == HAYVAN_INEK:
            c.create_rectangle(x+7,y+16,x+34,y+33,fill="#ffe6a3",outline="#59351f",width=2)
            c.create_polygon(x+10,y+17,x+19,y+17,x+19,y+24,x+13,y+25,x+9,y+22,fill="#75452b",outline="")
            c.create_polygon(x+23,y+24,x+32,y+22,x+33,y+29,x+27,y+31,x+22,y+29,fill="#75452b",outline="")
            c.create_rectangle(x+7,y+25,x+11,y+29,fill="#75452b",outline="")
            c.create_rectangle(x+10,y+32,x+15,y+40,fill="#f4d47c",outline="#714b2b")
            c.create_rectangle(x+20,y+32,x+25,y+40,fill="#f4d47c",outline="#714b2b")
            c.create_rectangle(x+30,y+31,x+35,y+39,fill="#f4d47c",outline="#714b2b")
            c.create_rectangle(x+29,y+12,x+37,y+25,fill="#ffe6a3",outline="#59351f",width=2)
            c.create_oval(x+33,y+7,x+46,y+22,fill="#ffe6a3",outline="#59351f",width=2)
            c.create_polygon(x+34,y+10,x+31,y+4,x+38,y+9,fill="#fff0bd",outline="#59351f")
            c.create_polygon(x+42,y+10,x+47,y+4,x+45,y+13,fill="#fff0bd",outline="#59351f")
            c.create_oval(x+42,y+16,x+49,y+23,fill="#e9908a",outline="#78483a")
            c.create_rectangle(x+39,y+12,x+43,y+17,fill="#241710",outline="")
            c.create_rectangle(x+39,y+12,x+40,y+13,fill="#fff4cf",outline="")
            c.create_line(x+8,y+17,x+2,y+22,fill="#65452c",width=2)
            c.create_rectangle(x+17,y+34,x+23,y+39,fill="#df8c9a",outline="#8d4d58")
        elif tur == HAYVAN_KOYUN:
            # Round, cloudlike fleece and a soft pink face make the lamb read as cute at game scale.
            c.create_oval(x+7,y+17,x+36,y+37,fill="#fffaf0",outline="#a9977e",width=2)
            for ox,oy,r,col in ((8,19,9,"#fffdf5"),(15,14,10,"#fffdf5"),(24,16,10,"#fffaf0"),(29,23,9,"#f8f0e2"),(18,26,10,"#fffdf5"),(9,28,8,"#f8f0e2")):
                c.create_oval(x+ox,y+oy,x+ox+r,y+oy+r,fill=col,outline="#c9bba5",width=1)
            c.create_oval(x+29,y+19,x+43,y+32,fill="#f1c9b8",outline="#805f52",width=2)
            c.create_oval(x+27,y+19,x+33,y+24,fill="#f6d8c9",outline="#a77d6c")
            c.create_oval(x+39,y+19,x+45,y+24,fill="#f6d8c9",outline="#a77d6c")
            c.create_oval(x+34,y+22,x+37,y+25,fill="#30231f",outline="")
            c.create_oval(x+40,y+22,x+43,y+25,fill="#30231f",outline="")
            c.create_oval(x+37,y+26,x+40,y+29,fill="#b66f71",outline="")
            c.create_oval(x+31,y+27,x+34,y+29,fill="#e99591",outline="")
            c.create_oval(x+42,y+27,x+45,y+29,fill="#e99591",outline="")
            for lx in (11,20,29,34): c.create_rectangle(x+lx,y+34,x+lx+4,y+39,fill="#665344",outline="")
        else:
            # Gentle cream coat, rounded muzzle, little horns and a tiny beard.
            c.create_oval(x+7,y+19,x+36,y+36,fill="#d9bd98",outline="#594431",width=2)
            c.create_oval(x+12,y+17,x+31,y+32,fill="#ead5b7",outline="#b99a73")
            c.create_oval(x+29,y+16,x+44,y+31,fill="#f0d8bd",outline="#594431",width=2)
            c.create_polygon(x+31,y+16,x+27,y+8,x+35,y+13,x+36,y+18,fill="#dfc39d",outline="#594431",width=2)
            c.create_polygon(x+40,y+15,x+45,y+7,x+44,y+18,fill="#dfc39d",outline="#594431",width=2)
            c.create_oval(x+33,y+8,x+37,y+14,fill="#d3ad65",outline="#76552d",width=1)
            c.create_oval(x+41,y+8,x+45,y+14,fill="#d3ad65",outline="#76552d",width=1)
            c.create_oval(x+40,y+21,x+47,y+27,fill="#efb8ae",outline="#8a5d50")
            c.create_oval(x+35,y+20,x+38,y+23,fill="#30231f",outline="")
            c.create_oval(x+41,y+20,x+44,y+23,fill="#30231f",outline="")
            c.create_oval(x+32,y+24,x+35,y+26,fill="#e99591",outline="")
            c.create_oval(x+43,y+24,x+46,y+26,fill="#e99591",outline="")
            c.create_polygon(x+39,y+28,x+43,y+28,x+41,y+34,fill="#b78f6b",outline="#594431")
            for lx in (12,20,29,34): c.create_rectangle(x+lx,y+33,x+lx+4,y+39,fill="#594431",outline="")
            c.create_line(x+8,y+23,x+3,y+20,fill="#594431",width=2)
        if urun_hazir:
            c.create_oval(x+1,y+1,x+17,y+17,fill="#fff4cf",outline="#a57936",width=2)
            c.create_rectangle(x+6,y+5,x+12,y+12,fill="#f4d875",outline="")

    def ciftci_sprite_ciz(self, x, y):
        c=self.canvas
        c.create_oval(x+5,y+32,x+36,y+39,fill="#35502b",outline="")
        # Saç, yüz, şapka gölgesi ve geniş kenarlı hasır şapka
        c.create_rectangle(x+12,y+11,x+30,y+22,fill="#684126",outline="#39271c")
        c.create_rectangle(x+15,y+13,x+29,y+24,fill="#efbd87",outline="#895a3b")
        c.create_rectangle(x+18,y+18,x+20,y+20,fill="#33201c",outline="")
        c.create_rectangle(x+25,y+18,x+27,y+20,fill="#33201c",outline="")
        c.create_rectangle(x+20,y+22,x+25,y+24,fill="#b96c58",outline="")
        c.create_rectangle(x+8,y+10,x+33,y+14,fill="#9b6634",outline="#51351e",width=2)
        c.create_rectangle(x+13,y+4,x+29,y+11,fill="#c79548",outline="#63451f",width=2)
        c.create_rectangle(x+14,y+7,x+28,y+9,fill="#e2b95f",outline="")
        # Mavi iş gömleği, askılar ve botlar
        c.create_polygon(x+13,y+24,x+28,y+24,x+33,y+34,x+9,y+34,fill="#477e91",outline="#263f46",width=2)
        c.create_rectangle(x+18,y+24,x+22,y+33,fill="#e6d4a6",outline="")
        c.create_rectangle(x+10,y+25,x+14,y+31,fill="#477e91",outline="")
        c.create_rectangle(x+28,y+25,x+32,y+31,fill="#477e91",outline="")
        c.create_rectangle(x+13,y+33,x+19,y+38,fill="#573a2a",outline="")
        c.create_rectangle(x+23,y+33,x+29,y+38,fill="#573a2a",outline="")

    def ciz(self):
        self.canvas.delete("all")

        self.kamera_x = self.oyuncu_x - KAMERA_GENISLIGI // 2
        self.kamera_y = self.oyuncu_y - KAMERA_YUKSEKLIGI // 2
        self.kamera_x = max(0, min(self.kamera_x, HARITA_GENISLIGI - KAMERA_GENISLIGI))
        self.kamera_y = max(0, min(self.kamera_y, HARITA_YUKSEKLIGI - KAMERA_YUKSEKLIGI))

        for sy in range(KAMERA_YUKSEKLIGI):
            for sx in range(KAMERA_GENISLIGI):
                harita_x = sx + self.kamera_x
                harita_y = sy + self.kamera_y
                if 0 <= harita_x < HARITA_GENISLIGI and 0 <= harita_y < HARITA_YUKSEKLIGI:
                    tip = self.harita[harita_y][harita_x]
                    renk = RENKLER[tip]
                    if tip in (CIM, KUYU):
                        renk = MEVSIM_RENKLERI[self.mevsim]
                    x1 = sx * KARO_BOYUTU
                    y1 = sy * KARO_BOYUTU
                    self.canvas.create_rectangle(
                        x1, y1, x1 + KARO_BOYUTU, y1 + KARO_BOYUTU,
                        fill=renk, outline=""
                    )
                    # Deterministic, sparse pixel-art ground details; stable across redraws.
                    seed = ((harita_x * 73856093) ^ (harita_y * 19349663)) & 0xffffffff
                    if tip in (CIM, KUYU):
                        shadow, highlight = MEVSIM_DETAY_RENKLERI[self.mevsim]
                        dx, dy = seed % 29 + 5, (seed >> 5) % 29 + 5
                        self.canvas.create_rectangle(x1 + dx, y1 + dy, x1 + dx + 3, y1 + dy + 1,
                                                     fill=shadow if seed % 2 else highlight, outline="")
                        if seed % 5 == 0:
                            self.canvas.create_rectangle(x1 + (seed >> 9) % 32 + 3,
                                                         y1 + (seed >> 14) % 32 + 3,
                                                         x1 + (seed >> 9) % 32 + 5,
                                                         y1 + (seed >> 14) % 32 + 5,
                                                         fill=highlight, outline="")
                        if seed % 3 == 0:
                            gx, gy = (seed >> 18) % 28 + 5, (seed >> 23) % 28 + 5
                            self.canvas.create_rectangle(x1+gx, y1+gy, x1+gx+2, y1+gy+5, fill=shadow, outline="")
                            self.canvas.create_rectangle(x1+gx-3, y1+gy+1, x1+gx, y1+gy+3, fill=highlight, outline="")
                    elif tip == TOPRAK:
                        # Warm furrows with alternating highlights create a tiled pixel texture.
                        for row_y in (9, 20, 31):
                            self.canvas.create_rectangle(x1 + 4, y1 + row_y, x1 + 35, y1 + row_y + 2,
                                                         fill="#633d18", outline="")
                            self.canvas.create_rectangle(x1 + 4, y1 + row_y + 3, x1 + 35, y1 + row_y + 4,
                                                         fill="#b07a45", outline="")
                    elif tip == SU:
                        wave_x = 5 + ((seed >> 4) % 20)
                        self.canvas.create_rectangle(x1 + wave_x, y1 + 10, x1 + wave_x + 9, y1 + 12,
                                                     fill="#8fd0f0", outline="")
                        if seed % 3 == 0:
                            self.canvas.create_rectangle(x1 + 8, y1 + 27, x1 + 16, y1 + 29,
                                                         fill="#255677", outline="")

        # Bahçeyi çevreleyen ağaçlar, küçük çiçek kümeleri ve taşlı patika.
        for tx, ty, scale in [(6, 1, 1), (20, 2, 1), (23, 7, 1),
                              (2, 13, 1), (5, 17, 1), (15, 17, 1), (23, 17, 1), (19, 10, 1)]:
            sx, sy = (tx-self.kamera_x)*KARO_BOYUTU, (ty-self.kamera_y)*KARO_BOYUTU
            if -48 <= sx < PENCERE_GENISLIGI and -48 <= sy < PENCERE_YUKSEKLIGI:
                self.canvas.create_rectangle(sx+18, sy+26, sx+25, sy+40, fill="#704523", outline="#4a2c19")
                self.canvas.create_oval(sx+1, sy+7, sx+25, sy+31, fill="#20592d", outline="#173f25", width=2)
                self.canvas.create_oval(sx+15, sy+1, sx+39, sy+29, fill="#2e7436", outline="#173f25", width=2)
                self.canvas.create_oval(sx+7, sy+4, sx+31, sy+28, fill="#39883b", outline="")
                self.canvas.create_rectangle(sx+8, sy+11, sx+15, sy+17, fill="#53a449", outline="")
                self.canvas.create_rectangle(sx+26, sy+8, sx+33, sy+14, fill="#4b9945", outline="")
                self.canvas.create_rectangle(sx+17, sy+18, sx+23, sy+23, fill="#77b94c", outline="")
        for fx, fy in [(1,5),(7,4),(16,2),(21,6),(4,11),(7,14),(15,13),(22,12),(9,17),(18,7)]:
            sx, sy = (fx-self.kamera_x)*KARO_BOYUTU, (fy-self.kamera_y)*KARO_BOYUTU
            if 0 <= sx < PENCERE_GENISLIGI-8 and 0 <= sy < PENCERE_YUKSEKLIGI-8:
                self.canvas.create_rectangle(sx+19, sy+20, sx+22, sy+27, fill="#36752d", outline="")
                self.canvas.create_rectangle(sx+14, sy+17, sx+19, sy+21, fill="#f5d84f", outline="")
                self.canvas.create_rectangle(sx+22, sy+16, sx+27, sy+21, fill="#e9788d", outline="")
                self.canvas.create_rectangle(sx+18, sy+14, sx+23, sy+19, fill="#fff0b0", outline="")

        # Çiftlik evi: kiremit çatı, ahşap cephe, pencere ve kapı.
        hx, hy = (12-self.kamera_x)*KARO_BOYUTU, (3-self.kamera_y)*KARO_BOYUTU
        if -150 <= hx < PENCERE_GENISLIGI and -120 <= hy < PENCERE_YUKSEKLIGI:
            self.canvas.create_rectangle(hx+3, hy+20, hx+77, hy+70, fill="#c98c50", outline="#633a22", width=3)
            self.canvas.create_polygon(hx-3,hy+24,hx+40,hy-10,hx+83,hy+24, fill="#98452c", outline="#55281e", width=3)
            for yy in (30,42,54,65):
                self.canvas.create_line(hx+7,hy+yy,hx+73,hy+yy,fill="#e3ad6d",width=2)
            self.canvas.create_rectangle(hx+31,hy+44,hx+49,hy+70,fill="#754126",outline="#432519",width=2)
            self.canvas.create_rectangle(hx+11,hy+34,hx+25,hy+47,fill="#8ed4dc",outline="#633a22",width=2)
            self.canvas.create_rectangle(hx+56,hy+34,hx+69,hy+47,fill="#8ed4dc",outline="#633a22",width=2)

        px = (self.posta_x - self.kamera_x) * KARO_BOYUTU
        py = (self.posta_y - self.kamera_y) * KARO_BOYUTU
        if -KARO_BOYUTU <= px < PENCERE_GENISLIGI and -KARO_BOYUTU <= py < PENCERE_YUKSEKLIGI:
            self.canvas.create_rectangle(px + 8, py + 12, px + 32, py + 34, fill="#a0522d", outline="#3b1f0b", width=2)
            self.canvas.create_rectangle(px + 14, py + 4, px + 26, py + 14, fill="#c0c0c0", outline="#333", width=1)
            self.canvas.create_text(px + 20, py + 23, text="✉", fill="white", font=("Arial", 12, "bold"))
            self.canvas.create_rectangle(px-1, py+35, px+41, py+47, fill="#5b3421", outline="#2d1c12")
            self.canvas.create_text(px+20, py+41, text="POSTA", fill="#fff1c9", font=("Courier",7,"bold"))

        px = (self.kuyu_x - self.kamera_x) * KARO_BOYUTU
        py = (self.kuyu_y - self.kamera_y) * KARO_BOYUTU
        if -KARO_BOYUTU <= px < PENCERE_GENISLIGI and -KARO_BOYUTU <= py < PENCERE_YUKSEKLIGI:
            self.canvas.create_oval(px + 3, py + 3, px + 37, py + 37, fill="#9e9e9e", outline="#424242", width=2)
            self.canvas.create_oval(px + 10, py + 10, px + 30, py + 30, fill="#1e88e5", outline="#0d47a1")
            self.canvas.create_text(px + 20, py + 20, text="KUYU", fill="white", font=("Courier", 7, "bold"))

        px = (self.pazar_x - self.kamera_x) * KARO_BOYUTU
        py = (self.pazar_y - self.kamera_y) * KARO_BOYUTU
        if -KARO_BOYUTU <= px < PENCERE_GENISLIGI and -KARO_BOYUTU <= py < PENCERE_YUKSEKLIGI:
            # Kırmızı-beyaz tenteli, ürün kasalı küçük ahşap tezgâh.
            self.canvas.create_rectangle(px-35,py+17,px+73,py+40,fill="#8a4f2b",outline="#4b2b19",width=2)
            self.canvas.create_rectangle(px-37,py-10,px+75,py+10,fill="#f5e6c8",outline="#633a22",width=2)
            for sx in (px-30,px-5,px+20,px+45):
                self.canvas.create_polygon(sx,py-9,sx+19,py-9,sx+14,py+10,sx-4,py+10,
                                           fill="#bd3f35" if sx in (px-30,px+20) else "#fff0d2",outline="")
            self.canvas.create_rectangle(px-31,py+20,px-7,py+37,fill="#b88442",outline="#53351e")
            self.canvas.create_rectangle(px+39,py+20,px+64,py+37,fill="#b88442",outline="#53351e")
            for ox,oy,col in [(-24,24,"#e5bd37"),(-16,29,"#d94b3d"),(47,23,"#e77b35"),(55,30,"#4e9a42")]:
                self.canvas.create_rectangle(px+ox,py+oy,px+ox+6,py+oy+6,fill=col,outline="")
            self.canvas.create_rectangle(px-10,py+15,px+30,py+27,fill="#5b3421",outline="#2d1c12")
            self.canvas.create_text(px+10,py+21,text="PAZAR",fill="#fff1c9",font=("Courier",7,"bold"))
            if self.musteri_siparisi:
                self.musteri_sprite_ciz(px-42, py+9)
                self.canvas.create_rectangle(px-49,py-10,px-1,py+7,fill="#fff4d6",outline="#75472b",width=1)
                self.canvas.create_text(px-25,py-2,text="Sipariş",fill="#49321f",font=("Courier",7,"bold"))

        self.yapilari_ciz()

        for (bx, by), bitki in self.bitkiler.items():
            ekran_x = (bx - self.kamera_x) * KARO_BOYUTU
            ekran_y = (by - self.kamera_y) * KARO_BOYUTU
            if bitki.sulanmis:
                self.canvas.create_rectangle(ekran_x + 2, ekran_y + 2, ekran_x + KARO_BOYUTU - 2, ekran_y + KARO_BOYUTU - 2, fill="#4e342e", outline="")
                self.canvas.create_rectangle(ekran_x + 5, ekran_y + 32, ekran_x + 12, ekran_y + 34, fill="#6d8aa0", outline="")
            if bitki.asama == TOHUM:
                self.canvas.create_rectangle(ekran_x + 17, ekran_y + 18, ekran_x + 23, ekran_y + 24, fill="#633d18", outline="")
            elif bitki.asama == FILIZ:
                self.canvas.create_rectangle(ekran_x + 18, ekran_y + 16, ekran_x + 22, ekran_y + 29, fill="#3f7828", outline="")
                self.canvas.create_rectangle(ekran_x + 10, ekran_y + 15, ekran_x + 20, ekran_y + 21, fill="#8ccf55", outline="")
                self.canvas.create_rectangle(ekran_x + 20, ekran_y + 12, ekran_x + 30, ekran_y + 18, fill="#a5dd5c", outline="")
            elif bitki.asama == OLGUN:
                if bitki.urun == "Buğday":
                    # Aynı başak silüeti pazar ve envanter ikonlarında da kullanılır.
                    self.canvas.create_rectangle(ekran_x+18,ekran_y+18,ekran_x+22,ekran_y+35,fill="#487d37",outline="")
                    for ox,oy in [(13,12),(21,8),(13,18),(21,14),(13,24)]:
                        self.canvas.create_rectangle(ekran_x+ox,ekran_y+oy,ekran_x+ox+7,ekran_y+oy+4,fill="#e5bd37",outline="#a87926")
                    self.canvas.create_rectangle(ekran_x+18,ekran_y+6,ekran_x+22,ekran_y+12,fill="#f2d66b",outline="")
                elif bitki.urun == "Mısır":
                    self.canvas.create_rectangle(ekran_x+18,ekran_y+11,ekran_x+22,ekran_y+35,fill="#397c36",outline="")
                    self.canvas.create_polygon(ekran_x+20,ekran_y+20,ekran_x+5,ekran_y+12,ekran_x+17,ekran_y+25,fill="#65a847",outline="#397c36")
                    self.canvas.create_polygon(ekran_x+21,ekran_y+25,ekran_x+35,ekran_y+15,ekran_x+24,ekran_y+30,fill="#78b64c",outline="#397c36")
                    self.canvas.create_rectangle(ekran_x+23,ekran_y+13,ekran_x+30,ekran_y+27,fill="#f1c638",outline="#a87926",width=2)
                    for yy in (16,20,24): self.canvas.create_rectangle(ekran_x+25,ekran_y+yy,ekran_x+27,ekran_y+yy+2,fill="#ffe37b",outline="")
                    self.canvas.create_rectangle(ekran_x+16,ekran_y+7,ekran_x+24,ekran_y+12,fill="#568e39",outline="")
                elif bitki.urun == "Havuç":
                    self.canvas.create_rectangle(ekran_x+18,ekran_y+15,ekran_x+22,ekran_y+24,fill="#3d8338",outline="")
                    for ox,oy in ((11,10),(15,6),(21,8),(25,11)):
                        self.canvas.create_polygon(ekran_x+20,ekran_y+17,ekran_x+ox,ekran_y+oy,ekran_x+ox+5,ekran_y+oy+5,fill="#55a344",outline="#347331")
                    self.canvas.create_polygon(ekran_x+15,ekran_y+18,ekran_x+26,ekran_y+18,ekran_x+21,ekran_y+35,fill="#ed7927",outline="#9b4b1d",width=2)
                    self.canvas.create_line(ekran_x+17,ekran_y+23,ekran_x+23,ekran_y+24,fill="#ffc16a")
                    self.canvas.create_line(ekran_x+18,ekran_y+28,ekran_x+22,ekran_y+29,fill="#ffc16a")
                elif bitki.urun == "Patates":
                    self.canvas.create_rectangle(ekran_x+18,ekran_y+17,ekran_x+22,ekran_y+30,fill="#397c36",outline="")
                    for ox,oy in ((11,13),(23,12),(15,8)):
                        self.canvas.create_rectangle(ekran_x+ox,ekran_y+oy,ekran_x+ox+9,ekran_y+oy+6,fill="#4e9840",outline="#326a2b")
                    self.canvas.create_oval(ekran_x+13,ekran_y+27,ekran_x+26,ekran_y+35,fill="#c18a50",outline="#80572f",width=2)
                    self.canvas.create_rectangle(ekran_x+17,ekran_y+30,ekran_x+19,ekran_y+32,fill="#e0b47a",outline="")
                elif bitki.urun in ("Domates", "Çilek"):
                    yaprak = "#378139"
                    meyve = "#d9483d" if bitki.urun == "Domates" else "#e64b59"
                    self.canvas.create_rectangle(ekran_x+18,ekran_y+14,ekran_x+22,ekran_y+35,fill="#397c36",outline="")
                    for ox,oy in ((8,15),(24,13),(10,24),(24,25)):
                        self.canvas.create_polygon(ekran_x+20,ekran_y+oy+4,ekran_x+ox,ekran_y+oy,ekran_x+ox+10,ekran_y+oy+2,fill=yaprak,outline="#285f2c")
                    noktalar = [(11,19),(23,18),(16,27)] if bitki.urun == "Domates" else [(12,22),(23,25)]
                    for ox,oy in noktalar:
                        self.canvas.create_oval(ekran_x+ox,ekran_y+oy,ekran_x+ox+9,ekran_y+oy+8,fill=meyve,outline="#8e2d32",width=1)
                        self.canvas.create_rectangle(ekran_x+ox+3,ekran_y+oy-2,ekran_x+ox+6,ekran_y+oy+1,fill="#4d963e",outline="")
                        self.canvas.create_rectangle(ekran_x+ox+2,ekran_y+oy+2,ekran_x+ox+4,ekran_y+oy+4,fill="#ff9b88",outline="")
                elif bitki.urun == "Ayçiçeği":
                    self.canvas.create_rectangle(ekran_x+19,ekran_y+16,ekran_x+22,ekran_y+35,fill="#397c36",outline="")
                    self.canvas.create_polygon(ekran_x+20,ekran_y+27,ekran_x+7,ekran_y+20,ekran_x+17,ekran_y+29,fill="#4a9740",outline="#326a2b")
                    self.canvas.create_polygon(ekran_x+21,ekran_y+28,ekran_x+34,ekran_y+21,ekran_x+24,ekran_y+31,fill="#5aa345",outline="#326a2b")
                    for ox,oy in ((17,4),(23,10),(17,16),(11,10),(14,5),(23,5),(11,14),(23,14)):
                        self.canvas.create_rectangle(ekran_x+ox,ekran_y+oy,ekran_x+ox+6,ekran_y+oy+6,fill="#f4cf32",outline="#bd8b22")
                    self.canvas.create_rectangle(ekran_x+16,ekran_y+9,ekran_x+24,ekran_y+17,fill="#704321",outline="#4a2c19")
                else:
                    self.canvas.create_rectangle(ekran_x + 18, ekran_y + 19, ekran_x + 22, ekran_y + 34, fill="#3f7828", outline="")
                    self.canvas.create_rectangle(ekran_x + 11, ekran_y + 11, ekran_x + 29, ekran_y + 20, fill="#e0c060", outline="#b8973c")
                    self.canvas.create_rectangle(ekran_x + 14, ekran_y + 7, ekran_x + 26, ekran_y + 12, fill="#f3dc88", outline="")

        for h in self.hayvanlar:
            ekran_x = (h.x - self.kamera_x) * KARO_BOYUTU
            ekran_y = (h.y - self.kamera_y) * KARO_BOYUTU
            self.hayvan_sprite_ciz(ekran_x, ekran_y, h.tur, h.urun_hazir)
        if self.hedef_x is not None and self.hedef_y is not None:
            hx = (self.hedef_x - self.kamera_x) * KARO_BOYUTU
            hy = (self.hedef_y - self.kamera_y) * KARO_BOYUTU
            if 0 <= hx < PENCERE_GENISLIGI and 0 <= hy < PENCERE_YUKSEKLIGI:
                self.canvas.create_rectangle(hx + 2, hy + 2, hx + KARO_BOYUTU - 2, hy + KARO_BOYUTU - 2, outline="red", width=2)

        ekran_x = (self.oyuncu_x - self.kamera_x) * KARO_BOYUTU
        ekran_y = (self.oyuncu_y - self.kamera_y) * KARO_BOYUTU
        self.ciftci_sprite_ciz(ekran_x, ekran_y)

        self.canvas.create_rectangle(0, 0, PENCERE_GENISLIGI, 42, fill="#2a2a2a", outline="")
        esya = self.secili_esya()
        secili_adi = esya["ad"] if esya else "-"
        bugday_adet = self.envanter_toplam("Buğday")
        tohum_adet = self.envanter_toplam("Buğday Tohumu")
        self.canvas.create_text(
            10, 14,
            text=f"💰 {self.para} TL  🌱 Tohum: {tohum_adet}  🌾 Buğday: {bugday_adet}  |  Seçili: {secili_adi}",
            fill="white", font=("Courier", 11, "bold"), anchor="w"
        )
        if self.saat in (6, 7):
            zaman_rengi = "#ffb45f"  # Gün doğumu
        elif 17 <= self.saat <= 19:
            zaman_rengi = "#ed8956"  # Gün batımı
        elif self.saat >= 20 or self.saat < 6:
            zaman_rengi = "#9db8ff"  # Gece
        else:
            zaman_rengi = "#ffdd88"
        self.canvas.create_text(
            10, 32,
            text=f"Gün {self.gun} - {self.mevsim} - {self.saat_str()}",
            fill=zaman_rengi, font=("Courier", 10, "bold"), anchor="w"
        )

        self.envanter_ciz()

        self.canvas.create_rectangle(780, 10, 890, 35, fill="#444444", outline="#888888", width=1)
        self.canvas.create_text(835, 22, text="MENÜ (M)", fill="white", font=("Courier", 10, "bold"))

        if self.menu_acik:
            self.menu_ciz()
        if self.pazar_panel:
            self.pazar_ciz()
        if self.mektup_acik:
            self.mektup_ciz()
        if self.hayvan_panel:
            self.hayvan_panel_ciz()
        if self.isim_duzenlenen_hayvan:
            self.isim_penceresi_ciz()
        if self.yapi_yerlestirme_turu:
            self.yapi_yerlestirme_ciz()

        if self.bildirim_metni:
            y1 = 606 if self.pazar_panel else 515
            self.canvas.create_rectangle(180, y1, 720, y1 + 40, fill="#000000", outline="#ffcc00", width=2)
            self.canvas.create_text(450, y1 + 20, text=self.bildirim_metni, fill="#ffcc00", font=("Courier", 11, "bold"))

        if self.musteri_arayuzu and self.musteri_siparisi:
            siparis = self.musteri_siparisi
            toplam = URUN_SATIS_FIYATLARI[siparis["urun"]] * siparis["miktar"]
            self.canvas.create_rectangle(0,0,PENCERE_GENISLIGI,PENCERE_YUKSEKLIGI,fill="black",stipple="gray50",outline="")
            self.canvas.create_rectangle(250,170,650,500,fill="#f5e8c9",outline="#704321",width=4)
            self.canvas.create_rectangle(260,232,640,378,fill="#fff7e5",outline="#d3ad70",width=2)
            self.canvas.create_rectangle(250,170,650,225,fill="#75472b",outline="#e2b45f",width=2)
            self.canvas.create_text(450,198,text="PAZAR SİPARİŞİ",fill="#fff0bf",font=("Courier",15,"bold"))
            self.musteri_sprite_ciz(285,246)
            self.canvas.create_text(350,260,text="Merhaba, senden şunları alabilir miyim?",fill="#49321f",font=("Courier",9,"bold"),anchor="w",width=275,justify="left")
            self.pazar_ikon(360,318,siparis["urun"])
            self.canvas.create_text(478,310,text=f"{siparis['miktar']} adet {siparis['urun']}",fill="#49321f",font=("Courier",12,"bold"))
            self.canvas.create_text(478,340,text=f"Ödeme: {toplam} TL",fill="#28743a",font=("Courier",12,"bold"))
            yeterli = self.envanter_toplam(siparis["urun"]) >= siparis["miktar"]
            self.canvas.create_rectangle(350,390,550,445,fill="#2e7d32" if yeterli else "#9b8b70",outline="#fff0bf",width=2)
            self.canvas.create_text(450,418,text="SAT VE TESLİM ET" if yeterli else "ÜRÜN YETERSİZ",fill="white",font=("Courier",11,"bold"))
            self.canvas.create_rectangle(350,455,550,500,fill="#75472b",outline="#e2b45f",width=2)
            self.canvas.create_text(450,478,text="ŞİMDİLİK KAPAT",fill="#fff0bf",font=("Courier",10,"bold"))

    def hayvan_panel_ciz(self):
        hayvan = self.hayvan_panel
        yem = HAYVAN_BESLENME[hayvan.tur]
        bilgi = HAYVAN_BILGILERI[hayvan.tur]
        mevcut = self.envanter_toplam(yem["yiyecek"])
        self.canvas.create_rectangle(0, 0, PENCERE_GENISLIGI, PENCERE_YUKSEKLIGI,
                                     fill="black", stipple="gray50", outline="")
        self.canvas.create_rectangle(250, 150, 650, 500, fill="#f5e8c9", outline="#704321", width=4)
        self.canvas.create_rectangle(260, 220, 640, 405, fill="#fff7e5", outline="#d3ad70", width=2)
        self.canvas.create_rectangle(250, 150, 650, 215, fill="#75472b", outline="#e2b45f", width=2)
        self.canvas.create_text(450, 182, text=bilgi["ad"].upper(), fill="#fff0bf",
                                font=("Courier", 16, "bold"))
        self.pazar_ikon(310,270,hayvan.tur,hayvan=True)
        self.canvas.create_rectangle(590, 170, 640, 205, fill="#b74739", outline="#f4d18b",width=2)
        self.canvas.create_text(615, 187, text="KAPAT", fill="white", font=("Courier", 8, "bold"))
        self.canvas.create_text(450, 238, text=f"İsim: {hayvan.isim}", fill="#49321f",
                                font=("Courier", 11, "bold"))
        isim_duzenlenebilir = not hayvan.isim_ozellestirildi
        self.canvas.create_rectangle(330, 242, 570, 280,
                                     fill="#d9bd8b" if isim_duzenlenebilir else "#d0c5ae",
                                     outline="#9a6b37" if isim_duzenlenebilir else "#9c917c", width=2)
        self.canvas.create_text(450, 261,
                                text="İSMİNİ DEĞİŞTİR" if isim_duzenlenebilir else "İSİM KİLİTLİ",
                                fill="#49321f" if isim_duzenlenebilir else "#766b5c",
                                font=("Courier", 10, "bold"))
        self.canvas.create_text(450, 305, text=f"Ürün: {bilgi['urun']}", fill="#49321f",
                                font=("Courier", 10, "bold"))
        if hayvan.urun_hazir:
            durum = "Ürün hazır! Toplayabilirsin."
        elif hayvan.beslendi:
            durum = f"Beslendi · üretim: {hayvan.uretim_sayaci}/{yem['sure']} oyun saati"
        else:
            durum = "Aç · beslenmeyi bekliyor"
        self.canvas.create_text(450, 329, text=durum, fill="#28743a" if hayvan.beslendi or hayvan.urun_hazir else "#9a5e23",
                                font=("Courier", 9, "bold"), width=350)
        self.canvas.create_text(450, 365, text=f"Yiyecek: {yem['yiyecek']}", fill="#49321f", font=("Courier", 10))
        self.canvas.create_text(450, 388, text=f"Gerekli: {yem['miktar']}    Envanterde: {mevcut}",
                                fill="#765332", font=("Courier", 9))
        if hayvan.urun_hazir:
            buton_metni, buton_renk = f"{bilgi['urun'].upper()} TOPLA", "#2e7d32"
        elif hayvan.beslendi:
            buton_metni, buton_renk = "ÜRETİM SÜRÜYOR", "#555555"
        else:
            buton_metni, buton_renk = "HAYVANI BESLE", "#6a1b9a"
        self.canvas.create_rectangle(330, 420, 570, 465, fill=buton_renk, outline="#e2b45f", width=2)
        self.canvas.create_text(450, 443, text=buton_metni, fill="white", font=("Courier", 11, "bold"))

    def isim_penceresi_ciz(self):
        self.canvas.create_rectangle(0, 0, PENCERE_GENISLIGI, PENCERE_YUKSEKLIGI,
                                     fill="black", stipple="gray50", outline="")
        self.canvas.create_rectangle(270, 190, 630, 455, fill="#f4e4bc", outline="#8b5a2b", width=4)
        self.canvas.create_text(450, 225, text="HAYVANIN ADINI DEĞİŞTİR", fill="#5a3a1a",
                                font=("Courier", 13, "bold"))
        self.canvas.create_text(450, 265,
                                text=f"Mevcut isim: {self.isim_duzenlenen_hayvan.isim}",
                                fill="#3e2723", font=("Courier", 10))
        self.canvas.create_window(450, 320, window=self.isim_entry, width=280, height=34)
        self.canvas.create_text(450, 352, text="En fazla 16 karakter", fill="#6d4c41", font=("Courier", 8))
        self.canvas.create_rectangle(305, 385, 425, 430, fill="#2e7d32", outline="#1b5e20", width=2)
        self.canvas.create_text(365, 407, text="KAYDET", fill="white", font=("Courier", 10, "bold"))
        self.canvas.create_rectangle(475, 385, 595, 430, fill="#6d4c41", outline="#3e2723", width=2)
        self.canvas.create_text(535, 407, text="VAZGEÇ", fill="white", font=("Courier", 10, "bold"))
        self.isim_entry.focus_set()

    def envanter_ciz(self):
        self.canvas.create_rectangle(130, 575, 770, 645, fill="#181818", outline="#444444", width=2)
        yuva_boyut = 44
        bosluk = 6
        baslangic_x = 142
        baslangic_y = 588

        for i in range(12):
            x1 = baslangic_x + i * (yuva_boyut + bosluk)
            y1 = baslangic_y
            x2 = x1 + yuva_boyut
            y2 = y1 + yuva_boyut

            secili = (i == self.secili_yuva and self.envanter[i] is not None)
            self.canvas.create_rectangle(x1, y1, x2, y2, fill="#252525",
                                         outline="#ffcc00" if secili else "#666666", width=3 if secili else 1)
            self.canvas.create_text(x1 + 4, y1 + 4, text=str(i + 1), fill="#777777", font=("Courier", 7), anchor="nw")

            yuva = self.envanter[i]
            if yuva:
                ad = yuva["ad"]
                if yuva["tur"] == "arac":
                    renk, kisaltma = "#90caf9", "💧"
                elif "Tohum" in ad:
                    renk, kisaltma = "#7cb342", "🌱"
                elif ad == "Buğday":
                    renk, kisaltma = "#fdd835", "🌾"
                elif ad == "Yumurta":
                    renk, kisaltma = "#fffde7", "🥚"
                elif ad == "Süt":
                    renk, kisaltma = "#e3f2fd", "🥛"
                elif ad == "Yün":
                    renk, kisaltma = "#f5f5f5", "🧶"
                elif ad in ("Mısır", "Havuç", "Patates", "Domates", "Çilek", "Ayçiçeği"):
                    renk, kisaltma = None, None
                else:
                    renk, kisaltma = "#aaaaaa", "?"
                if ad in ("Buğday", "Mısır", "Havuç", "Patates", "Domates", "Çilek", "Ayçiçeği", "Saman"):
                    self.pazar_ikon((x1+x2)//2, (y1+y2)//2, ad)
                else:
                    self.canvas.create_rectangle(x1 + 6, y1 + 6, x2 - 6, y2 - 6, fill=renk, outline="#333", width=1)
                    self.canvas.create_text((x1 + x2) // 2, (y1 + y2) // 2 + 4, text=kisaltma, fill="#222", font=("Arial", 13, "bold"))
                if yuva["tur"] == "arac":
                    self.canvas.create_rectangle(x1 + 4, y2 - 8, x2 - 4, y2 - 3, fill="#333333", outline="")
                    dolu = (yuva_boyut - 8) * yuva["su"] // SU_KAPASITESI
                    if dolu > 0:
                        self.canvas.create_rectangle(x1 + 4, y2 - 8, x1 + 4 + dolu, y2 - 3, fill="#29b6f6", outline="")
                    self.canvas.create_text(x2 - 3, y2 - 9, text=f"{yuva['su']}/{SU_KAPASITESI}", fill="white", font=("Courier", 8, "bold"), anchor="se")
                else:
                    self.canvas.create_text(x2 - 4, y2 - 4, text=str(yuva["miktar"]), fill="white", font=("Courier", 9, "bold"), anchor="se")
                kisa_ad = ad.split()[0][:7]
                self.canvas.create_text((x1 + x2) // 2, y1 + 4, text=kisa_ad, fill="#bbbbbb", font=("Courier", 6), anchor="n")

    def menu_ciz(self):
        self.canvas.create_rectangle(0, 0, PENCERE_GENISLIGI, PENCERE_YUKSEKLIGI, fill="black", stipple="gray50", outline="")
        px1, py1, px2, py2 = 180, 70, 720, 570
        self.canvas.create_rectangle(px1, py1, px2, py2, fill="#1e1e1e", outline="#ffcc00", width=3)
        self.canvas.create_text((px1 + px2) // 2, py1 + 28, text="🎮 OYUN KONTROLLERİ", fill="#ffcc00", font=("Courier", 18, "bold"))
        self.canvas.create_line(px1 + 20, py1 + 50, px2 - 20, py1 + 50, fill="#555555")

        kontroller = [
            ("Ok Tuşları", "Karakteri hareket ettir"),
            ("Sol Tık", "Tıklanan yere yürü / etkileş"),
            ("Envanter", "Tıklayarak tohum veya kap seç"),
            ("Kuyu", "Kap seçiliyken tıkla: doldur"),
            ("Bitki", "Dolu kapla tıkla: sula"),
            ("Olgun bitki", "Tıkla: hasat et"),
            ("M", "Bu menüyü aç/kapa"),
            ("ESC", "Pencereyi kapat / oyundan çık"),
        ]
        y = py1 + 85
        for tus, aciklama in kontroller:
            self.canvas.create_text(px1 + 30, y, text=tus, fill="#ffffff", font=("Courier", 12, "bold"), anchor="w")
            self.canvas.create_text(px1 + 180, y, text=aciklama, fill="#cccccc", font=("Courier", 11), anchor="w")
            y += 36

        self.canvas.create_line(px1 + 20, py2 - 75, px2 - 20, py2 - 75, fill="#555555")
        self.canvas.create_rectangle(300, py2 - 55, 600, py2 - 25, fill="#8b0000", outline="#ffcc00", width=2)
        self.canvas.create_text(450, py2 - 40, text="KAPAT (M veya tıkla)", fill="white", font=("Courier", 10, "bold"))

    def pazar_ikon(self, cx, cy, ad, hayvan=False):
        """Pazar kartı için küçük, keskin kenarlı piksel ikonu."""
        if hayvan:
            if ad in KUMES_HAYVANLARI or ad in AHIR_HAYVANLARI:
                self.hayvan_sprite_ciz(cx-20, cy-19, ad)
                return
            pal = {"tavuk":("#fff7e8","#d9483b","#e8a52b"), "ördek":("#f5df74","#e87524","#e8a52b"), "hindi":("#b9a49a","#8b3b2c","#e8a52b"), "inek":("#8b5a2b","#f4eee2","#33251b"), "koyun":("#eee9dc","#c5b9a4","#33251b"), "keçi":("#aa8b75","#604735","#33251b")}
            body, detail, dark = pal.get(ad,("#ddd","#555","#222"))
            self.canvas.create_oval(cx-12,cy-7,cx+8,cy+8,fill=body,outline=dark,width=2)
            self.canvas.create_oval(cx+5,cy-10,cx+14,cy-1,fill=body,outline=dark)
            self.canvas.create_rectangle(cx-7,cy-2,cx,cy+3,fill=detail,outline="")
            self.canvas.create_rectangle(cx-8,cy+7,cx-5,cy+12,fill=dark,outline="")
            self.canvas.create_rectangle(cx+3,cy+7,cx+6,cy+12,fill=dark,outline="")
            if ad in ("tavuk","ördek","hindi"):
                self.canvas.create_polygon(cx+13,cy-6,cx+19,cy-3,cx+13,cy,fill="#e8a52b",outline="")
                self.canvas.create_rectangle(cx+7,cy-14,cx+10,cy-10,fill="#d9483b",outline="")
        else:
            if ad == "Saman":
                # Demet şeklinde bağlanmış altın sarısı saman sapları.
                self.canvas.create_polygon(cx-12, cy+4, cx+10, cy-6, cx+13, cy-1, cx-9, cy+9,
                                           fill="#e2bd55", outline="#8f6b25", width=1)
                self.canvas.create_polygon(cx-11, cy-5, cx+11, cy+3, cx+8, cy+8, cx-13, cy,
                                           fill="#f0d36f", outline="#8f6b25", width=1)
                self.canvas.create_line(cx-1, cy-2, cx+2, cy+4, fill="#9a6e25", width=2)
                self.canvas.create_line(cx+1, cy-3, cx+4, cy+3, fill="#9a6e25", width=1)
                return
            palette = {"Buğday":"#e5bd37","Mısır":"#edc634","Havuç":"#e87524","Patates":"#b88454","Domates":"#d94b3d","Çilek":"#e34d55","Ayçiçeği":"#f2d33b","Buğday Tohumu":"#bd8a45"}
            col = palette.get(ad, "#67a94b")
            self.canvas.create_rectangle(cx-2,cy-10,cx+2,cy+10,fill="#487d37",outline="")
            if ad == "Buğday Tohumu":
                self.canvas.create_rectangle(cx-2,cy-3,cx+3,cy+4,fill="#bd8a45",outline="#79552d")
                self.canvas.create_rectangle(cx-5,cy-1,cx-2,cy+2,fill="#e3c078",outline="")
            elif ad == "Buğday":
                self.canvas.create_rectangle(cx-2,cy-10,cx+2,cy+10,fill="#487d37",outline="")
                for yy in (-9,-5,-1): self.canvas.create_rectangle(cx-7,cy+yy,cx-2,cy+yy+3,fill=col,outline="")
                for yy in (-7,-3,1): self.canvas.create_rectangle(cx+2,cy+yy,cx+7,cy+yy+3,fill=col,outline="")
                self.canvas.create_rectangle(cx-2,cy-14,cx+2,cy-9,fill="#f2d66b",outline="")
            elif ad == "Ayçiçeği":
                for ox,oy in [(-5,0),(4,0),(0,-5),(0,4)]: self.canvas.create_rectangle(cx+ox-2,cy+oy-2,cx+ox+3,cy+oy+3,fill=col,outline="")
                self.canvas.create_rectangle(cx-2,cy-2,cx+3,cy+3,fill="#754b23",outline="")
            elif ad == "Mısır":
                self.canvas.create_rectangle(cx-3,cy-9,cx+4,cy+9,fill=col,outline="#a87926",width=1)
                for yy in (-6,-2,2,6): self.canvas.create_rectangle(cx-1,cy+yy,cx+2,cy+yy+2,fill="#ffe47a",outline="")
                self.canvas.create_polygon(cx-2,cy+4,cx-11,cy-3,cx-4,cy+8,fill="#4d963e",outline="#326a2b")
                self.canvas.create_polygon(cx+3,cy+5,cx+10,cy-5,cx+5,cy+9,fill="#62a948",outline="#326a2b")
            elif ad == "Havuç":
                self.canvas.create_polygon(cx-5,cy-1,cx+6,cy-1,cx,cy+11,fill=col,outline="#9b4b1d",width=1)
                self.canvas.create_line(cx,cy,cx-7,cy-10,fill="#4c9940",width=3)
                self.canvas.create_line(cx,cy,cx,cy-12,fill="#62a948",width=3)
                self.canvas.create_line(cx+1,cy,cx+8,cy-9,fill="#397c36",width=3)
                self.canvas.create_line(cx-3,cy+3,cx+3,cy+3,fill="#ffc16a")
            elif ad == "Patates":
                self.canvas.create_oval(cx-7,cy-4,cx+7,cy+6,fill=col,outline="#80572f",width=2)
                self.canvas.create_rectangle(cx-3,cy-1,cx-1,cy+1,fill="#e0b47a",outline="")
                self.canvas.create_rectangle(cx+3,cy+2,cx+5,cy+4,fill="#e0b47a",outline="")
                self.canvas.create_line(cx-2,cy-5,cx-5,cy-10,fill="#43843a",width=2)
                self.canvas.create_line(cx+2,cy-5,cx+7,cy-9,fill="#5a9e43",width=2)
            elif ad in ("Domates", "Çilek"):
                if ad == "Domates":
                    self.canvas.create_oval(cx-7,cy-5,cx+7,cy+7,fill=col,outline="#8e2d32",width=1)
                else:
                    self.canvas.create_polygon(cx-7,cy-4,cx+7,cy-4,cx+5,cy+4,cx,cy+10,cx-5,cy+4,fill=col,outline="#8e2d32",width=1)
                self.canvas.create_polygon(cx-5,cy-4,cx-2,cy-8,cx,cy-4,cx+3,cy-8,cx+5,cy-4,cx+8,cy-5,cx+5,cy-1,cx-5,cy-1,fill="#43843a",outline="")
                self.canvas.create_rectangle(cx-3,cy-2,cx-1,cy,fill="#ff9b88",outline="")
            else:
                self.canvas.create_oval(cx-9,cy-3,cx+9,cy+5,fill="#487d37",outline="#326a2b")
                self.canvas.create_oval(cx-5,cy-8,cx+5,cy+7,fill="#e34d55",outline="#96333a")
                self.canvas.create_rectangle(cx-3,cy-9,cx+3,cy-6,fill="#43843a",outline="")
                for ox,oy in [(-3,-4),(2,-2),(-1,2),(3,3)]: self.canvas.create_rectangle(cx+ox,cy+oy,cx+ox+1,cy+oy+1,fill="#ffe6a1",outline="")

    def pazar_ciz(self):
        self.canvas.create_rectangle(0, 0, PENCERE_GENISLIGI, PENCERE_YUKSEKLIGI, fill="black", stipple="gray50", outline="")
        px1, py1, px2, py2 = 100, 50, 800, 600
        self.canvas.create_rectangle(px1, py1, px2, py2, fill="#efe0bd", outline="#704321", width=4)
        self.canvas.create_rectangle(px1+7, py1+56, px2-7, py2-8, fill="#f5ebd5", outline="#c69a5a", width=2)
        self.canvas.create_rectangle(px1, py1, px2, py1 + 50, fill="#75472b", outline="#e2b45f", width=2)
        self.canvas.create_text(px1 + 20, py1 + 25, text=f"ÇİFTLİK PAZARI   |   Paranız: {self.para} TL", fill="#fff0bf", font=("Courier", 13, "bold"), anchor="w")
        self.canvas.create_rectangle(720, 60, 785, 92, fill="#b74739", outline="#f4d18b", width=2)
        self.canvas.create_text(752, 76, text="KAPAT", fill="white", font=("Courier", 9, "bold"))

        if self.pazar_panel == "ana":
            self.canvas.create_text(450, 125, text="Tezgâhta ne yapmak istersin?", fill="#654326", font=("Courier", 14, "bold"))
            # Tezgâh tablası ve arka raflar: seçenekler satıcının önündeki gerçek nesneler gibi durur.
            self.canvas.create_rectangle(125, 155, 775, 448, fill="#c99559", outline="#704321", width=4)
            self.canvas.create_rectangle(135, 165, 765, 438, fill="#ead1a2", outline="#f4e4c1", width=3)
            self.canvas.create_line(145, 305, 755, 305, fill="#a8753f", width=5)
            self.canvas.create_rectangle(145, 430, 755, 443, fill="#75472b", outline="#4b2b19", width=2)

            # Satış kasası: görünüşü ürün kasası, tıklama bölgesi aynı satış seçeneğine bağlı.
            self.canvas.create_rectangle(174, 199, 406, 287, fill="#a66b38", outline="#59351e", width=4)
            self.canvas.create_rectangle(185, 209, 395, 277, fill="#d7a15b", outline="#704321", width=2)
            self.canvas.create_line(190, 222, 390, 222, fill="#8a552d", width=4)
            self.canvas.create_line(190, 265, 390, 265, fill="#8a552d", width=4)
            for cx,cy,ad in [(230,243,"Buğday"),(285,243,"Havuç"),(340,243,"Domates")]:
                self.pazar_ikon(cx,cy,ad)
            self.canvas.create_rectangle(160, 278, 420, 300, fill="#5f3b22", outline="#472b19", width=2)
            self.canvas.create_text(290,289,text="ÜRÜN SAT • KASA",fill="#fff0bf",font=("Courier",10,"bold"))

            # Alış sepeti.
            self.canvas.create_polygon(515, 218, 707, 218, 688, 287, 534, 287, fill="#b77b42", outline="#704321", width=3)
            self.canvas.create_arc(548, 185, 674, 254, start=0, extent=180, style="arc", outline="#704321", width=6)
            for xx in range(540, 690, 22): self.canvas.create_line(xx,222,xx+10,283,fill="#d9a45e",width=3)
            for yy in (239,258,277): self.canvas.create_line(530,yy,694,yy,fill="#8c572d",width=2)
            self.pazar_ikon(575,235,"Mısır")
            self.pazar_ikon(622,245,"Ayçiçeği")
            self.canvas.create_rectangle(480, 278, 740, 300, fill="#315a79", outline="#23445c", width=2)
            self.canvas.create_text(610,289,text="SEPET • TOHUM / ÜRÜN AL",fill="#fff0bf",font=("Courier",9,"bold"))

            # İnşaat ve hayvan alımı için aletli ahşap çalışma masası.
            self.canvas.create_rectangle(293, 350, 607, 416, fill="#9b6338", outline="#57351e", width=4)
            self.canvas.create_line(310, 369, 590, 369, fill="#d49b59", width=3)
            self.canvas.create_rectangle(315, 381, 351, 405, fill="#d6b77b", outline="#694727", width=2)
            self.canvas.create_line(320,389,344,389,fill="#80603e",width=2)
            self.canvas.create_line(320,397,344,397,fill="#80603e",width=2)
            self.canvas.create_rectangle(535, 375, 563, 403, fill="#d7d1c4", outline="#554938", width=2)
            self.canvas.create_line(541,381,557,397,fill="#775d3e",width=3)
            self.canvas.create_line(557,381,541,397,fill="#775d3e",width=3)
            self.canvas.create_rectangle(270, 410, 630, 434, fill="#5d3b25", outline="#422817", width=2)
            self.canvas.create_text(450,422,text="ÇALIŞMA MASASI • İNŞA & HAYVAN",fill="#fff0bf",font=("Courier",10,"bold"))
            self.canvas.create_text(450, 490, text="Kapatmak için sağ üstteki KAPAT butonuna tıkla.", fill="#765b3d", font=("Courier", 10))

        elif self.pazar_panel == "sat":
            self.canvas.create_text(450, 120, text="💰 ÜRÜN SAT", fill="#a5d6a7", font=("Courier", 16, "bold"))
            urunler = self.satilabilir_urunler()
            if not urunler:
                self.canvas.create_rectangle(160,190,500,275,fill="#fff7e5",outline="#d5b98b",width=2)
                self.canvas.create_text(330, 232, text="Kasa şimdilik boş.\nHasat edip ürünlerini buraya getirebilirsin.", fill="#654326", font=("Courier", 10, "bold"), justify="center",width=310)
            else:
                for i, (ad, miktar, fiyat) in enumerate(urunler):
                    y1 = 140 + i * 34
                    y2 = y1 + 30
                    secili = (ad == self.secili_sat_urun)
                    renk = "#f8e7bd" if secili else "#fff7e5"
                    self.canvas.create_rectangle(130, y1, 520, y2, fill=renk, outline="#bd7b31" if secili else "#d5b98b", width=2 if secili else 1)
                    self.pazar_ikon(158, (y1+y2)//2, ad)
                    self.canvas.create_text(185, (y1 + y2) // 2, text=f"{ad}", fill="#49321f", font=("Courier", 11, "bold"), anchor="w")
                    self.canvas.create_text(350, (y1 + y2) // 2, text=f"Adet: {miktar}", fill="#8a5b27", font=("Courier", 10), anchor="w")
                self.canvas.create_text(500, (y1 + y2) // 2, text=f"{fiyat} TL", fill="#28743a", font=("Courier", 11, "bold"), anchor="e")

            self.canvas.create_rectangle(535, 140, 730, 480, fill="#ead3a6", outline="#a7753e", width=2)
            if self.secili_sat_urun:
                fiyat = URUN_SATIS_FIYATLARI[self.secili_sat_urun]
                mevcut = self.envanter_toplam(self.secili_sat_urun)
                self.pazar_ikon(632, 180, self.secili_sat_urun)
                self.canvas.create_text(632, 207, text=self.secili_sat_urun, fill="#49321f", font=("Courier", 12, "bold"))
                self.canvas.create_text(632, 230, text=f"Birim fiyatı {fiyat} TL  •  Stok {mevcut}", fill="#765332", font=("Courier", 8))
                self.canvas.create_rectangle(540, 250, 585, 295, fill="#b74739", outline="#fff0bf", width=2)
                self.canvas.create_text(562, 272, text="−", fill="white", font=("Courier", 16, "bold"))
                self.canvas.create_rectangle(675, 250, 720, 295, fill="#347b3d", outline="#fff0bf", width=2)
                self.canvas.create_text(697, 272, text="+", fill="white", font=("Courier", 16, "bold"))
                self.canvas.create_text(632, 272, text=f"Miktar: {self.sat_adet}", fill="#75472b", font=("Courier", 10, "bold"))
                toplam = self.sat_adet * fiyat
                self.canvas.create_text(632, 340, text=f"Kasaya eklenecek\n{toplam} TL", fill="#28743a", font=("Courier", 12, "bold"), justify="center")
                self.canvas.create_rectangle(540, 390, 720, 445, fill="#2e7d32", outline="#a5d6a7", width=2)
                self.canvas.create_text(630, 417, text="SAT ONAYLA", fill="white", font=("Courier", 12, "bold"))
            else:
                self.canvas.create_text(632, 300, text="Kasadan satmak için\nürün seç", fill="#765332", font=("Courier", 10, "bold"), justify="center")

            self.canvas.create_rectangle(130, 520, 250, 565, fill="#444", outline="#aaa", width=1)
            self.canvas.create_text(190, 542, text="← GERİ", fill="white", font=("Courier", 11, "bold"))

        elif self.pazar_panel == "satinal":
            self.canvas.create_text(450, 120, text="SEPET • TOHUM / ÜRÜN AL", fill="#75472b", font=("Courier", 15, "bold"))
            for i, urun in enumerate(ALINABILIR_TOHUMLAR):
                y1 = 140 + i * 36
                y2 = y1 + 32
                secili = (urun["ad"] == self.secili_al_urun)
                renk = "#f8e7bd" if secili else "#fff7e5"
                self.canvas.create_rectangle(130, y1, 520, y2, fill=renk, outline="#bd7b31" if secili else "#d5b98b", width=2 if secili else 1)
                self.pazar_ikon(158, (y1+y2)//2, urun["urun"])
                self.canvas.create_text(190, (y1 + y2) // 2, text=urun["ad"], fill="#49321f", font=("Courier", 11, "bold"), anchor="w")
                stok = self.envanter_toplam(urun["ad"])
                self.canvas.create_text(390, (y1 + y2) // 2, text=f"Stok: {stok}", fill="#765332", font=("Courier", 9), anchor="w")
                self.canvas.create_text(500, (y1 + y2) // 2, text=f"{urun['fiyat']} TL", fill="#28743a", font=("Courier", 11, "bold"), anchor="e")

            self.canvas.create_rectangle(535, 140, 730, 480, fill="#ead3a6", outline="#a7753e", width=2)
            secilen = None
            for u in ALINABILIR_TOHUMLAR:
                if u["ad"] == self.secili_al_urun:
                    secilen = u
            if secilen:
                self.pazar_ikon(632, 174, secilen["urun"])
                self.canvas.create_text(632, 198, text=secilen["ad"], fill="#49321f", font=("Courier", 11, "bold"), width=180)
                self.canvas.create_text(632, 221, text=f"Birim fiyat: {secilen['fiyat']} TL", fill="#765332", font=("Courier", 9))
                self.canvas.create_text(632, 238, text=f"Mevcut miktar: {self.envanter_toplam(secilen['ad'])}", fill="#765332", font=("Courier", 8))
                self.canvas.create_rectangle(540, 250, 585, 295, fill="#b74739", outline="#fff0bf", width=2)
                self.canvas.create_text(562, 272, text="−", fill="white", font=("Courier", 16, "bold"))
                self.canvas.create_rectangle(675, 250, 720, 295, fill="#347b3d", outline="#fff0bf", width=2)
                self.canvas.create_text(697, 272, text="+", fill="white", font=("Courier", 16, "bold"))
                self.canvas.create_text(632, 272, text=f"Adet: {self.al_adet}", fill="#75472b", font=("Courier", 10, "bold"))
                toplam = self.al_adet * secilen["fiyat"]
                self.canvas.create_text(632, 345, text=f"Sepet toplamı: {toplam} TL", fill="#75472b", font=("Courier", 10, "bold"), justify="center", width=180)
                self.canvas.create_rectangle(540, 390, 720, 445, fill="#1565c0", outline="#90caf9", width=2)
                self.canvas.create_text(630, 417, text="SATIN AL", fill="white", font=("Courier", 12, "bold"))

            self.canvas.create_rectangle(130, 520, 250, 565, fill="#444", outline="#aaa", width=1)
            self.canvas.create_text(190, 542, text="← GERİ", fill="white", font=("Courier", 11, "bold"))

        elif self.pazar_panel == "insa":
            self.canvas.create_text(450, 112, text="YAPI TEZGÂHI • KÜMES VE AHIR", fill="#75472b", font=("Courier", 13, "bold"))
            self.canvas.create_rectangle(130, 130, 350, 195, fill="#f8e7bd", outline="#bd7b31", width=2)
            self.canvas.create_rectangle(450, 130, 670, 195, fill="#f8e7bd", outline="#bd7b31", width=2)
            self.canvas.create_text(240, 143, text="KÜMES  •  Tavuk / Ördek / Hindi", fill="#654326", font=("Courier", 8, "bold"), width=210)
            if self.kumes_insa:
                self.canvas.create_rectangle(145, 158, 335, 188, fill="#347b3d", outline="#e2b45f", width=2)
                self.canvas.create_text(240, 173, text="✓ İNŞA EDİLDİ", fill="white", font=("Courier", 9, "bold"))
            else:
                self.canvas.create_rectangle(145, 158, 335, 188, fill="#8b552f", outline="#e2b45f", width=2)
                self.canvas.create_text(240, 173, text=f"İNŞA ET  •  {KUMES_MALIYET} TL", fill="white", font=("Courier", 9, "bold"))

            self.canvas.create_text(560, 143, text="AHIR  •  İnek / Koyun / Keçi", fill="#654326", font=("Courier", 8, "bold"), width=210)
            if self.ahir_insa:
                self.canvas.create_rectangle(465, 158, 655, 188, fill="#347b3d", outline="#e2b45f", width=2)
                self.canvas.create_text(560, 173, text="✓ İNŞA EDİLDİ", fill="white", font=("Courier", 9, "bold"))
            else:
                self.canvas.create_rectangle(465, 158, 655, 188, fill="#8b552f", outline="#e2b45f", width=2)
                self.canvas.create_text(560, 173, text=f"İNŞA ET  •  {AHIR_MALIYET} TL", fill="white", font=("Courier", 9, "bold"))

            acik = self.acik_hayvanlar()
            if not acik:
                self.canvas.create_text(320, 260, text="Hayvan tezgâhı\nÖnce çalışma masasından kümes ya da ahır kur.", fill="#654326", font=("Courier", 10, "bold"),width=350,justify="center")
            else:
                for i, tur in enumerate(acik):
                    y1 = 205 + i * 48
                    y2 = y1 + 42
                    bilgi = HAYVAN_BILGILERI[tur]
                    secili = (tur == self.secili_hayvan)
                    renk = "#f8e7bd" if secili else "#fff7e5"
                    self.canvas.create_rectangle(130, y1, 500, y2, fill=renk, outline="#bd7b31" if secili else "#d5b98b", width=2 if secili else 1)
                    self.pazar_ikon(157, (y1+y2)//2, tur, hayvan=True)
                    self.canvas.create_text(182, (y1 + y2) // 2, text=bilgi["ad"], fill="#49321f", font=("Courier", 10, "bold"), anchor="w", width=110)
                    self.canvas.create_text(320, (y1 + y2) // 2, text=bilgi["urun"], fill="#765332", font=("Courier", 8), anchor="w", width=100)
                    self.canvas.create_text(480, (y1 + y2) // 2, text=f"{bilgi['fiyat']} TL", fill="#28743a", font=("Courier", 9, "bold"), anchor="e")

                self.canvas.create_rectangle(535, 180, 730, 480, fill="#ead3a6", outline="#a7753e", width=2)
                if self.secili_hayvan:
                    bilgi = HAYVAN_BILGILERI[self.secili_hayvan]
                    self.canvas.create_text(632, 194, text="HAYVAN KARTI", fill="#765332", font=("Courier", 9, "bold"))
                    self.pazar_ikon(632, 224, self.secili_hayvan, hayvan=True)
                    self.canvas.create_text(632, 251, text=bilgi["ad"], fill="#75472b", font=("Courier", 12, "bold"), width=180)
                    self.canvas.create_text(632, 271, text=f"Ürün: {bilgi['urun']}", fill="#8a5b27", font=("Courier", 9))
                    beslenme = HAYVAN_BESLENME[self.secili_hayvan]
                    self.canvas.create_text(632, 289, text=f"Yem: {beslenme['miktar']} {beslenme['yiyecek']} • {beslenme['sure']} saat", fill="#49321f", font=("Courier", 8, "bold"))
                    self.canvas.create_text(632, 305, text=f"Birim fiyat: {bilgi['fiyat']} TL", fill="#49321f", font=("Courier", 9, "bold"))
                    self.canvas.create_rectangle(540, 310, 585, 355, fill="#b71c1c", outline="white")
                    self.canvas.create_text(562, 332, text="-", fill="white", font=("Courier", 16, "bold"))
                    self.canvas.create_rectangle(675, 310, 720, 355, fill="#1b5e20", outline="white")
                    self.canvas.create_text(697, 332, text="+", fill="white", font=("Courier", 16, "bold"))
                    self.canvas.create_text(632, 332, text=str(self.hayvan_adet), fill="#75472b", font=("Courier", 15, "bold"))
                    toplam = self.hayvan_adet * bilgi["fiyat"]
                    self.canvas.create_text(632, 380, text=f"Toplam: {toplam} TL", fill="#28743a", font=("Courier", 11, "bold"), justify="center", width=180)
                    self.canvas.create_rectangle(540, 415, 720, 465, fill="#6a1b9a", outline="#ce93d8", width=2)
                    self.canvas.create_text(630, 440, text="HAYVAN AL", fill="white", font=("Courier", 12, "bold"))

            self.canvas.create_rectangle(130, 520, 250, 565, fill="#444", outline="#aaa", width=1)
            self.canvas.create_text(190, 542, text="← GERİ", fill="white", font=("Courier", 11, "bold"))

    def mektup_ciz(self):
        self.canvas.create_rectangle(0, 0, PENCERE_GENISLIGI, PENCERE_YUKSEKLIGI, fill="black", stipple="gray50", outline="")
        mx1, my1, mx2, my2 = 150, 40, 750, 610
        self.canvas.create_rectangle(mx1 + 4, my1 + 4, mx2 + 4, my2 + 4, fill="#000", outline="")
        self.canvas.create_rectangle(mx1, my1, mx2, my2, fill="#f4e4bc", outline="#8b5a2b", width=4)
        self.canvas.create_rectangle(mx1 + 8, my1 + 8, mx2 - 8, my2 - 8, fill="", outline="#c8a96b", width=1)

        self.canvas.create_text((mx1 + mx2) // 2, my1 + 30, text="📜 ESKİ DOSTUNDAN MEKTUP", fill="#5a3a1a", font=("Courier", 15, "bold"))
        self.canvas.create_line(mx1 + 40, my1 + 52, mx2 - 40, my1 + 52, fill="#a07840", width=1)

        self.canvas.create_text(
            mx1 + 40, my1 + 70,
            text=MEKTUP_METNI,
            fill="#2b1a0a", font=("Georgia", 9),
            anchor="nw", width=(mx2 - mx1 - 80), justify="left"
        )

        if self.mektup_odulu_alindi:
            self.canvas.create_text(
                450, 525,
                text="🎁 Hediye: 5 Buğday Tohumu envanterine eklendi!",
                fill="#2e7d32", font=("Courier", 9, "bold")
            )

        self.canvas.create_rectangle(330, 555, 570, 592, fill="#8b4513", outline="#3b1f0b", width=2)
        self.canvas.create_text(450, 573, text="MEKTUBU KAPAT ✉", fill="#fff8e1", font=("Courier", 11, "bold"))


if __name__ == "__main__":
    root = tk.Tk()
    oyun = Oyun(root)
    root.mainloop()
