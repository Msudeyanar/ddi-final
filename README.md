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



<svg xmlns="http://www.w3.org/2000/svg" width="2110" height="1505" viewBox="0 0 2110 1505">
  <defs>
    <style>
      .title { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 25px; font-weight: 700; fill: #0F172A; }
      .subtitle { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 13.5px; fill: #475569; }
      .zone-label { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 12px; font-weight: 700; letter-spacing: 0.6px; }
      .t-name { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 15px; font-weight: 700; fill: #FFFFFF; }
      .t-meta { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 10.5px; fill: #E2E8F0; }
      .c-name { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 12px; fill: #0F172A; }
      .c-name-bold { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 12px; font-weight: 700; fill: #0F172A; }
      .c-type { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 11px; fill: #64748B; }
      .badge-txt { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 9.5px; font-weight: 700; }
      .edge-lbl { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 11px; font-weight: 700; }
      .card-txt { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 11px; font-weight: 700; }
    </style>
    <filter id="shadow" x="-4%" y="-4%" width="108%" height="110%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#0F172A" flood-opacity="0.09"/>
    </filter>
    <marker id="arr-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1D4ED8"/>
    </marker>
    <marker id="arr-gray" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#64748B"/>
    </marker>
    <marker id="arr-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#047857"/>
    </marker>
  </defs>

  <!-- Arka plan -->
  <rect width="2110" height="1505" fill="#F8FAFC"/>

  <!-- Üst Başlık ve Lejant -->
  <text x="60" y="42" class="title">DDI-Final — CSV Veri Şeması ve Tablo İlişkileri (ER Diyagramı)</text>
  <text x="60" y="64" class="subtitle">14 doğrulanmış CSV dosyası (10 data/interim + 4 config) | Ana zincir soldan sağa, yan denetim ve Yol D bağlantıları kesişimsiz</text>

  <g transform="translate(1440, 22)">
    <rect x="0" y="0" width="605" height="44" rx="8" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.2"/>
    <rect x="16" y="13" width="16" height="16" rx="4" fill="#1D4ED8"/>
    <text x="40" y="25" class="subtitle" fill="#0F172A" font-weight="600">Ana Zincir (5 CSV)</text>
    <rect x="190" y="13" width="16" height="16" rx="4" fill="#475569"/>
    <text x="214" y="25" class="subtitle" fill="#0F172A" font-weight="600">Denetim / Arşiv (5 CSV)</text>
    <rect x="400" y="13" width="16" height="16" rx="4" fill="#047857"/>
    <text x="424" y="25" class="subtitle" fill="#0F172A" font-weight="600">Config / Kurallar (4 CSV)</text>
  </g>

  <!-- Bölge Çerçeveleri -->
  <!-- Üst Denetim / Taslak şeridi -->
  <rect x="38" y="84" width="1202" height="314" rx="14" fill="#F1F5F9" fill-opacity="0.7" stroke="#CBD5E1" stroke-width="1.2" stroke-dasharray="6,4"/>
  <text x="56" y="103" class="zone-label" fill="#475569">YAN DENETİM VE TASLAK TABLOLARI (data/interim — ÇALIŞMA ANINDA JOIN EDİLMEZ)</text>

  <!-- Ana Zincir L-şeklinde şerit (urun uzunluğu kadar solda iner, sağda y=808'de biter -> 0 çakışma) -->
  <path d="M 52,446 H 2058 Q 2072,446 2072,460 V 794 Q 2072,808 2058,808 H 428 Q 414,808 414,822 V 911 Q 414,925 400,925 H 52 Q 38,925 38,911 V 460 Q 38,446 52,446 Z" fill="#EFF6FF" fill-opacity="0.55" stroke="#BFDBFE" stroke-width="1.5" stroke-dasharray="6,4"/>
  <text x="1325" y="468" class="zone-label" fill="#1D4ED8">ANA ZİNCİR (SORGU MOTORU OMURGASI — SOLDAN SAĞA AKIŞ)</text>

  <!-- Bağımsız Kural Tabloları (config/) -->
  <rect x="938" y="1192" width="724" height="254" rx="12" fill="#ECFDF5" fill-opacity="0.55" stroke="#A7F3D0" stroke-width="1.2" stroke-dasharray="5,4"/>
  <text x="956" y="1214" class="zone-label" fill="#047857">BAĞIMSIZ KURAL TABLOLARI (config/ — KOD İÇİ KURAL)</text>

  <!-- Bağımsız Arşiv Tabloları -->
  <rect x="1706" y="830" width="366" height="616" rx="12" fill="#F1F5F9" fill-opacity="0.7" stroke="#CBD5E1" stroke-width="1.2" stroke-dasharray="5,4"/>
  <text x="1724" y="852" class="zone-label" fill="#475569">BAĞIMSIZ ARŞİV TABLOLARI (JOIN YOK)</text>

  <polyline points="390.0,549.0 496.0,549.0" fill="none" stroke="#1D4ED8" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" marker-end="url(#arr-blue)"/>
  <rect x="394.0" y="522.0" width="22" height="17" rx="4" fill="#FFFFFF" stroke="#1D4ED8" stroke-width="1"/>
  <text x="405.0" y="534.5" text-anchor="middle" class="card-txt" fill="#1D4ED8">1</text>
  <rect x="471.0" y="522.0" width="22" height="17" rx="4" fill="#FFFFFF" stroke="#1D4ED8" stroke-width="1"/>
  <text x="482.0" y="534.5" text-anchor="middle" class="card-txt" fill="#1D4ED8">N</text>
  <rect x="418.0" y="559.0" width="54.0" height="19" rx="4" fill="#FFFFFF" fill-opacity="0.96" stroke="#1D4ED8" stroke-width="0.9"/>
  <text x="445.0" y="572.5" text-anchor="middle" class="edge-lbl" fill="#1D4ED8">barkod</text>
  <polyline points="780.0,621.0 835.0,621.0 835.0,549.0 886.0,549.0" fill="none" stroke="#1D4ED8" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" marker-end="url(#arr-blue)"/>
  <rect x="785.0" y="628.0" width="22" height="17" rx="4" fill="#FFFFFF" stroke="#1D4ED8" stroke-width="1"/>
  <text x="796.0" y="640.5" text-anchor="middle" class="card-txt" fill="#1D4ED8">N</text>
  <rect x="861.0" y="523.0" width="22" height="17" rx="4" fill="#FFFFFF" stroke="#1D4ED8" stroke-width="1"/>
  <text x="872.0" y="535.5" text-anchor="middle" class="card-txt" fill="#1D4ED8">1</text>
  <rect x="795.5" y="575.0" width="79.0" height="19" rx="4" fill="#FFFFFF" fill-opacity="0.96" stroke="#1D4ED8" stroke-width="0.9"/>
  <text x="835.0" y="588.5" text-anchor="middle" class="edge-lbl" fill="#1D4ED8">bilesen_tr</text>
  <polyline points="1215.0,717.0 1270.0,717.0 1270.0,549.0 1321.0,549.0" fill="none" stroke="#1D4ED8" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" marker-end="url(#arr-blue)"/>
  <rect x="1220.0" y="691.0" width="22" height="17" rx="4" fill="#FFFFFF" stroke="#1D4ED8" stroke-width="1"/>
  <text x="1231.0" y="703.5" text-anchor="middle" class="card-txt" fill="#1D4ED8">N</text>
  <rect x="1296.0" y="523.0" width="22" height="17" rx="4" fill="#FFFFFF" stroke="#1D4ED8" stroke-width="1"/>
  <text x="1307.0" y="535.5" text-anchor="middle" class="card-txt" fill="#1D4ED8">1</text>
  <rect x="1230.5" y="623.0" width="79.0" height="19" rx="4" fill="#FFFFFF" fill-opacity="0.96" stroke="#1D4ED8" stroke-width="0.9"/>
  <text x="1270.0" y="636.5" text-anchor="middle" class="edge-lbl" fill="#1D4ED8">ddinter_id</text>
  <polyline points="1600.0,549.0 1726.0,549.0" fill="none" stroke="#1D4ED8" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" marker-end="url(#arr-blue)"/>
  <rect x="1604.0" y="522.0" width="22" height="17" rx="4" fill="#FFFFFF" stroke="#1D4ED8" stroke-width="1"/>
  <text x="1615.0" y="534.5" text-anchor="middle" class="card-txt" fill="#1D4ED8">1</text>
  <rect x="1701.0" y="522.0" width="22" height="17" rx="4" fill="#FFFFFF" stroke="#1D4ED8" stroke-width="1"/>
  <text x="1712.0" y="534.5" text-anchor="middle" class="card-txt" fill="#1D4ED8">N</text>
  <rect x="1646.0" y="521.0" width="54.0" height="19" rx="4" fill="#FFFFFF" fill-opacity="0.96" stroke="#1D4ED8" stroke-width="0.9"/>
  <text x="1673.0" y="534.5" text-anchor="middle" class="edge-lbl" fill="#1D4ED8">id_1</text>
  <polyline points="1624.0,549.0 1624.0,573.0 1726.0,573.0" fill="none" stroke="#1D4ED8" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" marker-end="url(#arr-blue)"/>
  <rect x="1701.0" y="582.0" width="22" height="17" rx="4" fill="#FFFFFF" stroke="#1D4ED8" stroke-width="1"/>
  <text x="1712.0" y="594.5" text-anchor="middle" class="card-txt" fill="#1D4ED8">N</text>
  <rect x="1646.0" y="581.0" width="54.0" height="19" rx="4" fill="#FFFFFF" fill-opacity="0.96" stroke="#1D4ED8" stroke-width="0.9"/>
  <text x="1673.0" y="594.5" text-anchor="middle" class="edge-lbl" fill="#1D4ED8">id_2</text>
  <polyline points="201.8,352.0 201.9,481.0" fill="none" stroke="#64748B" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6,4" marker-end="url(#arr-gray)"/>
  <rect x="160.8" y="359.0" width="34" height="17" rx="4" fill="#FFFFFF" stroke="#64748B" stroke-width="1"/>
  <text x="177.8" y="371.5" text-anchor="middle" class="card-txt" fill="#64748B">0..1</text>
  <rect x="172.9" y="460.0" width="22" height="17" rx="4" fill="#FFFFFF" stroke="#64748B" stroke-width="1"/>
  <text x="183.9" y="472.5" text-anchor="middle" class="card-txt" fill="#64748B">1</text>
  <rect x="212.8" y="408.5" width="54.0" height="19" rx="4" fill="#FFFFFF" fill-opacity="0.96" stroke="#64748B" stroke-width="0.9"/>
  <text x="239.8" y="422.0" text-anchor="middle" class="edge-lbl" fill="#64748B">barkod</text>
  <polyline points="575.0,332.0 575.0,420.0 343.8,420.0 343.8,481.0" fill="none" stroke="#64748B" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6,4" marker-end="url(#arr-gray)"/>
  <rect x="580.0" y="339.0" width="22" height="17" rx="4" fill="#FFFFFF" stroke="#64748B" stroke-width="1"/>
  <text x="591.0" y="351.5" text-anchor="middle" class="card-txt" fill="#64748B">N</text>
  <rect x="350.8" y="460.0" width="22" height="17" rx="4" fill="#FFFFFF" stroke="#64748B" stroke-width="1"/>
  <text x="361.8" y="472.5" text-anchor="middle" class="card-txt" fill="#64748B">1</text>
  <rect x="432.4" y="410.0" width="54.0" height="19" rx="4" fill="#FFFFFF" fill-opacity="0.96" stroke="#64748B" stroke-width="0.9"/>
  <text x="459.4" y="423.5" text-anchor="middle" class="edge-lbl" fill="#64748B">barkod</text>
  <polyline points="1052.5,390.0 1052.5,481.0" fill="none" stroke="#64748B" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6,4" marker-end="url(#arr-gray)"/>
  <rect x="1011.5" y="397.0" width="34" height="17" rx="4" fill="#FFFFFF" stroke="#64748B" stroke-width="1"/>
  <text x="1028.5" y="409.5" text-anchor="middle" class="card-txt" fill="#64748B">0..1</text>
  <rect x="1023.5" y="460.0" width="22" height="17" rx="4" fill="#FFFFFF" stroke="#64748B" stroke-width="1"/>
  <text x="1034.5" y="472.5" text-anchor="middle" class="card-txt" fill="#64748B">1</text>
  <rect x="1059.0" y="427.5" width="79.0" height="19" rx="4" fill="#FFFFFF" fill-opacity="0.96" stroke="#64748B" stroke-width="0.9"/>
  <text x="1098.5" y="441.0" text-anchor="middle" class="edge-lbl" fill="#64748B">bilesen_tr</text>
  <polyline points="1115.2,885.0 1115.2,836.0 1111.0,836.0 1111.0,791.0" fill="none" stroke="#047857" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" marker-end="url(#arr-green)"/>
  <rect x="1122.2" y="860.0" width="34" height="17" rx="4" fill="#FFFFFF" stroke="#047857" stroke-width="1"/>
  <text x="1139.2" y="872.5" text-anchor="middle" class="card-txt" fill="#047857">0..1</text>
  <rect x="1082.0" y="794.0" width="22" height="17" rx="4" fill="#FFFFFF" stroke="#047857" stroke-width="1"/>
  <text x="1093.0" y="806.5" text-anchor="middle" class="card-txt" fill="#047857">1</text>
  <rect x="1025.5" y="826.0" width="79.0" height="19" rx="4" fill="#FFFFFF" fill-opacity="0.96" stroke="#047857" stroke-width="0.9"/>
  <text x="1065.0" y="839.5" text-anchor="middle" class="edge-lbl" fill="#047857">bilesen_tr</text>
  <polyline points="1353.2,885.0 1353.2,740.0 1402.0,740.0 1402.0,623.0" fill="none" stroke="#047857" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" marker-end="url(#arr-green)"/>
  <rect x="1360.2" y="860.0" width="22" height="17" rx="4" fill="#FFFFFF" stroke="#047857" stroke-width="1"/>
  <text x="1371.2" y="872.5" text-anchor="middle" class="card-txt" fill="#047857">N</text>
  <rect x="1373.0" y="626.0" width="22" height="17" rx="4" fill="#FFFFFF" stroke="#047857" stroke-width="1"/>
  <text x="1384.0" y="638.5" text-anchor="middle" class="card-txt" fill="#047857">1</text>
  <rect x="1318.5" y="730.0" width="79.0" height="19" rx="4" fill="#FFFFFF" fill-opacity="0.96" stroke="#047857" stroke-width="0.9"/>
  <text x="1358.0" y="743.5" text-anchor="middle" class="edge-lbl" fill="#047857">ddinter_id</text>
  <polyline points="500.0,1039.0 225.0,1039.0 225.0,911.0" fill="none" stroke="#047857" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" marker-end="url(#arr-green)"/>
  <rect x="471.0" y="1014.0" width="22" height="17" rx="4" fill="#FFFFFF" stroke="#047857" stroke-width="1"/>
  <text x="482.0" y="1026.5" text-anchor="middle" class="card-txt" fill="#047857">N</text>
  <rect x="196.0" y="914.0" width="22" height="17" rx="4" fill="#FFFFFF" stroke="#047857" stroke-width="1"/>
  <text x="207.0" y="926.5" text-anchor="middle" class="card-txt" fill="#047857">1</text>
  <rect x="335.5" y="1013.0" width="54.0" height="19" rx="4" fill="#FFFFFF" fill-opacity="0.96" stroke="#047857" stroke-width="0.9"/>
  <text x="362.5" y="1026.5" text-anchor="middle" class="edge-lbl" fill="#047857">barkod</text>
  <polyline points="835.0,1135.0 1540.0,1135.0 1540.0,623.0" fill="none" stroke="#047857" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" marker-end="url(#arr-green)"/>
  <rect x="842.0" y="1110.0" width="22" height="17" rx="4" fill="#FFFFFF" stroke="#047857" stroke-width="1"/>
  <text x="853.0" y="1122.5" text-anchor="middle" class="card-txt" fill="#047857">N</text>
  <rect x="1547.0" y="626.0" width="22" height="17" rx="4" fill="#FFFFFF" stroke="#047857" stroke-width="1"/>
  <text x="1558.0" y="638.5" text-anchor="middle" class="card-txt" fill="#047857">1</text>
  <rect x="1143.2" y="1109.0" width="163.5" height="19" rx="4" fill="#FFFFFF" fill-opacity="0.96" stroke="#047857" stroke-width="0.9"/>
  <text x="1225.0" y="1122.5" text-anchor="middle" class="edge-lbl" fill="#047857">ddinter_id (24/56 dolu)</text>
  <g filter="url(#shadow)">
    <rect x="60" y="122" width="315" height="230" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.6"/>
    <path d="M 68,122 H 367 Q 375,122 375,130 V 174 H 60 V 130 Q 60,122 68,122 Z" fill="#475569"/>
    <text x="72" y="144" class="t-name">atc_celiski_siniflari</text>
    <text x="72" y="162" class="t-meta">12.578 satır | Kişi A (NB01) | 0..1 yan rapor</text>
    <text x="72" y="190" class="c-name-bold">barkod</text>
    <text x="365" y="190" text-anchor="end" class="c-type">varchar</text>
    <rect x="283.0" y="178" width="26.0" height="16" rx="3.5" fill="#F1F5F9"/>
    <text x="296.0" y="189" text-anchor="middle" class="badge-txt" fill="#334155">FK</text>
    <rect x="61" y="198" width="313" height="24" fill="#F8FAFC"/>
    <line x1="61" y1="198" x2="374" y2="198" stroke="#F1F5F9" stroke-width="1"/>
    <text x="72" y="214" class="c-name">urun_adi</text>
    <text x="365" y="214" text-anchor="end" class="c-type">varchar</text>
    <line x1="61" y1="222" x2="374" y2="222" stroke="#F1F5F9" stroke-width="1"/>
    <text x="72" y="238" class="c-name">etkin_madde_ham</text>
    <text x="365" y="238" text-anchor="end" class="c-type">varchar</text>
    <rect x="61" y="246" width="313" height="24" fill="#F8FAFC"/>
    <line x1="61" y1="246" x2="374" y2="246" stroke="#F1F5F9" stroke-width="1"/>
    <text x="72" y="262" class="c-name">atc_ruhsat</text>
    <text x="365" y="262" text-anchor="end" class="c-type">varchar</text>
    <line x1="61" y1="270" x2="374" y2="270" stroke="#F1F5F9" stroke-width="1"/>
    <text x="72" y="286" class="c-name">atc_skrs</text>
    <text x="365" y="286" text-anchor="end" class="c-type">varchar</text>
    <rect x="61" y="294" width="313" height="24" fill="#F8FAFC"/>
    <line x1="61" y1="294" x2="374" y2="294" stroke="#F1F5F9" stroke-width="1"/>
    <text x="72" y="310" class="c-name">atc_adi_skrs</text>
    <text x="365" y="310" text-anchor="end" class="c-type">varchar</text>
    <line x1="61" y1="318" x2="374" y2="318" stroke="#F1F5F9" stroke-width="1"/>
    <text x="72" y="334" class="c-name">atc_celiski_sinifi</text>
    <text x="365" y="334" text-anchor="end" class="c-type">varchar</text>
  </g>
  <g filter="url(#shadow)">
    <rect x="485" y="150" width="300" height="182" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.6"/>
    <path d="M 493,150 H 777 Q 785,150 785,158 V 202 H 485 V 158 Q 485,150 493,150 Z" fill="#475569"/>
    <text x="497" y="172" class="t-name">ayristirma_kontrol</text>
    <text x="497" y="190" class="t-meta">298 satır (291 barkod) | Kişi A (NB02)</text>
    <text x="497" y="218" class="c-name-bold">barkod</text>
    <text x="775" y="218" text-anchor="end" class="c-type">varchar</text>
    <rect x="693.0" y="206" width="26.0" height="16" rx="3.5" fill="#F1F5F9"/>
    <text x="706.0" y="217" text-anchor="middle" class="badge-txt" fill="#334155">FK</text>
    <rect x="486" y="226" width="298" height="24" fill="#F8FAFC"/>
    <line x1="486" y1="226" x2="784" y2="226" stroke="#F1F5F9" stroke-width="1"/>
    <text x="497" y="242" class="c-name">urun_adi</text>
    <text x="775" y="242" text-anchor="end" class="c-type">varchar</text>
    <line x1="486" y1="250" x2="784" y2="250" stroke="#F1F5F9" stroke-width="1"/>
    <text x="497" y="266" class="c-name">etkin_madde_ham</text>
    <text x="775" y="266" text-anchor="end" class="c-type">varchar</text>
    <rect x="486" y="274" width="298" height="24" fill="#F8FAFC"/>
    <line x1="486" y1="274" x2="784" y2="274" stroke="#F1F5F9" stroke-width="1"/>
    <text x="497" y="290" class="c-name">ayrilamayan_parca</text>
    <text x="775" y="290" text-anchor="end" class="c-type">varchar</text>
    <line x1="486" y1="298" x2="784" y2="298" stroke="#F1F5F9" stroke-width="1"/>
    <text x="497" y="314" class="c-name">neden</text>
    <text x="775" y="314" text-anchor="end" class="c-type">varchar</text>
  </g>
  <g filter="url(#shadow)">
    <rect x="890" y="112" width="325" height="278" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.6"/>
    <path d="M 898,112 H 1207 Q 1215,112 1215,120 V 164 H 890 V 120 Q 890,112 898,112 Z" fill="#475569"/>
    <text x="902" y="134" class="t-name">ruhsatli_esleme_taslagi</text>
    <text x="902" y="152" class="t-meta">1.670 satır (25 dolmuş, 1.645 boş) | NB03 → C</text>
    <text x="902" y="180" class="c-name-bold">bilesen_tr</text>
    <text x="1205" y="180" text-anchor="end" class="c-type">varchar</text>
    <rect x="1108.5" y="168" width="40.5" height="16" rx="3.5" fill="#FEF3C7"/>
    <text x="1128.8" y="179" text-anchor="middle" class="badge-txt" fill="#92400E">PK/FK</text>
    <rect x="891" y="188" width="323" height="24" fill="#F8FAFC"/>
    <line x1="891" y1="188" x2="1214" y2="188" stroke="#F1F5F9" stroke-width="1"/>
    <text x="902" y="204" class="c-name">ad_en</text>
    <text x="1205" y="204" text-anchor="end" class="c-type">varchar</text>
    <line x1="891" y1="212" x2="1214" y2="212" stroke="#F1F5F9" stroke-width="1"/>
    <text x="902" y="228" class="c-name">atc</text>
    <text x="1205" y="228" text-anchor="end" class="c-type">varchar</text>
    <rect x="891" y="236" width="323" height="24" fill="#F8FAFC"/>
    <line x1="891" y1="236" x2="1214" y2="236" stroke="#F1F5F9" stroke-width="1"/>
    <text x="902" y="252" class="c-name">atc_ipucu</text>
    <text x="1205" y="252" text-anchor="end" class="c-type">varchar</text>
    <line x1="891" y1="260" x2="1214" y2="260" stroke="#F1F5F9" stroke-width="1"/>
    <text x="902" y="276" class="c-name">yol</text>
    <text x="1205" y="276" text-anchor="end" class="c-type">varchar</text>
    <rect x="891" y="284" width="323" height="24" fill="#F8FAFC"/>
    <line x1="891" y1="284" x2="1214" y2="284" stroke="#F1F5F9" stroke-width="1"/>
    <text x="902" y="300" class="c-name">urun_sayisi</text>
    <text x="1205" y="300" text-anchor="end" class="c-type">int</text>
    <line x1="891" y1="308" x2="1214" y2="308" stroke="#F1F5F9" stroke-width="1"/>
    <text x="902" y="324" class="c-name">kapsam_ici</text>
    <text x="1205" y="324" text-anchor="end" class="c-type">int</text>
    <rect x="891" y="332" width="323" height="24" fill="#F8FAFC"/>
    <line x1="891" y1="332" x2="1214" y2="332" stroke="#F1F5F9" stroke-width="1"/>
    <text x="902" y="348" class="c-name">durum</text>
    <text x="1205" y="348" text-anchor="end" class="c-type">varchar</text>
    <line x1="891" y1="356" x2="1214" y2="356" stroke="#F1F5F9" stroke-width="1"/>
    <text x="902" y="372" class="c-name">urun_ornegi</text>
    <text x="1205" y="372" text-anchor="end" class="c-type">varchar</text>
  </g>
  <g filter="url(#shadow)">
    <rect x="60" y="485" width="330" height="422" rx="8" fill="#FFFFFF" stroke="#93C5FD" stroke-width="1.6"/>
    <path d="M 68,485 H 382 Q 390,485 390,493 V 537 H 60 V 493 Q 60,485 68,485 Z" fill="#1D4ED8"/>
    <text x="72" y="507" class="t-name">urun</text>
    <text x="72" y="525" class="t-meta">23.801 satır | Kişi A (NB01) | 24 boş barkod hariç</text>
    <text x="72" y="553" class="c-name-bold">barkod</text>
    <text x="380" y="553" text-anchor="end" class="c-type">varchar</text>
    <rect x="270.5" y="541" width="53.5" height="16" rx="3.5" fill="#DBEAFE"/>
    <text x="297.2" y="552" text-anchor="middle" class="badge-txt" fill="#1E40AF">ANAHTAR</text>
    <rect x="61" y="561" width="328" height="24" fill="#F8FAFC"/>
    <line x1="61" y1="561" x2="389" y2="561" stroke="#F1F5F9" stroke-width="1"/>
    <text x="72" y="577" class="c-name">urun_adi</text>
    <text x="380" y="577" text-anchor="end" class="c-type">varchar</text>
    <line x1="61" y1="585" x2="389" y2="585" stroke="#F1F5F9" stroke-width="1"/>
    <text x="72" y="601" class="c-name">etkin_madde_ham</text>
    <text x="380" y="601" text-anchor="end" class="c-type">varchar</text>
    <rect x="61" y="609" width="328" height="24" fill="#F8FAFC"/>
    <line x1="61" y1="609" x2="389" y2="609" stroke="#F1F5F9" stroke-width="1"/>
    <text x="72" y="625" class="c-name">atc_ruhsat</text>
    <text x="380" y="625" text-anchor="end" class="c-type">varchar</text>
    <line x1="61" y1="633" x2="389" y2="633" stroke="#F1F5F9" stroke-width="1"/>
    <text x="72" y="649" class="c-name">atc_skrs</text>
    <text x="380" y="649" text-anchor="end" class="c-type">varchar</text>
    <rect x="61" y="657" width="328" height="24" fill="#F8FAFC"/>
    <line x1="61" y1="657" x2="389" y2="657" stroke="#F1F5F9" stroke-width="1"/>
    <text x="72" y="673" class="c-name">atc_adi_skrs</text>
    <text x="380" y="673" text-anchor="end" class="c-type">varchar</text>
    <line x1="61" y1="681" x2="389" y2="681" stroke="#F1F5F9" stroke-width="1"/>
    <text x="72" y="697" class="c-name">durum</text>
    <text x="380" y="697" text-anchor="end" class="c-type">varchar</text>
    <rect x="61" y="705" width="328" height="24" fill="#F8FAFC"/>
    <line x1="61" y1="705" x2="389" y2="705" stroke="#F1F5F9" stroke-width="1"/>
    <text x="72" y="721" class="c-name">kaynak</text>
    <text x="380" y="721" text-anchor="end" class="c-type">varchar</text>
    <line x1="61" y1="729" x2="389" y2="729" stroke="#F1F5F9" stroke-width="1"/>
    <text x="72" y="745" class="c-name">atc_final</text>
    <text x="380" y="745" text-anchor="end" class="c-type">varchar</text>
    <rect x="61" y="753" width="328" height="24" fill="#F8FAFC"/>
    <line x1="61" y1="753" x2="389" y2="753" stroke="#F1F5F9" stroke-width="1"/>
    <text x="72" y="769" class="c-name">atc_celiski</text>
    <text x="380" y="769" text-anchor="end" class="c-type">int</text>
    <line x1="61" y1="777" x2="389" y2="777" stroke="#F1F5F9" stroke-width="1"/>
    <text x="72" y="793" class="c-name">kapsam_disi</text>
    <text x="380" y="793" text-anchor="end" class="c-type">int</text>
    <rect x="61" y="801" width="328" height="24" fill="#F8FAFC"/>
    <line x1="61" y1="801" x2="389" y2="801" stroke="#F1F5F9" stroke-width="1"/>
    <text x="72" y="817" class="c-name">barkod_gecersiz</text>
    <text x="380" y="817" text-anchor="end" class="c-type">int</text>
    <line x1="61" y1="825" x2="389" y2="825" stroke="#F1F5F9" stroke-width="1"/>
    <text x="72" y="841" class="c-name">kural_6_skrs_tamamlandi</text>
    <text x="380" y="841" text-anchor="end" class="c-type">int</text>
    <rect x="61" y="849" width="328" height="24" fill="#F8FAFC"/>
    <line x1="61" y1="849" x2="389" y2="849" stroke="#F1F5F9" stroke-width="1"/>
    <text x="72" y="865" class="c-name">atc_kaynak_hatasi_duzeltildi</text>
    <text x="380" y="865" text-anchor="end" class="c-type">int</text>
    <line x1="61" y1="873" x2="389" y2="873" stroke="#F1F5F9" stroke-width="1"/>
    <text x="72" y="889" class="c-name">atc_who_guncellendi</text>
    <text x="380" y="889" text-anchor="end" class="c-type">int</text>
  </g>
  <g filter="url(#shadow)">
    <rect x="500" y="485" width="280" height="158" rx="8" fill="#FFFFFF" stroke="#93C5FD" stroke-width="1.6"/>
    <path d="M 508,485 H 772 Q 780,485 780,493 V 537 H 500 V 493 Q 500,485 508,485 Z" fill="#1D4ED8"/>
    <text x="512" y="507" class="t-name">urun_etken</text>
    <text x="512" y="525" class="t-meta">32.076 satır | Kişi A (NB02) | 29 boş barkod hariç</text>
    <text x="512" y="553" class="c-name-bold">barkod</text>
    <text x="770" y="553" text-anchor="end" class="c-type">varchar</text>
    <rect x="688.0" y="541" width="26.0" height="16" rx="3.5" fill="#EFF6FF"/>
    <text x="701.0" y="552" text-anchor="middle" class="badge-txt" fill="#1D4ED8">FK</text>
    <rect x="501" y="561" width="278" height="24" fill="#F8FAFC"/>
    <line x1="501" y1="561" x2="779" y2="561" stroke="#F1F5F9" stroke-width="1"/>
    <text x="512" y="577" class="c-name">sira</text>
    <text x="770" y="577" text-anchor="end" class="c-type">int</text>
    <line x1="501" y1="585" x2="779" y2="585" stroke="#F1F5F9" stroke-width="1"/>
    <text x="512" y="601" class="c-name">bilesen_ham</text>
    <text x="770" y="601" text-anchor="end" class="c-type">varchar</text>
    <rect x="501" y="609" width="278" height="24" fill="#F8FAFC"/>
    <line x1="501" y1="609" x2="779" y2="609" stroke="#F1F5F9" stroke-width="1"/>
    <text x="512" y="625" class="c-name-bold">bilesen_tr</text>
    <text x="770" y="625" text-anchor="end" class="c-type">varchar</text>
    <rect x="688.0" y="613" width="26.0" height="16" rx="3.5" fill="#EFF6FF"/>
    <text x="701.0" y="624" text-anchor="middle" class="badge-txt" fill="#1D4ED8">FK</text>
  </g>
  <g filter="url(#shadow)">
    <rect x="890" y="485" width="325" height="302" rx="8" fill="#FFFFFF" stroke="#93C5FD" stroke-width="1.6"/>
    <path d="M 898,485 H 1207 Q 1215,485 1215,493 V 537 H 890 V 493 Q 890,485 898,485 Z" fill="#1D4ED8"/>
    <text x="902" y="507" class="t-name">etken_madde</text>
    <text x="902" y="525" class="t-meta">3.065 satır (1.420 DDInter ID) | Kişi B + C</text>
    <text x="902" y="553" class="c-name-bold">bilesen_tr</text>
    <text x="1205" y="553" text-anchor="end" class="c-type">varchar</text>
    <rect x="1123.0" y="541" width="26.0" height="16" rx="3.5" fill="#FEF3C7"/>
    <text x="1136.0" y="552" text-anchor="middle" class="badge-txt" fill="#92400E">PK</text>
    <rect x="891" y="561" width="323" height="24" fill="#F8FAFC"/>
    <line x1="891" y1="561" x2="1214" y2="561" stroke="#F1F5F9" stroke-width="1"/>
    <text x="902" y="577" class="c-name">ad_en</text>
    <text x="1205" y="577" text-anchor="end" class="c-type">varchar</text>
    <line x1="891" y1="585" x2="1214" y2="585" stroke="#F1F5F9" stroke-width="1"/>
    <text x="902" y="601" class="c-name">ad_en_ham</text>
    <text x="1205" y="601" text-anchor="end" class="c-type">varchar</text>
    <rect x="891" y="609" width="323" height="24" fill="#F8FAFC"/>
    <line x1="891" y1="609" x2="1214" y2="609" stroke="#F1F5F9" stroke-width="1"/>
    <text x="902" y="625" class="c-name">atc</text>
    <text x="1205" y="625" text-anchor="end" class="c-type">varchar</text>
    <line x1="891" y1="633" x2="1214" y2="633" stroke="#F1F5F9" stroke-width="1"/>
    <text x="902" y="649" class="c-name">atc_ana</text>
    <text x="1205" y="649" text-anchor="end" class="c-type">varchar</text>
    <rect x="891" y="657" width="323" height="24" fill="#F8FAFC"/>
    <line x1="891" y1="657" x2="1214" y2="657" stroke="#F1F5F9" stroke-width="1"/>
    <text x="902" y="673" class="c-name">yol</text>
    <text x="1205" y="673" text-anchor="end" class="c-type">varchar</text>
    <line x1="891" y1="681" x2="1214" y2="681" stroke="#F1F5F9" stroke-width="1"/>
    <text x="902" y="697" class="c-name">urun_sayisi</text>
    <text x="1205" y="697" text-anchor="end" class="c-type">int</text>
    <rect x="891" y="705" width="323" height="24" fill="#F8FAFC"/>
    <line x1="891" y1="705" x2="1214" y2="705" stroke="#F1F5F9" stroke-width="1"/>
    <text x="902" y="721" class="c-name-bold">ddinter_id</text>
    <text x="1205" y="721" text-anchor="end" class="c-type">varchar</text>
    <rect x="1123.0" y="709" width="26.0" height="16" rx="3.5" fill="#EFF6FF"/>
    <text x="1136.0" y="720" text-anchor="middle" class="badge-txt" fill="#1D4ED8">FK</text>
    <line x1="891" y1="729" x2="1214" y2="729" stroke="#F1F5F9" stroke-width="1"/>
    <text x="902" y="745" class="c-name">kapsam_ici</text>
    <text x="1205" y="745" text-anchor="end" class="c-type">int</text>
    <rect x="891" y="753" width="323" height="24" fill="#F8FAFC"/>
    <line x1="891" y1="753" x2="1214" y2="753" stroke="#F1F5F9" stroke-width="1"/>
    <text x="902" y="769" class="c-name">eslesme_kaynagi</text>
    <text x="1205" y="769" text-anchor="end" class="c-type">varchar</text>
  </g>
  <g filter="url(#shadow)">
    <rect x="1325" y="485" width="275" height="134" rx="8" fill="#FFFFFF" stroke="#93C5FD" stroke-width="1.6"/>
    <path d="M 1333,485 H 1592 Q 1600,485 1600,493 V 537 H 1325 V 493 Q 1325,485 1333,485 Z" fill="#1D4ED8"/>
    <text x="1337" y="507" class="t-name">ddinter_ilac</text>
    <text x="1337" y="525" class="t-meta">1.939 satır | Kişi B (NB03 / NB04)</text>
    <text x="1337" y="553" class="c-name-bold">ddinter_id</text>
    <text x="1590" y="553" text-anchor="end" class="c-type">varchar</text>
    <rect x="1508.0" y="541" width="26.0" height="16" rx="3.5" fill="#FEF3C7"/>
    <text x="1521.0" y="552" text-anchor="middle" class="badge-txt" fill="#92400E">PK</text>
    <rect x="1326" y="561" width="273" height="24" fill="#F8FAFC"/>
    <line x1="1326" y1="561" x2="1599" y2="561" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1337" y="577" class="c-name">drug_name</text>
    <text x="1590" y="577" text-anchor="end" class="c-type">varchar</text>
    <line x1="1326" y1="585" x2="1599" y2="585" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1337" y="601" class="c-name">ad_norm</text>
    <text x="1590" y="601" text-anchor="end" class="c-type">varchar</text>
  </g>
  <g filter="url(#shadow)">
    <rect x="1730" y="485" width="315" height="230" rx="8" fill="#FFFFFF" stroke="#93C5FD" stroke-width="1.6"/>
    <path d="M 1738,485 H 2037 Q 2045,485 2045,493 V 537 H 1730 V 493 Q 1730,485 1738,485 Z" fill="#1D4ED8"/>
    <text x="1742" y="507" class="t-name">etkilesim</text>
    <text x="1742" y="525" class="t-meta">160.235 çift | Kişi B (NB04) | Bileşik PK</text>
    <text x="1742" y="553" class="c-name-bold">id_1</text>
    <text x="2035" y="553" text-anchor="end" class="c-type">varchar</text>
    <rect x="1938.5" y="541" width="40.5" height="16" rx="3.5" fill="#FEF3C7"/>
    <text x="1958.8" y="552" text-anchor="middle" class="badge-txt" fill="#92400E">PK/FK</text>
    <rect x="1731" y="561" width="313" height="24" fill="#F8FAFC"/>
    <line x1="1731" y1="561" x2="2044" y2="561" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1742" y="577" class="c-name-bold">id_2</text>
    <text x="2035" y="577" text-anchor="end" class="c-type">varchar</text>
    <rect x="1938.5" y="565" width="40.5" height="16" rx="3.5" fill="#FEF3C7"/>
    <text x="1958.8" y="576" text-anchor="middle" class="badge-txt" fill="#92400E">PK/FK</text>
    <line x1="1731" y1="585" x2="2044" y2="585" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1742" y="601" class="c-name">drug_1</text>
    <text x="2035" y="601" text-anchor="end" class="c-type">varchar</text>
    <rect x="1731" y="609" width="313" height="24" fill="#F8FAFC"/>
    <line x1="1731" y1="609" x2="2044" y2="609" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1742" y="625" class="c-name">drug_2</text>
    <text x="2035" y="625" text-anchor="end" class="c-type">varchar</text>
    <line x1="1731" y1="633" x2="2044" y2="633" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1742" y="649" class="c-name">siddet</text>
    <text x="2035" y="649" text-anchor="end" class="c-type">varchar</text>
    <rect x="1731" y="657" width="313" height="24" fill="#F8FAFC"/>
    <line x1="1731" y1="657" x2="2044" y2="657" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1742" y="673" class="c-name">siddet_celiski</text>
    <text x="2035" y="673" text-anchor="end" class="c-type">int</text>
    <line x1="1731" y1="681" x2="2044" y2="681" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1742" y="697" class="c-name">kaynak_dosyalar</text>
    <text x="2035" y="697" text-anchor="end" class="c-type">varchar</text>
  </g>
  <g filter="url(#shadow)">
    <rect x="1060" y="885" width="345" height="158" rx="8" fill="#FFFFFF" stroke="#6EE7B7" stroke-width="1.6"/>
    <path d="M 1068,885 H 1397 Q 1405,885 1405,893 V 937 H 1060 V 893 Q 1060,885 1068,885 Z" fill="#047857"/>
    <text x="1072" y="907" class="t-name">yol_d_bilesen_esleme</text>
    <text x="1072" y="925" class="t-meta">5 satır (4 dolu; yalnız sefaleksin motorda) | Kişi C</text>
    <text x="1072" y="953" class="c-name-bold">bilesen_tr</text>
    <text x="1395" y="953" text-anchor="end" class="c-type">varchar</text>
    <rect x="1298.5" y="941" width="40.5" height="16" rx="3.5" fill="#FEF3C7"/>
    <text x="1318.8" y="952" text-anchor="middle" class="badge-txt" fill="#92400E">PK/FK</text>
    <rect x="1061" y="961" width="343" height="24" fill="#F8FAFC"/>
    <line x1="1061" y1="961" x2="1404" y2="961" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1072" y="977" class="c-name">ad_en</text>
    <text x="1395" y="977" text-anchor="end" class="c-type">varchar</text>
    <line x1="1061" y1="985" x2="1404" y2="985" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1072" y="1001" class="c-name-bold">ddinter_id</text>
    <text x="1395" y="1001" text-anchor="end" class="c-type">varchar</text>
    <rect x="1313.0" y="989" width="26.0" height="16" rx="3.5" fill="#ECFDF5"/>
    <text x="1326.0" y="1000" text-anchor="middle" class="badge-txt" fill="#047857">FK</text>
    <rect x="1061" y="1009" width="343" height="24" fill="#F8FAFC"/>
    <line x1="1061" y1="1009" x2="1404" y2="1009" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1072" y="1025" class="c-name">kaynak</text>
    <text x="1395" y="1025" text-anchor="end" class="c-type">varchar</text>
  </g>
  <g filter="url(#shadow)">
    <rect x="500" y="975" width="335" height="302" rx="8" fill="#FFFFFF" stroke="#6EE7B7" stroke-width="1.6"/>
    <path d="M 508,975 H 827 Q 835,975 835,983 V 1027 H 500 V 983 Q 500,975 508,975 Z" fill="#047857"/>
    <text x="512" y="997" class="t-name">yol_d_urun_esleme</text>
    <text x="512" y="1015" class="t-meta">56 satır (24 DDInter ID dolu, 32 boş) | Kişi C</text>
    <text x="512" y="1043" class="c-name-bold">barkod</text>
    <text x="825" y="1043" text-anchor="end" class="c-type">varchar</text>
    <rect x="728.5" y="1031" width="40.5" height="16" rx="3.5" fill="#FEF3C7"/>
    <text x="748.8" y="1042" text-anchor="middle" class="badge-txt" fill="#92400E">PK/FK</text>
    <rect x="501" y="1051" width="333" height="24" fill="#F8FAFC"/>
    <line x1="501" y1="1051" x2="834" y2="1051" stroke="#F1F5F9" stroke-width="1"/>
    <text x="512" y="1067" class="c-name">urun</text>
    <text x="825" y="1067" text-anchor="end" class="c-type">varchar</text>
    <line x1="501" y1="1075" x2="834" y2="1075" stroke="#F1F5F9" stroke-width="1"/>
    <text x="512" y="1091" class="c-name-bold">sira</text>
    <text x="825" y="1091" text-anchor="end" class="c-type">int</text>
    <rect x="767.0" y="1079" width="26.0" height="16" rx="3.5" fill="#FEF3C7"/>
    <text x="780.0" y="1090" text-anchor="middle" class="badge-txt" fill="#92400E">PK</text>
    <rect x="501" y="1099" width="333" height="24" fill="#F8FAFC"/>
    <line x1="501" y1="1099" x2="834" y2="1099" stroke="#F1F5F9" stroke-width="1"/>
    <text x="512" y="1115" class="c-name">bilesen</text>
    <text x="825" y="1115" text-anchor="end" class="c-type">varchar</text>
    <line x1="501" y1="1123" x2="834" y2="1123" stroke="#F1F5F9" stroke-width="1"/>
    <text x="512" y="1139" class="c-name-bold">ddinter_id</text>
    <text x="825" y="1139" text-anchor="end" class="c-type">varchar</text>
    <rect x="743.0" y="1127" width="26.0" height="16" rx="3.5" fill="#ECFDF5"/>
    <text x="756.0" y="1138" text-anchor="middle" class="badge-txt" fill="#047857">FK</text>
    <rect x="501" y="1147" width="333" height="24" fill="#F8FAFC"/>
    <line x1="501" y1="1147" x2="834" y2="1147" stroke="#F1F5F9" stroke-width="1"/>
    <text x="512" y="1163" class="c-name">pubchem_cid</text>
    <text x="825" y="1163" text-anchor="end" class="c-type">varchar</text>
    <line x1="501" y1="1171" x2="834" y2="1171" stroke="#F1F5F9" stroke-width="1"/>
    <text x="512" y="1187" class="c-name">durum</text>
    <text x="825" y="1187" text-anchor="end" class="c-type">varchar</text>
    <rect x="501" y="1195" width="333" height="24" fill="#F8FAFC"/>
    <line x1="501" y1="1195" x2="834" y2="1195" stroke="#F1F5F9" stroke-width="1"/>
    <text x="512" y="1211" class="c-name">urun_kaynagi</text>
    <text x="825" y="1211" text-anchor="end" class="c-type">varchar</text>
    <line x1="501" y1="1219" x2="834" y2="1219" stroke="#F1F5F9" stroke-width="1"/>
    <text x="512" y="1235" class="c-name">pubchem_kaynagi</text>
    <text x="825" y="1235" text-anchor="end" class="c-type">varchar</text>
    <rect x="501" y="1243" width="333" height="24" fill="#F8FAFC"/>
    <line x1="501" y1="1243" x2="834" y2="1243" stroke="#F1F5F9" stroke-width="1"/>
    <text x="512" y="1259" class="c-name">not</text>
    <text x="825" y="1259" text-anchor="end" class="c-type">varchar</text>
  </g>
  <g filter="url(#shadow)">
    <rect x="1730" y="865" width="315" height="254" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.6"/>
    <path d="M 1738,865 H 2037 Q 2045,865 2045,873 V 917 H 1730 V 873 Q 1730,865 1738,865 Z" fill="#475569"/>
    <text x="1742" y="887" class="t-name">barkod_tekrar</text>
    <text x="1742" y="905" class="t-meta">52 satır | Kişi A (NB01) | Elenen mükerrerler</text>
    <text x="1742" y="933" class="c-name">barkod</text>
    <text x="2035" y="933" text-anchor="end" class="c-type">varchar</text>
    <rect x="1731" y="941" width="313" height="24" fill="#F8FAFC"/>
    <line x1="1731" y1="941" x2="2044" y2="941" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1742" y="957" class="c-name">urun_adi</text>
    <text x="2035" y="957" text-anchor="end" class="c-type">varchar</text>
    <line x1="1731" y1="965" x2="2044" y2="965" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1742" y="981" class="c-name">etkin_madde</text>
    <text x="2035" y="981" text-anchor="end" class="c-type">varchar</text>
    <rect x="1731" y="989" width="313" height="24" fill="#F8FAFC"/>
    <line x1="1731" y1="989" x2="2044" y2="989" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1742" y="1005" class="c-name">atc_kodu</text>
    <text x="2035" y="1005" text-anchor="end" class="c-type">varchar</text>
    <line x1="1731" y1="1013" x2="2044" y2="1013" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1742" y="1029" class="c-name">ruhsat_sahibi</text>
    <text x="2035" y="1029" text-anchor="end" class="c-type">varchar</text>
    <rect x="1731" y="1037" width="313" height="24" fill="#F8FAFC"/>
    <line x1="1731" y1="1037" x2="2044" y2="1037" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1742" y="1053" class="c-name">ruhsat_tarihi</text>
    <text x="2035" y="1053" text-anchor="end" class="c-type">datetime</text>
    <line x1="1731" y1="1061" x2="2044" y2="1061" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1742" y="1077" class="c-name">ruhsat_no</text>
    <text x="2035" y="1077" text-anchor="end" class="c-type">varchar</text>
    <rect x="1731" y="1085" width="313" height="24" fill="#F8FAFC"/>
    <line x1="1731" y1="1085" x2="2044" y2="1085" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1742" y="1101" class="c-name">askida_durumu</text>
    <text x="2035" y="1101" text-anchor="end" class="c-type">int</text>
  </g>
  <g filter="url(#shadow)">
    <rect x="1730" y="1150" width="315" height="278" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.6"/>
    <path d="M 1738,1150 H 2037 Q 2045,1150 2045,1158 V 1202 H 1730 V 1158 Q 1730,1150 1738,1150 Z" fill="#475569"/>
    <text x="1742" y="1172" class="t-name">eksik_kayit</text>
    <text x="1742" y="1190" class="t-meta">103 satır | Kişi A (NB01) | urun dışı eksikler</text>
    <text x="1742" y="1218" class="c-name">barkod</text>
    <text x="2035" y="1218" text-anchor="end" class="c-type">varchar</text>
    <rect x="1731" y="1226" width="313" height="24" fill="#F8FAFC"/>
    <line x1="1731" y1="1226" x2="2044" y2="1226" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1742" y="1242" class="c-name">urun_adi</text>
    <text x="2035" y="1242" text-anchor="end" class="c-type">varchar</text>
    <line x1="1731" y1="1250" x2="2044" y2="1250" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1742" y="1266" class="c-name">etkin_madde_ham</text>
    <text x="2035" y="1266" text-anchor="end" class="c-type">varchar</text>
    <rect x="1731" y="1274" width="313" height="24" fill="#F8FAFC"/>
    <line x1="1731" y1="1274" x2="2044" y2="1274" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1742" y="1290" class="c-name">atc_ruhsat_raw</text>
    <text x="2035" y="1290" text-anchor="end" class="c-type">varchar</text>
    <line x1="1731" y1="1298" x2="2044" y2="1298" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1742" y="1314" class="c-name">atc_skrs_raw</text>
    <text x="2035" y="1314" text-anchor="end" class="c-type">varchar</text>
    <rect x="1731" y="1322" width="313" height="24" fill="#F8FAFC"/>
    <line x1="1731" y1="1322" x2="2044" y2="1322" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1742" y="1338" class="c-name">atc_adi_skrs</text>
    <text x="2035" y="1338" text-anchor="end" class="c-type">varchar</text>
    <line x1="1731" y1="1346" x2="2044" y2="1346" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1742" y="1362" class="c-name">durum</text>
    <text x="2035" y="1362" text-anchor="end" class="c-type">varchar</text>
    <rect x="1731" y="1370" width="313" height="24" fill="#F8FAFC"/>
    <line x1="1731" y1="1370" x2="2044" y2="1370" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1742" y="1386" class="c-name">kaynak</text>
    <text x="2035" y="1386" text-anchor="end" class="c-type">varchar</text>
    <line x1="1731" y1="1394" x2="2044" y2="1394" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1742" y="1410" class="c-name">eksik_turu</text>
    <text x="2035" y="1410" text-anchor="end" class="c-type">varchar</text>
  </g>
  <g filter="url(#shadow)">
    <rect x="960" y="1230" width="310" height="158" rx="8" fill="#FFFFFF" stroke="#6EE7B7" stroke-width="1.6"/>
    <path d="M 968,1230 H 1262 Q 1270,1230 1270,1238 V 1282 H 960 V 1238 Q 960,1230 968,1230 Z" fill="#047857"/>
    <text x="972" y="1252" class="t-name">tr_en_kurallar</text>
    <text x="972" y="1270" class="t-meta">38 satır | NB03 Yol C regex kuralları</text>
    <text x="972" y="1298" class="c-name">kural_tipi</text>
    <text x="1260" y="1298" text-anchor="end" class="c-type">varchar</text>
    <rect x="961" y="1306" width="308" height="24" fill="#F8FAFC"/>
    <line x1="961" y1="1306" x2="1269" y2="1306" stroke="#F1F5F9" stroke-width="1"/>
    <text x="972" y="1322" class="c-name">eski</text>
    <text x="1260" y="1322" text-anchor="end" class="c-type">varchar</text>
    <line x1="961" y1="1330" x2="1269" y2="1330" stroke="#F1F5F9" stroke-width="1"/>
    <text x="972" y="1346" class="c-name">yeni</text>
    <text x="1260" y="1346" text-anchor="end" class="c-type">varchar</text>
    <rect x="961" y="1354" width="308" height="24" fill="#F8FAFC"/>
    <line x1="961" y1="1354" x2="1269" y2="1354" stroke="#F1F5F9" stroke-width="1"/>
    <text x="972" y="1370" class="c-name">ornek</text>
    <text x="1260" y="1370" text-anchor="end" class="c-type">varchar</text>
  </g>
  <g filter="url(#shadow)">
    <rect x="1325" y="1230" width="315" height="158" rx="8" fill="#FFFFFF" stroke="#6EE7B7" stroke-width="1.6"/>
    <path d="M 1333,1230 H 1632 Q 1640,1230 1640,1238 V 1282 H 1325 V 1238 Q 1325,1230 1333,1230 Z" fill="#047857"/>
    <text x="1337" y="1252" class="t-name">who_atc_degisiklik</text>
    <text x="1337" y="1270" class="t-meta">28 satır | NB01 Kural 8 &amp; 16a (321 ürün)</text>
    <text x="1337" y="1298" class="c-name-bold">eski_kod</text>
    <text x="1630" y="1298" text-anchor="end" class="c-type">varchar</text>
    <rect x="1548.0" y="1286" width="26.0" height="16" rx="3.5" fill="#FEF3C7"/>
    <text x="1561.0" y="1297" text-anchor="middle" class="badge-txt" fill="#92400E">PK</text>
    <rect x="1326" y="1306" width="313" height="24" fill="#F8FAFC"/>
    <line x1="1326" y1="1306" x2="1639" y2="1306" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1337" y="1322" class="c-name">yeni_kod</text>
    <text x="1630" y="1322" text-anchor="end" class="c-type">varchar</text>
    <line x1="1326" y1="1330" x2="1639" y2="1330" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1337" y="1346" class="c-name">etkin_madde</text>
    <text x="1630" y="1346" text-anchor="end" class="c-type">varchar</text>
    <rect x="1326" y="1354" width="313" height="24" fill="#F8FAFC"/>
    <line x1="1326" y1="1354" x2="1639" y2="1354" stroke="#F1F5F9" stroke-width="1"/>
    <text x="1337" y="1370" class="c-name">degisiklik_yili</text>
    <text x="1630" y="1370" text-anchor="end" class="c-type">int</text>
  </g>
  <text x="60" y="1483" class="subtitle" font-size="11.5">Not: urun.csv (24) ve urun_etken.csv (29) tablolarındaki boş barkodlar join işlemlerinde barkod != "" ile filtrelenir. | Kaynak: docs/csv_ornekleri.md</text>
</svg>
