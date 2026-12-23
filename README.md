# OpenCV-Goruntu-Isleme
**OpenCV ile Bilgisayarlı Görü Uygulamaları | Uygulamalı Görüntü İşleme Workshop**

*Computer Vision Applications with OpenCV | Practical Image Processing Workshop*

![](https://584bb81e.delivery.rocketcdn.me/wp-content/uploads/2022/08/Untitled-design-19.png.webp)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green?logo=opencv&logoColor=white)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-purple)
![Lisans](https://img.shields.io/badge/Lisans-MIT-lightgrey)

---

### Özet
Bu depo (repository), **OpenCV ile Bilgisayarlı Görü Uygulamaları | Uygulamalı Görüntü İşleme Workshop** etkinliği kapsamında kullanılan eğitim materyallerini, kaynak kodlarını ve uygulamalı alıştırmaları içermektedir. Katılımcıları temel görüntü işleme tekniklerinden başlayarak gerçek zamanlı bilgisayarlı görü uygulamaları geliştirme seviyesine taşımayı hedefler.

---

## 🎯 Genel Bakış

Bu workshop sonunda katılımcılar şu becerileri kazanacaktır:
- OpenCV kullanarak görüntü ve video akışlarını okuma, düzenleme ve kaydetme.
- Renk uzayı dönüşümleri, filtreleme, eşikleme (thresholding) ve morfolojik işlemler gibi temel görüntü işleme operasyonlarını uygulama.
- Kenar, kontur ve geometrik şekil tespiti yapma.
- Webcam görüntüsü üzerinden gerçek zamanlı bilgisayarlı görü uygulamaları (renk takibi, yüz/nesne tespiti, YOLOv8 trafik analizi vb.) geliştirme.

---

## 📋 İçindekiler

- [Workshop Müfredatı](#mufredat)
- [Kurulum ve Gereksinimler](#kurulum)
- [Ders İçerikleri ve Dosya Açıklamaları](#dersler)
- [Proje Klasör Yapısı](#yapi)
- [Çalıştırma](#calistirma)
- [Sosyal Medya ve İletişim](#iletisim)

![](https://user-images.githubusercontent.com/37533624/37893817-a42102ac-30cb-11e8-81ea-3e981cd81f37.png)

---

<a id="mufredat"></a>
## 📚 Workshop Müfredatı

| Modül | Konu | Temel Kavramlar |
| :--- | :--- | :--- |
| **01** | **Giriş ve Temel Kavramlar** | Görüntü okuma/yazma, piksel manipülasyonu, ROI, çizim fonksiyonları |
| **02** | **Renk Uzayları ve Eşikleme** | BGR, Grayscale, HSV, ikili (binary) ve adaptif eşikleme |
| **03** | **Görüntü Filtreleme ve Yumuşatma** | Gaussian blur, Median blur, Bilateral filtreleme, gürültü azaltma |
| **04** | **Kenar ve Kontur Tespiti** | Canny kenar tespiti, kontur bulma ve çizdirme, sınırlayıcı kutular (bounding boxes) |
| **05** | **Video ve Gerçek Zamanlı İşleme** | Webcam bağlantısı, kare kare (frame-by-frame) işleme, FPS hesaplama |
| **06** | **Mini Proje** | Gerçek zamanlı nesne/yüz tespiti, KVKK maskeleme, otonom sistem ve YOLOv8 trafik analizi |

![](https://cdn.pixabay.com/photo/2013/07/12/19/20/rainbow-colors-154569_640.png)

---

<a id="kurulum"></a>
## ⚙️ Kurulum ve Gereksinimler

Projeyi çalıştırmak için Python 3.8+ ve aşağıdaki kütüphanelerin kurulu olması gerekmektedir:

```bash
pip install opencv-python numpy matplotlib pillow customtkinter ultralytics lap
