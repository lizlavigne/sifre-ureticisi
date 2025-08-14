import random
import string

def sifre_generator(uzunluk):
    şifrem = string.ascii_letters + string.digits + string.punctuation
    sifre = ''.join(random.choice(şifrem) for _ in range(uzunluk))
    return sifre

uzunluk = int(input("Şifre uzunluğu belirtiniz: "))
print("Oluşturulan şifre:", sifre_generator(uzunluk))