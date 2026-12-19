alter = int(input("Geben Sie ihr alter ein: "))
betrag = 0

if alter < 6:
    betrag = 0
elif alter < 18 :
    betrag =5
elif alter >65:
    betrag = 7
else :
    betrag = 10

rabatt = input("Ist heute Kinotag? ")
if rabatt == "j":
    betrag = betrag / 2
else:
    betrag == betrag

print(f"Preis: {betrag} Euro")

