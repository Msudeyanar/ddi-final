"""
Uçtan Uca Etkileşim Kontrol Motoru (İP7)
=========================================
Proje: DDI-Final / İP7: Uçtan Uca Test
Yazar: Kişi B

Şartname Gereksinimi:
- etkilesim_kontrol(urun_listesi: list[str]) -> pd.DataFrame
- Karakter Katlama: ı ile i, İ ile I aynı harf sayılır.
- Girdi: Ticari ürün adları (örn. ['Arveles', 'Coumadin', 'Klacid'])
- Çıktı: Her ikili çift için etken maddeler, DDInter kimlikleri, bulundu/bulunmadı durumu ve şiddet tablosu (DataFrame).

Danışman ve Kullanım Koşulları Uyumu:
- Kayıt bulunamayan çiftler için "Etkileşim Yok" yerine "Kayıt bulunamadı" yazılır.
- Test ilaçlarına özel puanlama ve marka takma adları (alias) kullanılmaz; genel ve nesnel ürün seçimi uygulanır.
- Gerçekte seçilen ürünün adı gösterilir.
"""

from __future__ import annotations

import itertools
import os
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
INTERIM_DIR = BASE_DIR / "data" / "interim"

# DDInter indirme dosyası bulunmayan eksik ATC sınıfları (Kayıp analizi kuralı: C, G, J, M, N, S)
EKSIK_ATC_GRUPLARI = frozenset({"C", "G", "J", "M", "N", "S"})

# Tekil etken madde yerine WHO/TİTCK jenerik grup açıklaması taşıyan metin anahtarları
JENERIK_GRUP_ANAHTARLARI = (
    "combinations",
    "combination",
    "other ",
    "various",
    "excl.",
    "preparations",
    "kombine",
    "diger ",
)


def katla(text: Any) -> str:
    """
    Şartname Arama Kuralı:
    Hem ürün adı hem kullanıcı girişi aynı biçimde katlanır (ı ile i, İ ile I aynı harf).
    Aksi halde 'klacid' araması 'KLACID'i bulamaz.
    """
    if text is None or pd.isna(text):
        return ""
    t = str(text)
    # Türkçe İ/ı katlama
    t = t.replace("İ", "i").replace("I", "i").replace("ı", "i").lower()
    return re.sub(r"\s+", " ", t).strip()


def ddinter_num(ddinter_id: str) -> int:
    """
    Adım 5 Kuralı: DDInterID'nin sayısal kısmını ayıklar (metin sıralaması kullanılmaz).
    'DDInter1263' -> 1263
    """
    if not isinstance(ddinter_id, str):
        return 0
    m = re.search(r"(\d+)$", ddinter_id.strip())
    return int(m.group(1)) if m else 0


def cift_anahtari(id_1: str, id_2: str) -> tuple[str, str]:
    """
    İki DDInter kimliğini sayısal ID sırasına göre (küçük, büyük) olarak normalize eder.
    """
    a = str(id_1).strip()
    b = str(id_2).strip()
    if (ddinter_num(a), a) <= (ddinter_num(b), b):
        return (a, b)
    return (b, a)


