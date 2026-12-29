prix = float(input("prix au compteur: "))
heure = float(input("heure (0 a 23): "))
if prix < 0 or heure <0 or heure >23: 
    print("erreur")
elif heure >= 20 or heure < 6:
    total = prix * 1.5 
    print(f"A payer :{total:.2F} DH")
else: 
    print(f"A payer :{prix:.2F} DH")

