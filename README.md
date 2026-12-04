# ddi-final
veri setlerinin drive linki:
https://drive.google.com/drive/folders/1OmzXHgf6cb4V_AuNym10nFwKr6MsENet?usp=drive_link

haftalık ilerleme raporu:
https://drive.google.com/drive/folders/1NIohICIuB5KZGSNH_QyujoNrettiY1mA?usp=drive_link


## Sistem Çalışma Akışı

```mermaid
flowchart TD
    A["Kullanıcı 2 İlaç Seçer (veya Reçete Fotoğrafı Yükler)"] --> B{"DDInter Veritabanında Kayıtlı mı?"}
    B -- "EVET (Kayıtlı)" --> C["Kural Tabanlı Sonuç Göster (DDInter Verisi):<br/>'Bilinen Şiddetli Etkileşim (Major)'"]
    B -- "HAYIR (Kayıtsız / Yeni İlaç)" --> D["Yapay Zekâ (ML Modeli) Devreye Girer!<br/>Molekül Yapılarını (SMILES) İnceler"]
    D --> E["Yapay Zekâ Tahmini Göster:<br/>'Tahmini Etkileşim Olasılığı: %89 (Grup 14 Yan Etki)'"]
```


.<img width="3000" height="2140" alt="csv_er_diyagrami-1" src="https://github.com/user-attachments/assets/575119fe-74c0-4411-bc0d-677761162ce4" />


.<img width="3000" height="1814" alt="veri_akisi_diyagrami" src="https://github.com/user-attachments/assets/bf6ea825-58ea-4a2b-ad98-9f07fabad3bb" />


.<img width="3000" height="1910" alt="basit_ornek_ve_esleme_yollari" src="https://github.com/user-attachments/assets/2bee45ad-b498-4654-bc44-25d1333e75d5" />


