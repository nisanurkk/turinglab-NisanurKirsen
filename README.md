# TuringLab – Turing Makinesi Simülatörü

## Proje Hakkında

TuringLab, Python kullanılarak geliştirilen, Turing makinelerinin çalışma prensiplerini uygulamalı olarak simüle eden komut satırı tabanlı bir projedir.

Projenin amacı; hesaplama teorisinin temel kavramlarından olan şerit (tape), durum (state), geçiş kuralları (transition rules), okuma-yazma işlemleri ve kabul-ret mekanizmalarının algoritmik olarak modellenmesidir.

Nesne yönelimli programlama yaklaşımıyla geliştirilen sistem, farklı geçiş kurallarına sahip dört Turing makinesini ortak bir simülasyon motoru üzerinden çalıştırabilmektedir.

## Temel Özellikler

- Nesne yönelimli ve modüler sistem mimarisi
- Dinamik olarak sağa ve sola genişleyebilen şerit yapısı
- Okuma, yazma ve kafa hareketlerinin simülasyonu
- Durum ve geçiş kurallarının yönetimi
- Kabul ve ret durumlarının kontrolü
- Adım adım işlem takibinin terminal üzerinden gösterilmesi
- Maksimum işlem adımı sınırı
- Komut satırı üzerinden makine seçimi
- Farklı geçiş kurallarının ortak simülasyon motoruna entegrasyonu

## Sistem Mimarisi

Proje iki temel sınıf üzerine kurulmuştur.

### Tape

Turing makinesinin şerit yapısını ve okuma-yazma kafasını temsil eder.

- `read()`: Mevcut sembolü okur.
- `write()`: Mevcut konuma yeni sembol yazar.
- `move_right()`: Okuma-yazma kafasını sağa hareket ettirir.
- `move_left()`: Okuma-yazma kafasını sola hareket ettirir.

Şerit, ihtiyaç duyulduğunda boşluk sembolü (B) kullanılarak her iki yönde dinamik olarak genişletilir.

### TuringMachine

Turing makinesinin yürütme ve kontrol mekanizmasını yönetir.

- Mevcut durumun kontrol edilmesi
- Geçiş kurallarının uygulanması
- Şerit üzerindeki sembollerin güncellenmesi
- Okuma-yazma kafasının yönlendirilmesi
- Kabul ve ret durumlarının yönetilmesi
- Simülasyonun belirlenen adım sınırına kadar yürütülmesi

Geçiş kuralları Python sözlükleri kullanılarak aşağıdaki yapıda tanımlanmıştır:

(Mevcut Durum, Okunan Sembol) → (Yeni Durum, Yazılacak Sembol, Hareket Yönü)

## Geliştirilen Turing Makineleri

| Makine | Açıklama | Örnek Girdi | Beklenen Sonuç |
|---|---|---|---|
| Flip Machine | İkili sayı sistemindeki bitleri tersine çevirir. | 1011 | 0100 |
| Unary Increment Machine | Unary sayı gösterimindeki değeri bir artırır. | 111 | 1111 |
| Cleaner Machine | Şerit üzerindeki 0 ve 1 sembollerini temizler. | 101001 | BBBBBB |
| Even Checker Machine | İkili sayı sistemindeki bir sayının çift veya tek olduğunu kontrol eder. | 1010 | q_accept |

B sembolü şerit üzerindeki boş hücreleri temsil eder. Simülasyon sırasında şeridin genişlemesi nedeniyle terminal çıktılarında ek boşluk sembolleri bulunabilir.

## Kullanılan Teknolojiler ve Yöntemler

- Python 3
- Object-Oriented Programming (OOP)
- Turing Machine Simulation
- State Transition Management
- Algorithm Design
- Python Dictionaries
- Command Line Interface (CLI)
- Git ve GitHub

Proje herhangi bir harici Python kütüphanesine ihtiyaç duymamaktadır.

## Proje Dosya Yapısı

```text
turinglab-NisanurKirsen/
├── machines/
│   ├── __init__.py
│   ├── flip_machine.py
│   ├── increment_machine.py
│   ├── cleaner_machine.py
│   └── even_checker_machine.py
├── turinglab/
│   ├── __init__.py
│   └── tm_engine.py
├── mini_rapor.md
├── requirements.txt
└── README.md
```

## Kurulum ve Çalıştırma

Projeyi bilgisayarınıza klonlayın:

```bash
git clone https://github.com/nisanurkk/turinglab-NisanurKirsen.git
cd turinglab-NisanurKirsen
```

Çalıştırmak istediğiniz makineye ait komutu terminal üzerinden yürütün.

### Flip Machine

```bash
python3 -m turinglab.tm_engine flip
```

### Unary Increment Machine

```bash
python3 -m turinglab.tm_engine increment
```

### Cleaner Machine

```bash
python3 -m turinglab.tm_engine cleaner
```

### Even Checker Machine

```bash
python3 -m turinglab.tm_engine even
```

Her çalıştırmada makinenin başlangıç şeridi, mevcut durumu, okunan ve yazılan semboller, hareket yönü ve işlem sonucundaki son durum terminal üzerinden görüntülenir.

Mevcut sürümde örnek girdiler kaynak kod içerisinde tanımlanmıştır.

## Gelecekteki Geliştirmeler

- Kullanıcı tarafından dinamik girdi alınması
- Özel geçiş kurallarının tanımlanabilmesi
- Grafiksel kullanıcı arayüzünün geliştirilmesi
- Şerit ve durum geçişlerinin görselleştirilmesi
- Otomatik birim testlerinin eklenmesi

## Geliştirici

**Nisanur Kirşen**

Selçuk Üniversitesi – Teknoloji Fakültesi  
Bilgisayar Mühendisliği

- [GitHub](https://github.com/nisanurkk)
- [LinkedIn](https://linkedin.com/in/nisanurkirsen)
