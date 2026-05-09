from bubblesort import bubble_sort

tablica = [1, 2, 5, 3, 78, 0,12, 22, 11, 9]

try:
    szukana_liczba = int(input("Podaj liczbę, a ja poszukam:\n"))
except ValueError:
    print("Nie podałeś poprawnej liczby.")
    raise SystemExit(1)

tablica, _ = bubble_sort(tablica)
print(f"Posortowana tablica: {tablica}")
left = 0
right = len(tablica) - 1
czyJest = False
ilerazy = 0

while left <= right:
    ilerazy += 1
    mid = (left + right) // 2
    if tablica[mid] == szukana_liczba:
        czyJest = True
        break
    if tablica[mid] < szukana_liczba:
        left = mid + 1
    else:
        right = mid - 1

if not czyJest:
    ilerazy = 0

odpowiedz = "tak" if czyJest else "nie"
print(f"Czy znaleźliśmy liczbę {szukana_liczba}? {odpowiedz}")
print("Ile interacji: \n" + str(ilerazy))
