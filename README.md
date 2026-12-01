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


<img width="3000" height="2140" alt="csv_er_diyagrami" src="https://github.com/user-attachments/assets/cd63d46c-aae5-4983-9e64-80d0b7e221cf" />


