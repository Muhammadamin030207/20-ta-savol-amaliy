# 1. Ro‘yxatdagi sonlarning yig‘indisini hisoblovchi funksiya yozing.

def yigindi(sonlar: list[int]) -> int:
    return sum(sonlar)

print(yigindi([1, 2, 3, 4, 5, 2, 3, 34, 4, 56, 76, 87, 89, 21, 43, 54]))

print("_" *30)

# 2.  Matn uzunligini qaytaruvchi funksiya yozing.

def uzunligi(matn: str) -> int:
    return len(matn)

print(uzunligi("Salom dunyo"))

print("_" *30)

# 3. Berilgan sonning faktorialini hisoblovchi funksiya yozing.

def faktorial(son: int) -> int:
    natija = 1
    for i in range(1, son + 1):
        natija *= i
    return natija

print(faktorial(5))

print("_" *30)

#  4. N ta Fibonacci sonini hosil qilib qaytaruvchi funksiya yozing.

def fibonacci(n: int) -> list[int]:
    sonlar = [0, 1]
    for i in range(2, n):
        sonlar.append(sonlar[i-1] + sonlar[i-2])
    return sonlar[:n]

print(fibonacci(10))

print("_" *30)

# 5. Berilgan ro‘yxatdan faqat juft sonlarni qaytaruvchi funksiya yozing.

def juft(sonlar):
    natija = []
    for son in sonlar:
        if son % 2 == 0:
            natija.append(son)
    return natija

print(juft([1, 2, 3, 4, 5, 6,7,8,9,10,11,12,3,13,14,15,16,17,18,19,20]))

print("_" *30)

#  6. So‘z palindrom ekanligini tekshiruvchi funksiya yozing.
def palindrom(soz: str) -> bool:
    return soz == soz[::-1]

print(palindrom("level"))

print("_" *30)

#  7. Sonni berilgan darajaga oshiruvchi funksiya yozing.
def daraja(son: int, d: int) -> int:
    return son ** d

print("12:", daraja(4, 4))  

print("_" *30)

# 8.  Ismlar ro‘yxatini bosh harf bilan qaytarish
def ismlar(ismlar: list[str]) -> list[str]:
    return [ism.capitalize() for ism in ismlar]

print("13:", ismlar(["ali", "vali", "hasan"])) 

print("_" *30)


# 9.  Lug‘atdan eng katta qiymatni qaytaruvchi funksiya yozing.
def qiymat(lugat: dict[str, int]) -> int:
    return max(lugat.values())

print("14:", qiymat({"Ali": 45, "Vali": 90, "Hasan": 75}))  

print("_" *30)

# 10. Ro‘yxatdagi qiymatlarni faqat bir martadan qaytaruvchi funksiya yozing.
def qiymatlar(sonlar: list[int]) -> list[int]:
    return list(set(sonlar))

print("15:", qiymatlar([1, 2, 2, 3, 4, 4, 5]))  

print("_" *30)



# 11. Matndagi so‘zlar sonini hisoblovchi funksiya yozing.
def soni(matn: str) -> int:
    return len(matn.split())

print("16:", soni("Salom dunyo bu Python darsi"))  

print("_" *30)



# 12.  Ro‘yxatdagi sonlarning o‘rtacha qiymatini qaytaruvchi funksiya yozing.
def ortacha(sonlar: list[int]) -> float:
    return sum(sonlar) / len(sonlar)

print("17:", ortacha([10, 20, 30, 40]))  


print("_" *30)

# 13. Ikki matnni birlashtiruvchi funksiya yozing.
def birlashtir(matn1: str, matn2: str) -> str:
    return matn1 + matn2

print("18:", birlashtir("Salom ", "dunyo"))  


print("_" *30)

# 14.  Ro‘yxatdan faqat musbat sonlarni qaytaruvchi funksiya yozing.
def musbat_sonlar(sonlar: list[int]) -> list[int]:
    return [son for son in sonlar if son > 0]

print("19:", musbat_sonlar([-3, -1, 0, 2, 5, 7])) 


print("_" *30)


# 15. Berilgan sonning raqamlari yig‘indisi
def yigindisi(son: int) -> int:
    return sum(int(rakam) for rakam in str(son))

print("20:", yigindisi(12345)) 


# 16. Matndagi eng ko‘p uchraydigan harf
def eng_kop_harf(matn: str) -> str:
    eng_kop = max(set(matn), key=matn.count)
    return eng_kop

print("21:", eng_kop_harf("assalomu aleykum")) 


# 17. Ikki ro‘yxat kesishmasi
def kesishma(r1: list[int], r2: list[int]) -> list[int]:
    return list(set(r1) & set(r2))

print("22:", kesishma([1, 2, 3, 4], [3, 4, 5, 6])) 


# 18. Son tub ekanligini tekshirish
def tubmi(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

print("23:", tubmi(7))  
print("23:", tubmi(8))  


# 19. Ro‘yxatni tartiblab, unikal qiymatlarni qaytarish
def tartib(sonlar: list[int]) -> list[int]:
    return sorted(set(sonlar))

print("24:", tartib([5, 3, 1, 2, 3, 1, 4])) 


# 20. Ism va baholardan o‘rtacha baho
def ortacha_baho(ism: str, baholar: list[int]) -> float:
    return sum(baholar) / len(baholar)

print("25:", ortacha_baho("Ali", [4, 5, 3, 5]))  
def bosh_harf_ismlar(ismlar: list[str]) -> list[str]:
    return [ism.capitalize() for ism in ismlar]

print("13:", bosh_harf_ismlar(["ali", "vali", "hasan"])) 