class EtkilesimMotoru:
    """
    TİTCK Ruhsatlı Ürünler, Etken Maddeler ve DDInter Etkileşim verilerini
    belleğe yükleyip hızlı ikili etkileşim sorgulaması yapan motor.
    """

    def __init__(self, interim_dir: Path = INTERIM_DIR, yol_d_path: Optional[Path] = None):
        self.interim_dir = interim_dir
        self.df_urun: Optional[pd.DataFrame] = None
        self.df_urun_etken: Optional[pd.DataFrame] = None
        self.df_etken_madde: Optional[pd.DataFrame] = None
        self.df_etkilesim: Optional[pd.DataFrame] = None
        self._etkilesim_dict: dict[tuple[str, str], dict[str, Any]] = {}
        self._belge_bekleyen_barkodlar: set[str] = set()
        self._yukle()
        self._yol_d_bilesenleri = self._yol_d_yukle(
            yol_d_path if yol_d_path is not None else BASE_DIR / "config" / "yol_d_urun_esleme.csv"
        )

    def _yukle(self):
        """Tüm gerekli ara tabloları yükler ve indeksler."""
        urun_path = self.interim_dir / "urun.csv"
        ue_path = self.interim_dir / "urun_etken.csv"
        em_path = self.interim_dir / "etken_madde.csv"
        etk_path = self.interim_dir / "etkilesim.csv"

        if not all(p.exists() for p in [urun_path, ue_path, em_path, etk_path]):
            raise FileNotFoundError(
                f"Gerekli ara veri dosyaları bulunamadı! {self.interim_dir} dizinini kontrol edin."
            )

        self.df_urun = pd.read_csv(urun_path, dtype={"barkod": str}, low_memory=False)
        self.df_urun_etken = pd.read_csv(ue_path, dtype={"barkod": str}, low_memory=False)
        self.df_etken_madde = pd.read_csv(em_path, low_memory=False)
        self.df_etkilesim = pd.read_csv(etk_path, low_memory=False)

        self.df_urun["barkod"] = self.df_urun["barkod"].str.strip().replace("", pd.NA)
        self.df_urun_etken["barkod"] = self.df_urun_etken["barkod"].str.strip().replace("", pd.NA)

        # Hızlı arama için katlanmış ürün adlarını hazırla
        self.df_urun["urun_adi_katlanmis"] = self.df_urun["urun_adi"].apply(katla)

        # Barkod -> Bileşen listesi haritası
        self._barkod_bilesen_map = (
            self.df_urun_etken.groupby("barkod")["bilesen_tr"].apply(list).to_dict()
        )

        # bilesen_tr -> etken madde meta bilgileri haritası
        self._etken_meta_map = {}
        for _, row in self.df_etken_madde.iterrows():
            b_tr = str(row["bilesen_tr"]).strip()
            raw_dd_id = row.get("ddinter_id")
            dd_id = str(raw_dd_id).strip() if pd.notna(raw_dd_id) and str(raw_dd_id).strip() else None
            self._etken_meta_map[b_tr] = {
                "bilesen_tr": b_tr,
                "ad_en": row.get("ad_en") if pd.notna(row.get("ad_en")) else None,
                "atc": row.get("atc") if pd.notna(row.get("atc")) else None,
                "atc_ana": row.get("atc_ana") if pd.notna(row.get("atc_ana")) else None,
                "ddinter_id": dd_id,
                "yol": row.get("yol") if pd.notna(row.get("yol")) else "eslesmedi",
            }

        yol_d_tam_ad = BASE_DIR / "config" / "yol_d_bilesen_esleme.csv"
        if yol_d_tam_ad.exists():
            kurallar = pd.read_csv(yol_d_tam_ad, dtype=str, keep_default_na=False)
            kurallar["bilesen_tr"] = kurallar["bilesen_tr"].str.strip()
            if kurallar["bilesen_tr"].duplicated().any():
                raise ValueError("Yol D bileşen tablosunda yinelenen ad var.")
            for kural in kurallar.itertuples(index=False):
                meta = self._etken_meta_map.get(kural.bilesen_tr)
                dd_id = kural.ddinter_id.strip()
                if meta is not None and not meta["ddinter_id"] and dd_id:
                    meta.update(ad_en=kural.ad_en.strip(), ddinter_id=dd_id, yol="D")

        # Etkileşim çiftleri hızlı sorgu sözlüğü: sayısal ID sırasına göre (min_id, max_id) -> row dict
        for _, row in self.df_etkilesim.iterrows():
            id_a = str(row["id_1"]).strip()
            id_b = str(row["id_2"]).strip()
            cift_key = cift_anahtari(id_a, id_b)
            self._etkilesim_dict[cift_key] = {
                "id_1": id_a,
                "id_2": id_b,
                "drug_1": row["drug_1"],
                "drug_2": row["drug_2"],
                "siddet": row["siddet"],
                "siddet_celiski": row.get("siddet_celiski", 0),
                "kaynak_dosyalar": row.get("kaynak_dosyalar", ""),
            }

    def _yol_d_yukle(self, path: Path) -> dict:
        if not path.exists():
            return {}

        kararlar = pd.read_csv(path, dtype=str, keep_default_na=False)
        kararlar["barkod"] = kararlar["barkod"].str.strip()
        kararlar["durum"] = kararlar["durum"].str.strip()

        urun_ham_etkenler = {
            urun.barkod: katla(urun.etkin_madde_ham)
            for urun in self.df_urun.itertuples(index=False)
            if pd.notna(urun.barkod) and urun.barkod and pd.notna(urun.etkin_madde_ham)
        }

        def _eslesen_ambalaj_barkodlari(kaynak_barkod: str, urun_adi_yol: str) -> list[str]:
            """
            Yalnızca tam kelime sınırı (^k\\b) ile başlayan ve kaynak barkodla birebir aynı
            etkin_madde_ham metnine sahip ambalaj boyutu varyantlarını döndürür.
            """
            k = katla(urun_adi_yol)
            kaynak_ham = urun_ham_etkenler.get(kaynak_barkod, "")
            if not k or not kaynak_ham:
                return []
            eslesen = self.df_urun[
                self.df_urun["urun_adi_katlanmis"].str.contains(
                    rf"^{re.escape(k)}\b", regex=True, na=False
                )
            ]
            return [
                b
                for b in eslesen["barkod"].dropna()
                if b and urun_ham_etkenler.get(b, "") == kaynak_ham
            ]

        # 1. Belge bekleyen ürünleri tespit et (Yol D: urun_belgesi_bekliyor)
        bekleyen = kararlar[kararlar["durum"] == "urun_belgesi_bekliyor"].copy()
        for satir in bekleyen.itertuples(index=False):
            if satir.barkod:
                self._belge_bekleyen_barkodlar.add(satir.barkod)
            if satir.urun:
                for b in _eslesen_ambalaj_barkodlari(satir.barkod, satir.urun):
                    self._belge_bekleyen_barkodlar.add(b)

        # 2. Aktif Yol D kararlarını yükle
        aktif = kararlar[kararlar["durum"] != "urun_belgesi_bekliyor"].copy()
        aktif["sira"] = aktif["sira"].astype(int)
        if aktif.duplicated(["barkod", "sira"]).any():
            raise ValueError("Yol D dosyasında tekrarlanan barkod ve sıra var.")

        urun_atcleri = {
            urun.barkod: str(urun.atc_final).strip()[:1]
            for urun in self.df_urun.itertuples(index=False)
            if pd.notna(urun.barkod) and urun.barkod and pd.notna(urun.atc_final)
        }
        bilesenler = {}
        for barkod, grup in aktif.sort_values("sira").groupby("barkod"):
            urun_adi_yol = grup["urun"].iloc[0] if "urun" in grup.columns else ""
            comp_list = []
            for satir in grup.itertuples(index=False):
                dd_id = satir.ddinter_id.strip() or None
                comp_list.append(
                    {
                        "bilesen_tr": satir.bilesen.strip(),
                        "ad_en": None,
                        "atc": None,
                        "atc_ana": urun_atcleri.get(barkod),
                        "ddinter_id": dd_id,
                        "yol": ("C" if satir.durum == "mevcut_yol_c" else "D")
                        if dd_id
                        else "eslesmedi",
                    }
                )
            bilesenler[barkod] = comp_list

            # Ambalaj boyutu varyantlarına da yay (örn. BENORAL 30/50 tablet, POLIVIT C 30/500/1000 tablet)
            if urun_adi_yol:
                for var_barkod in _eslesen_ambalaj_barkodlari(barkod, urun_adi_yol):
                    if var_barkod not in bilesenler:
                        bilesenler[var_barkod] = [
                            dict(c, atc_ana=urun_atcleri.get(var_barkod, c["atc_ana"]))
                            for c in comp_list
                        ]

        return bilesenler

    def urun_bul(self, sorgu: str) -> dict[str, Any]:
        """
        Kullanıcı girdisini arar.
        Hiçbir ilaca özel istisna veya takma ad içermez; genel ve nesnel kurallarla arama yapar:
        1. Önce tam kelime sınırı ile arama yapılır (\bsorgu\b).
        2. Bulunamazsa alt dize (substring) araması yapılır.
        3. Birden fazla aday varsa genel farmasötik sıralama uygulanır:
           - Tam kelime sınırı eşleşmesi önceliklidir.
           - İsmin sorgu ile başlaması önceliklidir.
           - Standart katı oral formlar (tablet, kapsül, film kaplı) önceliklidir.
           - Eşitlik durumunda alfabetik ürün adı esas alınır.
        """
        katli_sorgu = katla(sorgu)
        if not katli_sorgu:
            return {
                "girdi": sorgu,
                "bulundu": False,
                "urun_adi": None,
                "barkod": None,
                "aday_sayisi": 0,
                "kapsam_disi": False,
                "bilesenler": [],
            }

        # 1. Kelime sınırı ile arama
        mask = self.df_urun["urun_adi_katlanmis"].str.contains(
            rf"\b{re.escape(katli_sorgu)}\b", regex=True, na=False
        )
        if not mask.any():
            # 2. Alt dize araması (regex=False olduğundan re.escape uygulanmaz)
            mask = self.df_urun["urun_adi_katlanmis"].str.contains(
                katli_sorgu, regex=False, na=False
            )

        if not mask.any():
            return {
                "girdi": sorgu,
                "bulundu": False,
                "urun_adi": None,
                "barkod": None,
                "aday_sayisi": 0,
                "kapsam_disi": False,
                "bilesenler": [],
            }

        adaylar = self.df_urun[mask].copy()
        aday_sayisi = len(adaylar)

        # Genel ve nesnel aday sıralama kriterleri:
        adaylar["_is_word"] = adaylar["urun_adi_katlanmis"].str.contains(
            rf"\b{re.escape(katli_sorgu)}\b", regex=True, na=False
        )
        adaylar["_starts_with"] = adaylar["urun_adi_katlanmis"].str.startswith(katli_sorgu)
        adaylar["_is_tablet_kapsul"] = adaylar["urun_adi_katlanmis"].str.contains(
            r"\b(?:tablet|kaps[uü]l|film kapli)\b", regex=True, na=False
        )

        sirali = adaylar.sort_values(
            by=["_is_word", "_starts_with", "_is_tablet_kapsul", "urun_adi"],
            ascending=[False, False, False, True],
        )
        temsilci = sirali.iloc[0]
        raw_barkod = temsilci["barkod"]
        barkod = raw_barkod if pd.notna(raw_barkod) and raw_barkod else None
        urun_adi_gosterim = temsilci["urun_adi"]
        kapsam_disi_val = temsilci.get("kapsam_disi", 0)
        kapsam_disi = bool(pd.notna(kapsam_disi_val) and int(kapsam_disi_val) == 1)

        bilesen_adlari = self._barkod_bilesen_map.get(barkod, []) if barkod else []
        barkod_anahtari = barkod or ""

        # Yol D Belge Doğrulaması Bekleyen Ürün Kontrolü (Hatalı otomatik ayrıştırma yerine)
        if barkod_anahtari in self._belge_bekleyen_barkodlar:
            bilesen_detaylari = [
                {
                    "bilesen_tr": "Bileşen doğrulaması bekleniyor",
                    "ad_en": None,
                    "atc": None,
                    "atc_ana": None,
                    "ddinter_id": None,
                    "yol": "bekliyor",
                    "durum": "urun_belgesi_bekliyor",
                }
            ]
        else:
            yol_d_kayitlari = self._yol_d_bilesenleri.get(barkod_anahtari, [])
            bilesen_detaylari = [dict(c) for c in yol_d_kayitlari]

            if not bilesen_detaylari:
                for b_tr in bilesen_adlari:
                    meta = self._etken_meta_map.get(
                        b_tr,
                        {
                            "bilesen_tr": b_tr,
                            "ad_en": None,
                            "atc": None,
                            "atc_ana": None,
                            "ddinter_id": None,
                            "yol": "eslesmedi",
                        },
                    )
                    bilesen_detaylari.append(meta)

        return {
            "girdi": sorgu,
            "bulundu": True,
            "urun_adi": urun_adi_gosterim,
            "barkod": barkod,
            "aday_sayisi": aday_sayisi,
            "kapsam_disi": kapsam_disi,
            "bilesenler": bilesen_detaylari,
        }

    def cift_etkilesim_sorgula(
        self,
        urun_info_1: dict[str, Any],
        urun_info_2: dict[str, Any],
    ) -> list[dict[str, Any]]:
        """
        İki ürün arasındaki tüm bileşen çiftlerinin etkileşimini kontrol eder.
        """
        sonuclar = []

        if not urun_info_1["bulundu"] or not urun_info_2["bulundu"]:
            bulunamayan = []
            if not urun_info_1["bulundu"]:
                bulunamayan.append(urun_info_1["girdi"])
            if not urun_info_2["bulundu"]:
                bulunamayan.append(urun_info_2["girdi"])

            sonuclar.append(
                {
                    "urun_1": urun_info_1["girdi"] if not urun_info_1["bulundu"] else urun_info_1["urun_adi"],
                    "urun_2": urun_info_2["girdi"] if not urun_info_2["bulundu"] else urun_info_2["urun_adi"],
                    "etken_1": "-",
                    "etken_2": "-",
                    "atc_gruplari": "-",
                    "ddinter_id_1": "-",
                    "ddinter_id_2": "-",
                    "durum": "Ürün Bulunamadı",
                    "siddet": "-",
                    "kaynak_dosyalar": "-",
                    "aciklama": f"Şu ilaç(lar) TİTCK ruhsatlı listesinde bulunamadı: {', '.join(bulunamayan)}.",
                }
            )
            return sonuclar

        # Kural 4 (Veri Birleştirme Planı s. 2): kapsam_disi=1 ürünler etkileşim analizine girmez
        kapsam_disi_urunler = []
        if urun_info_1.get("kapsam_disi"):
            kapsam_disi_urunler.append(urun_info_1["urun_adi"])
        if urun_info_2.get("kapsam_disi"):
            kapsam_disi_urunler.append(urun_info_2["urun_adi"])

        if kapsam_disi_urunler:
            def _format_kapsam_etken(info: dict[str, Any]) -> str:
                if info.get("kapsam_disi"):
                    return "Kapsam Dışı"
                adlar = [c.get("ad_en") or c["bilesen_tr"] for c in info.get("bilesenler", [])]
                return ", ".join(adlar) if adlar else "-"

            sonuclar.append(
                {
                    "urun_1": urun_info_1["urun_adi"],
                    "urun_2": urun_info_2["urun_adi"],
                    "etken_1": _format_kapsam_etken(urun_info_1),
                    "etken_2": _format_kapsam_etken(urun_info_2),
                    "atc_gruplari": "-",
                    "ddinter_id_1": "-",
                    "ddinter_id_2": "-",
                    "durum": "Kapsam Dışı Ürün",
                    "siddet": "-",
                    "kaynak_dosyalar": "-",
                    "aciklama": (
                        "Kural 4 gereği kapsam dışı (kapsam_disi=1: V06/V07 veya 5+ bileşenli B05) "
                        f"işaretlenen ürün(ler) etkileşim analizine dahil edilmez: {', '.join(kapsam_disi_urunler)}."
                    ),
                }
            )
            return sonuclar

        bilesenler_1 = urun_info_1["bilesenler"]
        bilesenler_2 = urun_info_2["bilesenler"]

        if not bilesenler_1 or not bilesenler_2:
            sonuclar.append(
                {
                    "urun_1": urun_info_1["urun_adi"],
                    "urun_2": urun_info_2["urun_adi"],
                    "etken_1": "-",
                    "etken_2": "-",
                    "atc_gruplari": "-",
                    "ddinter_id_1": "-",
                    "ddinter_id_2": "-",
                    "durum": "Bileşen Ayrıştırılamadı",
                    "siddet": "-",
                    "kaynak_dosyalar": "-",
                    "aciklama": "Ürünün bileşen ayrıştırma tablosunda karşılığı bulunamadı.",
                }
            )
            return sonuclar

        # Kontrol: Belge doğrulaması bekleyen ürün kontrolü (Yol D: urun_belgesi_bekliyor)
        bekleyen_urunler = []
        if any(c.get("bilesen_tr") == "Bileşen doğrulaması bekleniyor" or c.get("durum") == "urun_belgesi_bekliyor" for c in bilesenler_1):
            bekleyen_urunler.append(urun_info_1["urun_adi"])
        if any(c.get("bilesen_tr") == "Bileşen doğrulaması bekleniyor" or c.get("durum") == "urun_belgesi_bekliyor" for c in bilesenler_2):
            bekleyen_urunler.append(urun_info_2["urun_adi"])

        if bekleyen_urunler:
            def _format_etken(bilesenler):
                if any(c.get("bilesen_tr") == "Bileşen doğrulaması bekleniyor" or c.get("durum") == "urun_belgesi_bekliyor" for c in bilesenler):
                    return "Bileşen doğrulaması bekleniyor"
                adlar = [c.get("ad_en") or c["bilesen_tr"] for c in bilesenler]
                return ", ".join(adlar)

            sonuclar.append(
                {
                    "urun_1": urun_info_1["urun_adi"],
                    "urun_2": urun_info_2["urun_adi"],
                    "etken_1": _format_etken(bilesenler_1),
                    "etken_2": _format_etken(bilesenler_2),
                    "atc_gruplari": "-",
                    "ddinter_id_1": "-",
                    "ddinter_id_2": "-",
                    "durum": "Bileşen doğrulaması bekleniyor",
                    "siddet": "-",
                    "kaynak_dosyalar": "-",
                    "aciklama": f"Şu ürün(ler) için resmî ürün belgesi/KÜB doğrulaması beklenmektedir (Yol D): {', '.join(bekleyen_urunler)}.",
                }
            )
            return sonuclar

        for c1 in bilesenler_1:
            for c2 in bilesenler_2:
                raw_id_1 = c1.get("ddinter_id")
                raw_id_2 = c2.get("ddinter_id")
                id_1 = str(raw_id_1).strip() if raw_id_1 is not None and pd.notna(raw_id_1) and str(raw_id_1).strip() else None
                id_2 = str(raw_id_2).strip() if raw_id_2 is not None and pd.notna(raw_id_2) and str(raw_id_2).strip() else None
                atc_1 = c1.get("atc_ana") or "-"
                atc_2 = c2.get("atc_ana") or "-"

                ad_tr_1 = c1["bilesen_tr"]
                ad_en_1 = c1.get("ad_en")
                if ad_en_1 and ad_en_1.lower() != ad_tr_1.lower():
                    etken_str_1 = f"{ad_tr_1} ({ad_en_1})"
                else:
                    etken_str_1 = ad_tr_1 if not ad_en_1 else ad_en_1

                ad_tr_2 = c2["bilesen_tr"]
                ad_en_2 = c2.get("ad_en")
                if ad_en_2 and ad_en_2.lower() != ad_tr_2.lower():
                    etken_str_2 = f"{ad_tr_2} ({ad_en_2})"
                else:
                    etken_str_2 = ad_tr_2 if not ad_en_2 else ad_en_2

                ad_en_1_norm = (
                    str(ad_en_1).strip().lower()
                    if ad_en_1 is not None and pd.notna(ad_en_1) and str(ad_en_1).strip()
                    else ""
                )
                ad_en_2_norm = (
                    str(ad_en_2).strip().lower()
                    if ad_en_2 is not None and pd.notna(ad_en_2) and str(ad_en_2).strip()
                    else ""
                )
                katli_tr_1 = katla(ad_tr_1)
                katli_tr_2 = katla(ad_tr_2)

                # Durum 0: Aynı etken madde (çift doz) kontrolü — DDInter ID olmasa bile yakalanır
                ayni_ddinter = bool(id_1 and id_2 and id_1 == id_2)
                farkli_ddinter = bool(id_1 and id_2 and id_1 != id_2)
                jenerik_grup = any(k in ad_en_1_norm for k in JENERIK_GRUP_ANAHTARLARI) or any(
                    k in katli_tr_1 for k in JENERIK_GRUP_ANAHTARLARI
                )
                ayni_ad_en = bool(
                    not farkli_ddinter
                    and not jenerik_grup
                    and ad_en_1_norm
                    and ad_en_1_norm == ad_en_2_norm
                )
                ayni_ad_tr = bool(
                    not farkli_ddinter
                    and not jenerik_grup
                    and katli_tr_1
                    and katli_tr_1 == katli_tr_2
                )

                if ayni_ddinter or ayni_ad_en or ayni_ad_tr:
                    eslesme_notu = (
                        "aynı DDInter kimliği"
                        if ayni_ddinter
                        else ("aynı İngilizce etken madde adı" if ayni_ad_en else "aynı etken madde adı")
                    )
                    sonuclar.append(
                        {
                            "urun_1": urun_info_1["urun_adi"],
                            "urun_2": urun_info_2["urun_adi"],
                            "etken_1": etken_str_1,
                            "etken_2": etken_str_2,
                            "atc_gruplari": f"{atc_1} + {atc_2}",
                            "ddinter_id_1": id_1 or "-",
                            "ddinter_id_2": id_2 or "-",
                            "durum": "Aynı Etken Madde",
                            "siddet": "-",
                            "kaynak_dosyalar": "-",
                            "aciklama": f"İki ürün aynı etken maddeyi ({eslesme_notu}) içermektedir; mükerrer kullanım (çift doz) riski açısından değerlendirilmelidir.",
                        }
                    )
                    continue

                # Durum 1: DDInter kimliği yoksa (Eşleşmemiş madde)
                if not id_1 or not id_2:
                    eksikler = []
                    if not id_1:
                        eksikler.append(f"{c1['bilesen_tr']} (DDInter ID yok)")
                    if not id_2:
                        eksikler.append(f"{c2['bilesen_tr']} (DDInter ID yok)")

                    sonuclar.append(
                        {
                            "urun_1": urun_info_1["urun_adi"],
                            "urun_2": urun_info_2["urun_adi"],
                            "etken_1": etken_str_1,
                            "etken_2": etken_str_2,
                            "atc_gruplari": f"{atc_1} + {atc_2}",
                            "ddinter_id_1": id_1 or "-",
                            "ddinter_id_2": id_2 or "-",
                            "durum": "DDInter'da Yok",
                            "siddet": "-",
                            "kaynak_dosyalar": "-",
                            "aciklama": f"DDInter kataloğunda eşleşmeyen etken madde: {', '.join(eksikler)}.",
                        }
                    )
                    continue

                # Durum 2: İki ID de mevcut, etkileşim tablosunu sayısal ID anahtarıyla sorgula
                cift_key = cift_anahtari(id_1, id_2)

                if cift_key in self._etkilesim_dict:
                    etk = self._etkilesim_dict[cift_key]
                    siddet_degeri = etk["siddet"]
                    if siddet_degeri == "Unknown":
                        aciklama_etk = (
                            "DDInter veritabanında 'Şiddeti belirtilmemiş etkileşim' (Unknown) "
                            f"tespit edildi (Kaynak: Dosya {etk['kaynak_dosyalar']})."
                        )
                    else:
                        aciklama_etk = (
                            f"DDInter veritabanında {siddet_degeri} seviyesinde etkileşim tespit edildi "
                            f"(Kaynak: Dosya {etk['kaynak_dosyalar']})."
                        )
                    sonuclar.append(
                        {
                            "urun_1": urun_info_1["urun_adi"],
                            "urun_2": urun_info_2["urun_adi"],
                            "etken_1": etken_str_1,
                            "etken_2": etken_str_2,
                            "atc_gruplari": f"{atc_1} + {atc_2}",
                            "ddinter_id_1": id_1,
                            "ddinter_id_2": id_2,
                            "durum": "Etkileşim Var",
                            "siddet": siddet_degeri,
                            "kaynak_dosyalar": etk["kaynak_dosyalar"],
                            "aciklama": aciklama_etk,
                        }
                    )
                else:
                    # İki ID de var ama indirme dosyalarında kayıt yok
                    if atc_1 in EKSIK_ATC_GRUPLARI and atc_2 in EKSIK_ATC_GRUPLARI:
                        durum_str = "Eksik Grup (Olası Kayıp)"
                        aciklama_str = (
                            f"İki ilaç da DDInter indirme dosyası bulunmayan eksik grupta ({atc_1} ve {atc_2}). "
                            "Etkileşim DDInter web sitesinde mevcut olabilir ancak indirme dosyalarında yer almamaktadır."
                        )
                    else:
                        durum_str = "Kayıt bulunamadı"
                        aciklama_str = (
                            "Bu çift için kayıt bulunamadı. Bu, etkileşim olmadığı anlamına gelmez "
                            "(DDInter kullanım koşulları)."
                        )

                    sonuclar.append(
                        {
                            "urun_1": urun_info_1["urun_adi"],
                            "urun_2": urun_info_2["urun_adi"],
                            "etken_1": etken_str_1,
                            "etken_2": etken_str_2,
                            "atc_gruplari": f"{atc_1} + {atc_2}",
                            "ddinter_id_1": id_1,
                            "ddinter_id_2": id_2,
                            "durum": durum_str,
                            "siddet": "-",
                            "kaynak_dosyalar": "-",
                            "aciklama": aciklama_str,
                        }
                    )

        return sonuclar


