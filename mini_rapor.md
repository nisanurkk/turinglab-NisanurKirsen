# TURING MACHINE PROJESİ 

# Proje Amacı: 

# Pyhton ile temel bir Turing Machine simülatörü geliştirilmiştir. 
# Amaç turing machine mantığını anlamak ve state, transition, tape gibi temel kavramların nasıl çalıştıklarını uygulamalı olarak görmekti. 
# Örnek olarak farklı turing machine örnekleri oluşturuldu ve seçilebilir hale getirildi. 


## Sistem Yapısı: 

# temel iki ana yapı bulunmakta: 

# Tape Sınıfı ve TuringMachine sınıfı


# Tape Sınıfı: 

# Bu sınıf turing machine şeridini temsil eder. 
# bu sınıf içerisinde okuma(read), yazma (write), sağa hareket etme (move_right), sola hareket etme (move_left) işlemleri gerçekleştirildi. 

# ayrıca şerit yapısı gerektiğinde sağa ve sola doğru genişleyebilecek şekilde tasarlandı. 

# TuringMachine Sınıfı: 

# Bu sınıf içerisinde state kontrolü, transition işlemleri, step mantığı, accept/reject durumları gerçekleştirildi. 

# makine her adımda mevcut durumdaki state ve okunan karaktere göre uygun transition kuralını uygulayarak işlemleri gerçekleştiriyor. 


### Oluşturulan Turing Machine Örnekleri 

# 4 farklı amaçlara sahip Turing Machine örnekleri geliştirildi. 

# 1. Flip machine 

# Bu makine binary input içindeki tüm 0 ve 1 değerlerini tersine çevirir. 
# örnek: 1011 -> 0100

# 2. Unary Increment Machine 

# Bu makine unary sayı sistemindeki input'un sonuna bir adet 1 ekler. 
# örnek: 111 -> 1111

# 3. Cleaner Machine

# bu makine input içindeki tüm karakterleri blank B sembolüne dönüştürür. 
# örnek: 101001 -> BBBBBB 

# 4. Even checker Machine 

# Bu makine binary sayının çift veya tek olduğunun kontrolünü yapar 
# örnek: 1010 -> q_accept çifttir
#        1011 -> q_reject tektir



#### Programın Çalıştırılması

# Makine seçimi command line üzerinden aşağıdaki gibi yapılabilir. 


# python3 -m turinglab.tm_engine flip

# python3 -m turinglab.tm_engine increment

# python3 -m turinglab.tm_engine cleaner

# python3 -m turinglab.tm_engine even