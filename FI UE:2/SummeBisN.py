n = int(input("Geben Sie eine Zahl ein: "))
summe_2=0
summe = 0 
i = 1
while i <= n:
    summe = summe + i
    i = i+1
print(summe)
j = 0
while j <= n:
    if j % 2 == 0:
        summe_2 = j + summe_2
    j = j +1

print (summe_2)
