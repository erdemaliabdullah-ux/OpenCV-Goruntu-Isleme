# OpenCV-Goruntu-Isleme
OpenCV ile Bilgisayarlı Görü Uygulamaları | Uygulamalı Görüntü İşleme Workshop

Computer Vision Applications with OpenCV | Practical Image Processing Workshop

![](https://584bb81e.delivery.rocketcdn.me/wp-content/uploads/2022/08/Untitled-design-19.png.webp)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green?logo=opencv&logoColor=white)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-purple)
![Lisans](https://img.shields.io/badge/Lisans-MIT-lightgrey)


Özet:
Bu depo (repository), **OpenCV ile Bilgisayarlı Görü Uygulamaları | Uygulamalı Görüntü İşleme Workshop** etkinliği kapsamında kullanılan eğitim materyallerini, kaynak kodlarını ve uygulamalı alıştırmaları içermektedir. Katılımcıları temel görüntü işleme tekniklerinden başlayarak gerçek zamanlı bilgisayarlı görü uygulamaları geliştirme seviyesine taşımayı hedefler.


🎯 Genel Bakış

Bu workshop sonunda katılımcılar şu becerileri kazanacaktır:
- OpenCV kullanarak görüntü ve video akışlarını okuma, düzenleme ve kaydetme.
- Renk uzayı dönüşümleri, filtreleme, eşikleme (thresholding) ve morfolojik işlemler gibi temel görüntü işleme operasyonlarını uygulama.
- Kenar, kontur ve geometrik şekil tespiti yapma.
- Webcam görüntüsü üzerinden gerçek zamanlı bilgisayarlı görü uygulamaları (renk takibi, yüz/nesne tespiti vb.) geliştirme.



![](https://user-images.githubusercontent.com/37533624/37893817-a42102ac-30cb-11e8-81ea-3e981cd81f37.png)


d03_01_histogram_analizi.py # 7. ve 8. dersler için yardımcı histogram modülü

📚 Workshop Müfredatı

| Modül | Konu | Temel Kavramlar |
| :--- | :--- | :--- |
| **01** | **Giriş ve Temel Kavramlar** | Görüntü okuma/yazma, piksel manipülasyonu, ROI, çizim fonksiyonları |
| **02** | **Renk Uzayları ve Eşikleme** | BGR, Grayscale, HSV, ikili (binary) ve adaptif eşikleme |
| **03** | **Görüntü Filtreleme ve Yumuşatma** | Gaussian blur, Median blur, Bilateral filtreleme, gürültü azaltma |
| **04** | **Kenar ve Kontur Tespiti** | Canny kenar tespiti, kontur bulma ve çizdirme, sınırlayıcı kutular (bounding boxes) |
| **05** | **Video ve Gerçek Zamanlı İşleme** | Webcam bağlantısı, kare kare (frame-by-frame) işleme, FPS hesaplama |
| **06** | **Mini Proje** | Gerçek zamanlı nesne/yüz tespiti veya renk tabanlı takip uygulaması |

.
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
└── ciktilar/                   # Kaydedilen görsel, video ve JSON analiz çıktıları


![](https://cdn.pixabay.com/photo/2013/07/12/19/20/rainbow-colors-154569_640.png)

![](https://avatars.mds.yandex.net/i?id=c7444d52dd24f3de9c672209449a7b5e44ee5c95-9232692-images-thumbs&n=13)


![](https://vikiperm.com/frontend/web/uploads/2019/zima_zima_2023/x45czczdbxytyyrqit_vd107wdop7cd6j9u850e3kotrmdo5ci176pmxjdnof-8woqxdsq6d5skzgvgfyumvkkuh.jpg)