_MOTOR: Optional[EtkilesimMotoru] = None


def get_motor() -> EtkilesimMotoru:
    global _MOTOR
    if _MOTOR is None:
        _MOTOR = EtkilesimMotoru()
    return _MOTOR


def etkilesim_kontrol(urun_listesi: list[str]) -> pd.DataFrame:
    """
    Şartname Zorunlu Fonksiyon İmzası:
    Verilen ticari ürün adları için tüm ikili çiftlerin durumunu döner.
    """
    if not urun_listesi or len(urun_listesi) < 2:
        return pd.DataFrame(
            columns=[
                "urun_1",
                "urun_2",
                "etken_1",
                "etken_2",
                "atc_gruplari",
                "ddinter_id_1",
                "ddinter_id_2",
                "durum",
                "siddet",
                "kaynak_dosyalar",
                "aciklama",
            ]
        )

    motor = get_motor()
    urun_bilgileri = []
    for u in urun_listesi:
        info = motor.urun_bul(u)
        urun_bilgileri.append(info)
        if info["bulundu"]:
            kapsam_notu = " [KAPSAM DIŞI]" if info.get("kapsam_disi") else ""
            print(
                f"🔍 [Arama: '{u}'] -> {info['aday_sayisi']} aday arasından seçildi: "
                f"'{info['urun_adi']}' (Barkod: {info['barkod']}){kapsam_notu}"
            )
        else:
            print(f"⚠️ [Arama: '{u}'] -> TİTCK ruhsatlı listesinde bulunamadı (0 aday).")

    tum_sonuclar: list[dict[str, Any]] = []
    for info1, info2 in itertools.combinations(urun_bilgileri, 2):
        cift_sonuclari = motor.cift_etkilesim_sorgula(info1, info2)
        tum_sonuclar.extend(cift_sonuclari)

    return pd.DataFrame(tum_sonuclar)


