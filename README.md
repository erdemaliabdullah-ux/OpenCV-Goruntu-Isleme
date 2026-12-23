# OpenCV-Goruntu-Isleme
**OpenCV ile Bilgisayarlı Görü Uygulamaları | Uygulamalı Görüntü İşleme Workshop**

*Computer Vision Applications with OpenCV | Practical Image Processing Workshop*

![](https://584bb81e.delivery.rocketcdn.me/wp-content/uploads/2022/08/Untitled-design-19.png.webp)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green?logo=opencv&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Destekli-013243?logo=numpy&logoColor=white)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-purple)
![Lisans](https://img.shields.io/badge/Lisans-MIT-lightgrey)

---

### Özet
Bu depo (repository), **OpenCV ile Bilgisayarlı Görü Uygulamaları | Uygulamalı Görüntü İşleme Workshop** etkinliği kapsamında işlenen tüm eğitim materyallerini, 22 uygulamalı ders dosyasını ve gerçek zamanlı projeleri içermektedir. Ortam kurulumundan başlayarak temel görüntü manipülasyonu, histogram analizi, gürültü temizleme, kenar/kontur tespiti, morfoloji, nesne takibi, masaüstü arayüz geliştirme, KVKK anonimleştirme, otonom karar destek sistemi ve YOLOv8 tabanlı trafik analizine kadar kapsamlı bir yol haritası sunar.

---

## 📋 İçindekiler

- [Genel Bakış](#genel-bakis)
- [Workshop Müfredatı](#mufredat)
- [Ön Gereksinimler](#on-gereksinimler)
- [Kurulum](#kurulum)
- [Ders İçerikleri ve Dosya Açıklamaları](#dersler)
- [Proje Klasör Yapısı](#yapi)
- [Kullanım ve Çalıştırma](#calistirma)
- [Katkıda Bulunma](#katki)
- [Lisans](#lisans)
- [Sosyal Medya ve İletişim](#iletisim)

![](https://user-images.githubusercontent.com/37533624/37893817-a42102ac-30cb-11e8-81ea-3e981cd81f37.png)

---

<a id="genel-bakis"></a>
## 🎯 Genel Bakış

Bu workshop sonunda katılımcılar şu becerileri kazanacaktır:
- OpenCV kullanarak görüntü ve video akışlarını okuma, düzenleme, filtreleme ve diske kaydetme.
- Renk uzayı dönüşümleri (BGR, Grayscale, HSV, LAB), histogram analizi, CLAHE, eşikleme ve morfolojik işlemleri uygulama.
- Kenar, kontur, sınırlayıcı kutu (bounding box) ve ağırlık merkezi (centroid) tabanlı nesne tespiti ve çoklu takip (tracking) yapma.
- CustomTkinter ile modern masaüstü görüntü işleme arayüzü geliştirme.
- KVKK uyumlu yüz/plaka maskeleme, su üstü hedef tespiti, otonom HUD karar destek sistemi ve YOLOv8 + ByteTrack ile gerçek zamanlı trafik analizi projeleri üretme.

---

<a id="mufredat"></a>
## 📚 Workshop Müfredatı

| Modül | Konu | İlgili Dersler | Temel Kavramlar |
| :--- | :--- | :--- | :--- |
| **01** | **Kurulum ve Temel Görüntü İşlemleri** | Ders 1 - 3 | Ortam testi, görsel okuma, matris künyesi, canlı webcam akışı |
| **02** | **Geometrik Dönüşümler ve Aritmetik** | Ders 4 - 6 | ROI, döndürme, dijital zoom, `cv2.add`, canlı filigran, video kaydı |
| **03** | **Histogram ve Kontrast İyileştirme** | Ders 7 - 8 | Kontrast germe, histogram eşitleme, CLAHE, LAB renk uzayı, canlı histogram |
| **04** | **Gürültü Türleri ve Filtreleme** | Ders 9 - 10 | Gaussian & Tuz-Biber gürültüsü, PSNR, Ortalama/Gauss/Medyan/Bilateral, FPS |
| **05** | **Kenar Tespiti ve Eşikleme** | Ders 11 - 12 | Sobel, Canny eşikleri, Sabit eşik, Otsu ve Adaptif eşikleme |
| **06** | **Morfolojik İşlemler ve Renk Maskeleme** | Ders 13 - 14 | Aşınma, genişleme, açma, kapama, canlı HSV trackbar ile renk öğrenme |
| **07** | **Kontur Analizi ve Nesne Takibi** | Ders 15 - 16 | `findContours`, alan filtresi, bounding box, centroid tracking, çizgi sayacı |
| **08** | **Masaüstü Arayüz (GUI) Geliştirme** | Ders 17 | CustomTkinter kontrol paneli, fare ile poligon ROI çizimi, kayıt ve loglama |
| **09** | **KVKK Anonimleştirme** | Ders 18 | Haar Cascade yüz tespiti, plaka adayı bulma, blur/mozaik/kapat maskeleme |
| **10** | **Su Üstü Hedef ve Otonom Sistem** | Ders 19 - 20 | MOG2 hareket tespiti, parlama bastırma, hız/mesafe kestirimi, yasak bölge HUD |
| **11** | **Derin Öğrenme (YOLOv8 & ByteTrack)** | Ders 21 - 22 | YOLOv8 canlı tespit, güven eşiği, model kıyaslama, şerit bazlı trafik analizi |

![](https://cdn.pixabay.com/photo/2013/07/12/19/20/rainbow-colors-154569_640.png)

---

<a id="on-gereksinimler"></a>
## 🛠️ Ön Gereksinimler

- Temel düzeyde Python programlama bilgisi
- Python 3.8 veya üzeri sürüm
- Webcam (gerçek zamanlı kamera uygulamaları için)

---

<a id="kurulum"></a>
## ⚙️ Kurulum

1. **Depoyu bilgisayarınıza klonlayın:**
   ```bash
   git clone [https://github.com/kullanici-adiniz/OpenCV-Goruntu-Isleme.git](https://github.com/kullanici-adiniz/OpenCV-Goruntu-Isleme.git)
   cd OpenCV-Goruntu-Isleme
   ```

2. **Sanal ortam (virtual environment) oluşturun ve aktifleştirin (önerilir):**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS / Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Gerekli kütüphaneleri yükleyin:**
   ```bash
   pip install opencv-python numpy matplotlib pillow customtkinter ultralytics lap
   ```
   > **Not:** `ultralytics` paketi (21. ve 22. dersler için) PyTorch'u da (~2 GB) beraberinde kurar.

---

<a id="dersler"></a>
## 💻 Ders İçerikleri ve Dosya Açıklamaları

### 1. `_1_ders.py` — Ortam Kurulumu ve İlk Test
- **Amaç:** Workshop ortamının ve kütüphanelerin doğru kurulduğunu doğrulamak.
- **İçerik:** Python, OpenCV, NumPy, Matplotlib ve Pillow sürümlerini terminale yazdırır. NumPy ile `300x400` siyah RGB tuval oluşturur, üzerine yeşil daire (`cv2.circle`) ve metin (`cv2.putText`) çizerek pencerede görüntüler.

### 2. `_2_ders.py` — Görsel Okuma ve Resim Künyesi
- **Amaç:** Diskten görüntü okuma ve temel matris özelliklerini inceleme.
- **İçerik:** `resimler/renk.gif` dosyasını `cv2.imread` ile okur; dosya bulunamazsa otomatik olarak turuncu dikdörtgen ve mavi daire içeren yedek test görseli üretir. Görselin boyutlarını (`yükseklik`, `genişlik`, `kanal`) terminale yazdırır.

### 3. `_3_ders.py` — Görsel ve Canlı Kamera Akışı
- **Amaç:** Fonksiyonel yapı ile hem sabit görsel hem de webcam görüntüsü işleme.
- **İçerik:** `resim_alma()` ile görsel analizi, `kamera_alma()` ile `cv2.VideoCapture(0)` üzerinden `400x300` boyutunda ve aynalanmış (`cv2.flip`) canlı kamera akışı sağlar.
- **Kontrol:** `q` ile çıkış.

### 4. `_4_ders.py` — ROI (İlgi Alanı), Döndürme ve Dijital Zoom
- **Amaç:** Görüntünün belirli bir bölgesini işleme ve geometrik dönüşümler uygulama.
- **İçerik:** `veri/resim/ornek.jpg` (veya otomatik ızgaralı test görseli) üzerinde 2x2 panel halinde 4 işlem gösterir: **ROI seçimi**, **sadece ROI alanını bulanıklaştırma (`GaussianBlur`)**, **30 derece döndürme (`warpAffine`)** ve **2x dijital zoom**.

### 5. `_5_ders.py` — Görüntü Aritmetiği ve Canlı Filigran (Watermark)
- **Amaç:** `uint8` taşma (overflow) sorununu anlamak ve gerçek zamanlı katman bindirmek.
- **İçerik:** NumPy toplama (`250 + 20 = 14`) ile OpenCV doygunluk toplamasının (`cv2.add` -> `255`) farkını gösterir. Kamera/video üzerine `cv2.addWeighted` ile yarı saydam workshop filigranı ekler.
- **Kontroller:** `+`/`-` (saydamlık), `w`/`s` (parlaklık), `k` (`ciktilar/` klasörüne kaydet), `q` (çıkış).

### 6. `_6_ders.py` — Gerçek Zamanlı Kenar Tespiti ve Video Kaydı
- **Amaç:** İşlenmiş kamera/video akışını diske video dosyası olarak kaydetme.
- **İçerik:** Her kareye `GaussianBlur` ve `Canny` kenar tespiti uygulayıp yeşil kenarları orijinal görüntüye bindirir. Kırmızı `REC` göstergesi ile 10 saniyelik videoyu `ciktilar/islenmis_video.mp4` olarak kaydeder.
- **Kontrol:** `q` ile kaydı erken sonlandırma.

### 7. `_7_Ders.py` — Kontrast İyileştirme: Germe, Histogram Eşitleme ve CLAHE
- **Amaç:** Farklı aydınlatma koşullarında kontrast artırma yöntemlerini kıyaslamak.
- **İçerik:** Düzgün ışık ve dengesiz ışık + yansıma senaryolarında *Orijinal*, *Germe*, *Eşitleme* ve *CLAHE* sonuçlarını ortalama, global standart sapma ve yerel kontrast metrikleriyle karşılaştırır. Renkli görüntüde BGR eşitleme (yanlış yol) ile LAB + CLAHE (doğru yol) farkını gösterir.
- **Not:** Yardımcı modül olarak `d03_01_histogram_analizi.py` dosyasını kullanır.

### 8. `_8_Ders.py` — Canlı Histogram Analizi ve Kontrast Modları
- **Amaç:** Canlı video akışı üzerinde histogram değişimini anlık gözlemlemek.
- **İçerik:** Sol panelde işlenmiş görüntüyü, sağ panelde anlık hesaplanan canlı histogramı ve otomatik parlaklık/kontrast teşhisini gösterir.
- **Kontroller:** `o` (orijinal), `g` (germe), `e` (eşitleme), `c` (CLAHE), `q` (çıkış).
- **Not:** Yardımcı modül olarak `d03_01_histogram_analizi.py` dosyasını kullanır.

### 9. `_9_Ders.py` — Gürültü Türleri ve Filtre Yarışması (PSNR Ölçümü)
- **Amaç:** Farklı gürültü tiplerine karşı en uygun filtreyi matematiksel (PSNR - dB) olarak belirlemek.
- **İçerik:** **Gaussian gürültü** (sensör kumlanması) ve **Tuz-Biber gürültüsü** (bozuk pikseller) simüle ederek *Ortalama*, *Gauss* ve *Medyan* filtrelerini PSNR puanlarıyla yarıştırır.

### 10. `_10_ders.py` — Canlı Gürültü Temizleme, Keskinlik ve Detay Kaybı Analizi
- **Amaç:** Gerçek zamanlı videoda filtrelerin hız (FPS), keskinlik ve kenar koruma performanslarını incelemek.
- **İçerik:** **Orijinal**, **Filtrelenmiş** ve **Filtrenin Sildiği Detaylar** (`cv2.absdiff`) olmak üzere 3'lü canlı panel sunar; Laplacian varyansı ile anlık keskinlik ve FPS ölçer.
- **Kontroller:** `1` (yok), `2` (ortalama), `3` (gauss), `4` (medyan), `5` (bilateral), `+`/`-` (çekirdek boyutu), `q` (çıkış).

### 11. `_11_ders.py` — Kenar Tespiti: Bulanıklaştırma Etkisi, Sobel ve Canny Eşikleri
- **Amaç:** Kenar tespitinde ön işlemenin, yönlü türevlerin ve eşik değerlerinin etkisini anlamak.
- **İçerik:** Bulanıklaştırmasız/bulanıklaştırmalı `cv2.Canny` karşılaştırması, `cv2.Sobel` ile dikey (X) / yatay (Y) / birleşik gradyan analizi ve 4 farklı Canny eşik çiftinin yan yana kıyaslamasını yapar.

### 12. `_12_ders.py` — Canlı Eşikleme: Sabit, Otsu ve Adaptif Eşikleme
- **Amaç:** Dengesiz aydınlatma altında eşikleme yöntemlerini canlı kıyaslamak.
- **İçerik:** 2x2 canlı panelde **Orijinal**, **Sabit Eşik**, **Otsu (otomatik)** ve **Adaptif Eşikleme (Gaussian / Mean)** sonuçlarını anlık gösterir.
- **Kontroller:** `w`/`s` (sabit eşik), `e`/`d` (blok boyutu), `r`/`f` (sabit C), `m` (Gaussian ↔ Mean), `q` (çıkış).

### 13. `_13_Ders.py` — Morfolojik İşlemler (Aşınma, Genişleme, Açma, Kapama)
- **Amaç:** İkili (binary) maskelerdeki gürültü lekelerini, delikleri ve çatlakları temizlemek.
- **İçerik:** Yapay sorunlu bir maske üzerinde **Aşınma (`erode`)**, **Genişleme (`dilate`)**, **Açma (`MORPH_OPEN`)**, **Kapama (`MORPH_CLOSE`)** ve standart **Açma + Kapama reçetesini** parça ve delik sayılarıyla birlikte 6'lı panelde karşılaştırır.

### 14. `_14_Ders.py` — Canlı HSV Renk Maskeleme ve Morfoloji
- **Amaç:** Etkileşimli kaydırıcılar (trackbar) ile renk tabanlı nesne segmentasyonu yapmak.
- **İçerik:** HSV alt/üst sınırlarını ve morfoloji çekirdek boyutunu canlı olarak ayarlama imkânı sunar. Ekran ortasındaki cismin rengini (kırmızı için çift aralık dahil) otomatik öğrenebilir.
- **Kontroller:** `p` (ortadaki cismin rengini öğren), `m` (morfolojiyi aç/kapa), `q` (çıkış).

### 15. `_15_Ders.py` — Kontur, Sınırlayıcı Kutu (Bounding Box) ve Ağırlık Merkezi (Centroid)
- **Amaç:** İkili maskeden gerçek nesneleri ayıklayıp geometrik özelliklerini çıkarmak.
- **İçerik:** Farklı `asgari_alan` eşiklerinin gürültü temizliğine etkisini raporlar. Bulunan nesneleri alana göre sıralar; her nesne için sınırlayıcı kutu (`boundingRect`), ağırlık merkezi (`moments`) ve en/boy oranını çizer.

### 16. `_16_Ders.py` — Çoklu Nesne Takibi (Centroid Tracking) ve Çizgi Sayacı
- **Amaç:** Kareler boyunca nesnelere sabit kimlik (ID) atamak ve yönlü sayım yapmak.
- **İçerik:** Yapay trafik sahnesi (veya kamera/video) üzerinde `MerkezIzleyici` sınıfı ile mesafe tabanlı ID takibi yapar, her nesnenin arkasına yörünge izi çizer ve `CizgiSayaci` ile sarı çizgiyi aşağı/yukarı geçen nesneleri sayar.
- **Kontrol:** `q` ile çıkış.

### 17. `_17_Ders.py` — Modern Masaüstü Görüntü İşleme Arayüzü (CustomTkinter GUI)
- **Amaç:** Görüntü işleme algoritmalarını kullanıcı dostu bir masaüstü uygulamasına entegre etmek.
- **İçerik:** `customtkinter` ile geliştirilmiş kontrol paneli sunar: video/kamera yükleme, oynat/duraklat, eşik/parlaklık/kontrast/hız kaydırıcıları, fare ile sol (yeşil) ve sağ (kırmızı) şerit poligon (ROI) çizimi, canlı analiz raporu, ekran görüntüsü alma ve video kaydı.

### 18. `_18_Ders.py` — KVKK Maskeleme (Yüz ve Plaka Anonimleştirme)
- **Amaç:** Kişisel verilerin korunması (KVKK) kapsamında yüz ve plaka adaylarını otomatik tespit edip gizlemek.
- **İçerik:** Haar Cascade (`haarcascade_frontalface_default.xml`) ile yüz tespiti, Canny + morfoloji + oran filtresi ile plaka adayı tespiti yapar. **Bulanıklaştırma (`blur`)**, **Pikselleştirme (`mozaik`)** ve **Düz Kapatma (`kapat`)** yöntemlerini destekler.
- **Kontroller:** `y` (yöntem değiştir), `i` (tespit kutularını göster/gizle), `s` (`ciktilar/` klasörüne kaydet), `q` (çıkış).

### 19. `_19_Ders.py` — Su Üstü Hedef Tespiti (Renk, Hareket ve Kesişim)
- **Amaç:** Deniz yüzeyi gibi dalgalı ve parlamalı ortamlarda hedef tespiti yapmak.
- **İçerik:** LAB+CLAHE aydınlatma dengelemesi, otomatik su rengi öğrenme, güneş parlaması bastırma ve ufuk üstü filtreleme uygular. **Renk tabanlı**, **Hareket tabanlı (MOG2)** ve ikisinin ortak kararı olan **Kesişim** modlarını canlı olarak karşılaştırır.
- **Kontroller:** `1` (renk), `2` (hareket), `3` (kesişim), `o` (su rengini yeniden öğren), `u`/`j` (ufuk çizgisini kaydır), `q` (çıkış).

### 20. `_20_ders.py` — Otonom Karar Destek Sistemi ve Telemetri
- **Amaç:** Tespit, takip, hız/mesafe kestirimi, yasak bölge ihlali ve yönlendirme komutlarını tek bir otonom sistemde birleştirmek.
- **İçerik:** Su üstü hedef tespiti ve `MerkezIzleyici` üzerine kurulu tam kapsamlı bir HUD (Head-Up Display) arayüzü sunar. Hedefe göre `SOLA DON` / `SAGA DON` / `ILERI GIT` komutu üretir, mesafe (m) ve hız (`km/h`) hesaplar, yasak bölge ihlalinde alarm verir ve verileri `ciktilar/telemetri.json` dosyasına kaydeder.
- **Kontrol:** `q` ile çıkış.

### 21. `_21_ders.py` — YOLOv8 ile Canlı Nesne Tespiti ve Model Kıyaslama
- **Amaç:** Derin öğrenme tabanlı YOLOv8 modeli ile gerçek zamanlı nesne tespiti yapmak, güven eşiği ve model hızını analiz etmek.
- **İçerik:** Başlangıç menüsünden canlı kamera, resim veya video seçilebilir. Resim modunda 4 farklı güven eşiğini (`0.15`, `0.35`, `0.55`, `0.75`) 2x2 panelde kıyaslar ve `yolov8n.pt` ile `yolov8s.pt` modellerinin çıkarım sürelerini (ms/kare, FPS) karşılaştırır.
- **Kontroller:** `+`/`-` (güven eşiği), `t` (sadece trafik sınıfları / tüm sınıflar), `q` (çıkış).

### 22. `_22_ders.py` — YOLOv8 + ByteTrack ile Gerçek Zamanlı Yol Güvenliği ve Trafik Analizi
- **Amaç:** Derin öğrenme tabanlı araç tespiti, çoklu nesne takibi ve şerit bazlı trafik yoğunluğu analizi gerçekleştirmek.
- **İçerik:** `yolov8s.pt` ve `bytetrack.yaml` kullanarak araçları (otomobil, motosiklet, otobüs, kamyon) takip eder ve yörünge izlerini çizer. **SOL ŞERİT** (yeşil) ve **SAĞ ŞERİT** (kırmızı) poligonları içinde anlık ve toplam benzersiz araç sayımını yapar; yoğunluğu (`AKICI`, `ORTA`, `YOGUN`) canlı raporlar. Çıkışta analiz verilerini `ciktilar/trafik_analizi.json` dosyasına kaydeder.
- **Kontroller:** `a`/`z` (kare atlama +/- ile FPS optimizasyonu), `+`/`-` (güven eşiği), `q` (çıkış).

---

<a id="yapi"></a>
## 📁 Proje Klasör Yapısı

```text
OpenCV-Goruntu-Isleme/
├── _1_ders.py                  # Ortam kurulumu ve test
├── _2_ders.py                  # Görsel okuma ve künye
├── _3_ders.py                  # Görsel ve canlı kamera
├── _4_ders.py                  # ROI, döndürme ve dijital zoom
├── _5_ders.py                  # Aritmetik tuzağı ve canlı filigran
├── _6_ders.py                  # Canlı kenar tespiti ve video kaydı
├── _7_Ders.py                  # Germe, eşitleme, CLAHE ve LAB uzayı
├── _8_Ders.py                  # Canlı histogram analizi
├── _9_Ders.py                  # Gürültü türleri ve PSNR filtre yarışı
├── _10_ders.py                 # Canlı filtreleme, FPS ve detay kaybı
├── _11_ders.py                 # Kenar tespiti (Canny & Sobel)
├── _12_ders.py                 # Canlı sabit, Otsu ve adaptif eşikleme
├── _13_Ders.py                 # Morfolojik işlemler
├── _14_Ders.py                 # Canlı HSV renk maskeleme ve morfoloji
├── _15_Ders.py                 # Kontur, bounding box ve centroid
├── _16_Ders.py                 # Çoklu nesne takibi ve çizgi sayacı
├── _17_Ders.py                 # CustomTkinter görüntü işleme arayüzü
├── _18_Ders.py                 # KVKK yüz ve plaka maskeleme
├── _19_Ders.py                 # Su üstü hedef tespiti (Renk/MOG2/Kesişim)
├── _20_ders.py                 # Otonom karar destek sistemi ve telemetri
├── _21_ders.py                 # YOLOv8 canlı tespit, güven eşiği ve model kıyaslama
├── _22_ders.py                 # YOLOv8 + ByteTrack gerçek zamanlı yol güvenliği analizi
├── d03_01_histogram_analizi.py # 7. ve 8. dersler için yardımcı histogram modülü
├── resimler/                   # Örnek görseller (örn: renk.gif)
├── veri/                       # Test görselleri, yedek videolar ve modeller
├── ciktilar/                   # Kaydedilen görsel, video ve JSON analiz çıktıları
└── README.md                   # Proje dokümantasyonu
```

---

<a id="calistirma"></a>
## 🚀 Kullanım ve Çalıştırma

İlgili ders dosyasını terminal üzerinden doğrudan çalıştırabilirsiniz:

```bash
python _1_ders.py
```

Örneğin YOLOv8 tabanlı yol güvenliği analizini başlatmak için:

```bash
python _22_ders.py
```

---

<a id="katki"></a>
## 🤝 Katkıda Bulunma

Workshop materyallerini geliştirmek, hata bildirmek veya yeni örnekler eklemek için issue açabilir ya da pull request gönderebilirsiniz.

---

<a id="lisans"></a>
## 📄 Lisans

Bu proje MIT Lisansı ile lisanslanmıştır. Detaylar için `LICENSE` dosyasına göz atabilirsiniz.

---

<a id="iletisim"></a>
## 📢 Sosyal Medya ve İletişim

Workshop içerikleri ve daha fazlası için:
- **YouTube:** [@danismanliogrenme](https://youtube.com/@danismanliogrenme)
- **Instagram:** [@danismanliogrenme](https://instagram.com/danismanliogrenme)

![](https://avatars.mds.yandex.net/i?id=c7444d52dd24f3de9c672209449a7b5e44ee5c95-9232692-images-thumbs&n=13)

![](https://vikiperm.com/frontend/web/uploads/2019/zima_zima_2023/x45czczdbxytyyrqit_vd107wdop7cd6j9u850e3kotrmdo5ci176pmxjdnof-8woqxdsq6d5skzgvgfyumvkkuh.jpg)
````[cite: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]
