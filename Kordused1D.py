# Küsi kasutajalt, mitu kuuske soovitakse
n = int(input("Sisesta kuuskede arv (1–9): "))

# Ühe kuuse kuju
kuusk = [
    "   /V\\    ",
    "  / V \\   ",
    " / V V \\  ",
    "/VV V VV\\ "
]

# Iga kuuse rida korrutatakse n-ga
for rida in kuusk:
    print(rida * n)



    # Küsi kasutajalt arvu R
R = int(input("Sisesta arv R: "))

tulemus = 1
on_paaritud = False  # kontrollime, kas üldse oli paarituid arve

for arv in range(1, R + 1):
    if arv % 2 != 0:  # kui arv on paaritu
        tulemus *= arv
        on_paaritud = True

if on_paaritud:
    print("Paaritute arvude korrutis:", tulemus)
else:
    print("Vahemikus ei olnud paarituid arve.")



    # Küsi kasutajalt numbreid
sisend = input("Sisesta arvud tühikutega (nt: -3 0 5 8 -2 10): ")

# Muudame sisendi arvude loendiks
arvud = list(map(int, sisend.split()))

positiivseid = 0
for arv in arvud:
    if arv > 0:
        positiivseid += 1

print("Positiivseid arve on:", positiivseid)



# Küsi kasutajalt üks naturaalarv
arv = input("Sisesta naturaalarv: ")

paaris = 0
paaritu = 0

for sümbol in arv:
    number = int(sümbol)
    if number % 2 == 0:
        paaris += 1
    else:
        paaritu += 1

print("Paarisarvude arv:", paaris)
print("Paaritute arvude arv:", paaritu)



# Küsi kasutajalt kaks arvu
A = int(input("Sisesta A: "))
B = int(input("Sisesta B: "))

# Kui A on suurem kui B, vahetame nad
if A > B:
    A, B = B, A

summa = 0
for arv in range(A, B + 1):
    summa += arv

print("Arvude", A, "kuni", B, "summa on:", summa)

