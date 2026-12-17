# İP11: Kapsam ve Hedef Kitle Kararı (Kişi C)

Bu doküman, DDI karar destek sisteminin hedef
kitlesini ve proje kapsamını tanımlamaktadır.

---

## 1. Hedef Kitle Tablosu

| Değerlendirme Kriteri | Hasta / Hasta Yakını |
| :--- | :--- |
| **Girdi Beklentisi** | Ticari ilaç adı, barkod okutma veya reçete fotoğrafı (OCR). Etken madde bilgisi zorunlu değildir. |
| **Dil ve Anlatım Tonu** | Sade, tıbbi jargondan arındırılmış, anlaşılır ve panik yaratmayan Türkçe anlatım. |
| **Hukuki ve Klinik Risk** | Hastanın kendi kendine ilaç kullanımını değiştirmesini önlemeye yönelik güvenlik uyarıları. |
| **Arayüz** | Kullanıcı dostu tasarım, büyük butonlar ve anlaşılır risk göstergeleri. |

---

## 2. Proje Kapsamı

### Hedef Kitle: Hasta ve Hasta Yakınları

Projenin hedef kitlesi Türkiye'de ilaç
kullanan hastalar ve hasta yakınlarıdır.

### Gerekçe

- Türkiye'ye özgü ticari ilaç adlarıyla sorgulama
  yapılabilen Türkçe bir ilaç etkileşimi
  bilgilendirme platformu geliştirmek.

- TİTCK ve SKRS veri kaynakları sayesinde,
  kullanıcılardan etken madde veya ATC kodu
  bilgisi beklenmeden ticari ilaç adı veya
  barkod ile sorgulama yapılmasını sağlamak.

- Reçete fotoğrafı (OCR), ilaç kutusu fotoğrafıyla ilaçların
  tanınmasını sağlamak.

- Bilinen ilaç etkileşimlerini ve yapay zekâ
  destekli etkileşim tahminlerini birbirinden
  ayırarak kullanıcıya sunmak.

### Arayüz ve Tasarım İlkeleri

- **Arayüz Dili:** Sade, anlaşılır, yönlendirici
  ve hastada panik yaratmayan Türkçe anlatım.

- **Şiddet Gösterimi:**
  - 🔴 **Kırmızı (Ciddi Etkileşim):**
    Hekiminize veya eczacınıza danışınız.
  - 🟡 **Sarı (Orta Risk):**
    Etkileşim hakkında hekiminize veya
    eczacınıza danışınız.
  - 🟢 **Yeşil (Düşük Risk):**
    Bilinen düşük riskli etkileşim hakkında
    bilgilendirme.
  - ⚪ **Gri (Bilinmeyen):**
    Etkileşim hakkında yeterli veri
    bulunmamaktadır.

- **Yapay Zekâ Tahminleri:** Tahmini sonuçlar,
  doğrulanmış etkileşim bilgilerinden ayrı
  olarak gösterilecektir.

- **Uyarı Metni Gereksinimi:**
  Her sonuç ekranında aşağıdaki uyarı
  yer alacaktır:

  *"Bu sistem yalnızca bilgilendirme amaçlıdır
  ve tıbbi teşhis/tedavi yerine geçmez.
  Hekiminize veya eczacınıza danışmadan
  ilaç kullanımınızı değiştirmeyiniz."*

### Öne Çıkan Kullanıcı Hikâyesi

*"Bir hasta yakını olarak, yakınımın kullandığı
ilaçların kutu isimlerini yazarak aralarındaki
olası etkileşimleri sade ve anlaşılır bir dille
görmek istiyorum."*

---

## 3. %70 Kapsama İfadesi ve Toplantı Yanıtı

İkinci hafta görev dağılımının İP11 bölümünde
(s. 9) ve veri birleştirme planının İP11 bölümünde
(s. 12) %70 kapsama hedefi yer almıyor.

Veri birleştirme planının 24. sayfasında geçen
%70/%10/%20, TDC veri bölme oranıdır.

Eski rapora %70 kapsama ifadesinin hangi
kaynaktan girdiği doğrulanamadı.

**Toplantıda verilecek ortak yanıt:**

İncelediğimiz planlarda %70 kapsama hedefi
bulunmuyor. Eski taslaktaki ifadeyi destekleyen
bir kaynak saptayamadığımız için kaldırdık.

Elde bulunan verilerle hesaplanan ürün eşleşme
sayıları ve kullanılan payda İP6 raporunun
Tablo 12’sinde yer alıyor.

[İP6 raporu](eda_raporu_b.md#4-grafik-e10-kullanıcı-arama-ve-entegrasyon-kapsam-hunisi)
