przykladowytekst = "ACBDBCABCADCBDCBADBDCADBACBCDBACBDCBADCBDABCDBCACBACBACBABCCBCADBCABCBDCBDBCACDCBDBCADBCACADBCABCBDCBDBCABCBDACBDB"
klucz = "DACB"
k = len(klucz)
t = len(przykladowytekst)
znalezione = False

for i in range(t - len(klucz) + 1):
    if przykladowytekst[i:i + k] == klucz:
        print(f"Klucz na pozycji {i}")
        znalezione = True

if not znalezione:
    print("brak klucza.")
 