n1 = int(input("premier nombre : "))
n2 = int(input("deuxieme nombre : "))
if n1 == 0 or n2 == 0:
    print("produit nul")
elif (n1 > 0 and n2 > 0) or (n1 < 0 and n2 <0):
    print("produit positif")
elif (n1 < 0 and n2 > 0) or (n1 > 0 and n2 <0):
    print("produit negatif")

