# Sözbul - Türkçe Kelime Bulmaca

Sözbul, Python ve Tkinter kullanılarak geliştirilmiş, popüler kelime tahmin oyunu Wordle'ın masaüstü versiyonudur. Amacınız, rastgele seçilen 5 harfli gizli kelimeyi en fazla 6 denemede bulmaktır.

## 🎮 Özellikler
* **Kullanıcı Dostu Arayüz:** Tkinter ile hazırlanmış temiz, karanlık tema (dark mode) tasarımı.
* **Etkileşimli Oyun Deneyimi:** Hem ekrandaki sanal klavyeyi hem de bilgisayarınızın fiziksel klavyesini kullanabilme imkanı.
* **Geniş Kelime Dağarcığı:** `kelimeler.txt` dosyasından okunan binlerce geçerli 5 harfli Türkçe kelime.
* **Akıllı Geri Bildirim:** Geçersiz kelime girildiğinde uyarı mesajı ve satır titreme animasyonu.
* **Kolay Yeniden Başlatma:** Tek tuşla ("YENİ OYUN") rastgele yeni bir kelimeyle hızlıca yeni oyuna geçiş.

## 🧠 Nasıl Oynanır?
Klavyeyi kullanarak 5 harfli geçerli bir kelime yazın ve "GİR" (veya Enter) tuşuna basın. Her tahmininizden sonra kutucukların ve klavyedeki tuşların renkleri, tahmininizin doğruluğuna göre değişir:

* 🟩 **Yeşil:** Harf kelimede var ve **doğru** yerde.
* 🟨 **Sarı:** Harf kelimede var ama **yanlış** yerde.
* ⬛ **Gri:** Harf gizli kelimede **bulunmuyor**.

*(Buraya oyun oynanırken çekilmiş bir ekran görüntüsü ekleyebilirsiniz)*

## 🚀 Kurulum ve Çalıştırma

### Gereksinimler
Bu proje Python'un standart kütüphanesi olan `tkinter` ile geliştirilmiştir, bu nedenle ekstra bir kütüphane kurmanıza gerek yoktur (Python 3.x yüklü olması yeterlidir).

### Adımlar
1. Projeyi bilgisayarınıza klonlayın:
   ```bash
   git clone [https://github.com/kullaniciadin/sozbul.git](https://github.com/kullaniciadin/sozbul.git)

1. Proje dizinine gidin:
cd sozbul

2. Oyunu başlatın:
python main.py

(Not: Eğer projeyi bağımsız bir .exe uygulaması olarak derlemek isterseniz, repo içindeki sözbul.spec dosyasını kullanarak PyInstaller ile derleme yapabilirsiniz.)

📁 Dosya Yapısı
main.py: Oyunun ana mantığını ve arayüzünü (GUI) barındıran çalıştırılabilir dosya.

kelimeler.txt: Oyunun içindeki geçerli 5 harfli kelimelerin bulunduğu veri dosyası.

ikon.ico: Uygulamanın pencere ikonu.

sözbul.spec: PyInstaller yapılandırma dosyası.