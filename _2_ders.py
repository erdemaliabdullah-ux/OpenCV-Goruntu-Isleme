import cv2 #OpenCv kutuphanesi
import numpy as np




YOL = "resimler/renk.gif"

gorsel = cv2.imread(YOL)

if gorsel is None:
    print("Gorsel Dosyasi Bos Geldi, Lutfen Ayarlamayi Unutmayin")
    gorsel = np.zeros((300, 400, 3),dtype=np.uint8)
    cv2.rectangle(gorsel, (50, 50),(350, 250),(0, 165, 255),-1) #turuncu nokta olusturma
    cv2.circle(gorsel, (200, 150), 60, (255, 0, 0)) #mavi


#Resmin kunyesini elde etme

yukseklik,genislik,kanal= gorsel.shape

print("Gorselin Boyutlari", gorsel.shape)
print("Gorselin Boyutlari", yukseklik)
print("Gorselin Boyutlari", genislik)
print("Gorselin Boyutlari", kanal)


cv2.imshow("1. Gorsel",gorsel)
cv2.waitKey(0)
cv2.destroyAllWindows()
