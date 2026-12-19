
i = 1
anzahl = 0
summe = 0
durchschnitt = 0
while i > 0:
    i = int(input("Geben Sie eine Zahl ein: "))
    summe = summe +i
    if i >0:
        anzahl = anzahl +1

durchschnitt = summe / anzahl
print(f"Summe: {summe}")
print(f"Anzahl: {anzahl}")
print(f"Durchschnitt: {durchschnitt}")
