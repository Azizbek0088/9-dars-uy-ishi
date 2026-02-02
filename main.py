#1
sonlar=[1,2,3,4,5,6,7,8,9]
kopaytma3= list(map(lambda x:x * 3,sonlar))
print(kopaytma3)

#2
def kvadrat_oshr(num):
    return num**2

sonlar=[1,2,3,4,5,6,7,8,9]
kvadratga_oshir=list(map(kvadrat_oshr,sonlar))
print(kvadratga_oshir)

#3
royxat=["Python manga yoqadi"]

def katta_harf(matn):
    return matn.upper()
katta_harfga_otkaz=list(map(katta_harf,royxat))
print(katta_harfga_otkaz)

#4
ismlar=["Azizbek","Shaxrizod","Beknur"]
def ism_len(ism):
    return len(ism)
ismlar_len=list(map(ism_len,ismlar))
print(ismlar_len)

#5
sonlar=[1,-2,3,-4,5,-6,7,-8,9]
def manfiy_to_musbat(son):
    return son * (1 - 2 * (son < 0))
musbatlar=list(map(manfiy_to_musbat,sonlar))
print(musbatlar)

#6
narxlar=[300,500,700]
def narxlar_foiz(narx):
    return (narx*15)/100
foiz=list(map(narxlar_foiz, narxlar))
print(foiz)

sonlar=[1,2,3,4,5,6,7,8,9,10]

def sonlar_juftnol_toqoziga(son):
    return son*(son%2)

sonlarr=list(map(sonlar_juftnol_toqoziga,sonlar))
print(sonlarr)


#8
royxat=["Najot ta'lim eng zori","Dasturlash juda qiziq"]

def undov_qosh(a):
    return a+"!"
undov=list(map(undov_qosh,royxat))
print(undov)

#9
sonlar=[1,2,3,4,5,6,7,8,9,10]
juft_son=list(filter(lambda a:a%2==0,sonlar))
print(juft_son)

#10
sonlar=[1,2,3,-4,5,-7,9,-10]
musbat_sonlar=list(filter(lambda son:son>0, sonlar))
print(musbat_sonlar)

#11
royxat=["Men kelajakda chet elda oqimoqchiman"]
sozlar_list=royxat[0].split()
sozlar=list(filter(lambda soz:len(soz)>5,sozlar_list))
print(sozlar)

#12
sozlar=[1,2,3,4,5,6,7,8,9,10,15]
beshga_bolinadigan=(list(filter(lambda son: son%5==0,sozlar)))
print(beshga_bolinadigan)

#13
ismlar=[
    "Azizbek",
    "Bobur",
    "Asadbek",
    "Beknur",
    "Abdullox"
]
a_ism=list(filter(lambda ism:ism.startswith("A"),ismlar))
print(a_ism)

#14
sonlar=[-1,-2,-3,0,1,2,3,4,5]
sonlar=list(filter(lambda son:son>=0,sonlar))
print(sonlar)

#15
saturlar=[
    "Men Python dasturlashni o'rganmoqchiman",
    "Bugun ob-havo juda yaxshi bo'ldi",
    "python tilida kod yozish juda qulay",
    "Dunyo bo'ylab sayohat qilmoqchiman"
]
natija=list(filter(lambda s: "python" in s.lower(),saturlar))
print(natija)