def sonuclari_yazdir(df: pd.DataFrame):
    """
    Etkileşim sonuçlarını terminalde sağa kayan karmaşık tablo yerine
    PDF sabit renk ve gösterim kurallarına uyumlu klinik kartlar olarak yazdırır.
    (Major: Kırmızı, Moderate: Turuncu, Minor: Yeşil, Unknown: Gri / Şiddeti belirtilmemiş etkileşim)
    """
    if df.empty:
        print("Sonuç bulunamadı.")
        return

    n_toplam = len(df)
    n_major = len(df[df["siddet"] == "Major"])
    n_mod = len(df[df["siddet"] == "Moderate"])
    n_minor = len(df[df["siddet"] == "Minor"])
    n_unk = len(df[df["siddet"] == "Unknown"])
    n_bekleyen = len(df[df["durum"] == "Bileşen doğrulaması bekleniyor"])
    n_kapsam_disi = len(df[df["durum"] == "Kapsam Dışı Ürün"])
    n_ayni = len(df[df["durum"] == "Aynı Etken Madde"])
    n_eksik_grup = len(df[df["durum"] == "Eksik Grup (Olası Kayıp)"])
    n_ddinter_yok = len(df[df["durum"] == "DDInter'da Yok"])
    n_urun_yok = len(df[df["durum"] == "Ürün Bulunamadı"])

    ozet_parcalar = []
    if n_major:
        ozet_parcalar.append(f"🔴 {n_major} Major")
    if n_mod:
        ozet_parcalar.append(f"🟠 {n_mod} Moderate")
    if n_minor:
        ozet_parcalar.append(f"🟢 {n_minor} Minor")
    if n_unk:
        ozet_parcalar.append(f"⚪ {n_unk} Şiddeti Belirtilmemiş")
    if n_bekleyen:
        ozet_parcalar.append(f"⏳ {n_bekleyen} KÜB Bekleyen")
    if n_kapsam_disi:
        ozet_parcalar.append(f"🚫 {n_kapsam_disi} Kapsam Dışı")
    if n_ayni:
        ozet_parcalar.append(f"ℹ️ {n_ayni} Aynı Etken")
    if n_eksik_grup:
        ozet_parcalar.append(f"⚠️ {n_eksik_grup} Eksik Grup")
    if n_ddinter_yok:
        ozet_parcalar.append(f"🔍 {n_ddinter_yok} DDInter'da Yok")
    if n_urun_yok:
        ozet_parcalar.append(f"❌ {n_urun_yok} Ürün Bulunamadı")

    print(
        f"\n📊 ÖZET ({n_toplam} İkili Kontrol):",
        " | ".join(ozet_parcalar)
        if ozet_parcalar
        else "Kayıtlı etkileşim bulunamadı (bu, etkileşim olmadığı anlamına gelmez).",
    )
    print("-" * 80)

    for sira, (_, r) in enumerate(df.iterrows(), start=1):
        siddet = str(r.get("siddet", "-"))
        durum = str(r.get("durum", "-"))

        if siddet == "Major":
            rozet = "🔴 MAJOR ETKİLEŞİM"
        elif siddet == "Moderate":
            rozet = "🟠 MODERATE ETKİLEŞİM"
        elif siddet == "Minor":
            rozet = "🟢 MINOR ETKİLEŞİM"
        elif siddet == "Unknown":
            rozet = "⚪ ŞİDDETİ BELİRTİLMEMİŞ ETKİLEŞİM"
        elif durum == "Bileşen doğrulaması bekleniyor":
            rozet = "⏳ KÜB BELGESİ BEKLENİYOR"
        elif durum == "Kapsam Dışı Ürün":
            rozet = "🚫 KAPSAM DIŞI ÜRÜN (KURAL 4)"
        elif durum == "Aynı Etken Madde":
            rozet = "ℹ️ AYNI ETKEN MADDE"
        elif durum == "Kayıt bulunamadı":
            rozet = "➖ KAYIT BULUNAMADI (Etkileşim Yok Demek Değildir)"
        elif durum == "Ürün Bulunamadı":
            rozet = "❌ ÜRÜN BULUNAMADI"
        elif durum == "DDInter'da Yok":
            rozet = "🔍 DDINTER'DA YOK"
        elif durum == "Eksik Grup (Olası Kayıp)":
            rozet = "⚠️ EKSİK GRUP (DDINTER VERİSİ YOK)"
        else:
            rozet = f"⚪ {durum}"

        u1 = r.get("urun_1", "-")
        u2 = r.get("urun_2", "-")
        e1 = r.get("etken_1", "-")
        e2 = r.get("etken_2", "-")
        id1 = r.get("ddinter_id_1", "-")
        id2 = r.get("ddinter_id_2", "-")
        aciklama = r.get("aciklama", "-")

        print(f"┌─ [{sira:02d}] {u1}  ⚡  {u2}")
        print(f"│    Etkenler : {e1} ({id1})  +  {e2} ({id2})")
        print(f"│    Durum    : {rozet}")
        print(f"└─   Açıklama : {aciklama}\n")


if __name__ == "__main__":
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 1000)
    pd.set_option("display.max_colwidth", None)

    print("\n" + "=" * 80)
    print("SENARYO 1: Standart Referans Senaryo (Arveles, Coumadin, Klacid)")
    print("Not: Coumadin TİTCK ruhsatlı listesinde pasif olduğundan bulunamaz.")
    print("=" * 80)
    df1 = etkilesim_kontrol(["Arveles", "Coumadin", "Klacid"])
    sonuclari_yazdir(df1)

    print("\n" + "=" * 80)
    print("SENARYO 1B: Ruhsatlı Varfarin ile Referans Senaryo (Arveles, Warfmadin, Klacid)")
    print("=" * 80)
    df1b = etkilesim_kontrol(["Arveles", "Warfmadin", "Klacid"])
    sonuclari_yazdir(df1b)

    print("\n" + "=" * 80)
    print("SENARYO 2: Kombine Ürün Senaryosu (Augmentin, Klacid, Aspirin)")
    print("=" * 80)
    df2 = etkilesim_kontrol(["Augmentin", "Klacid", "Aspirin"])
    sonuclari_yazdir(df2)

    print("\n" + "=" * 80)
    print("SENARYO 3: Kayıp / Eksik Ürün Senaryosu (Arveles, Parol, Cordarone)")
    print("=" * 80)
    df3 = etkilesim_kontrol(["Arveles", "Parol", "Cordarone"])
    sonuclari_yazdir(df3)

    print("\n" + "=" * 80)
    print("SENARYO 4: Yol D Doğrulama ve Belge Bekleyen Ürün Senaryosu (BEDOXINAL, BENORAL, POLIVIT C, Warfmadin)")
    print("=" * 80)
    df4 = etkilesim_kontrol(["BEDOXINAL", "BENORAL", "POLIVIT C", "Warfmadin"])
    sonuclari_yazdir(df4)
