# Zadanie 3

`logP` to log-prawdopodobieństwo tekstu według Papugi.

**a) Negatywy losowe:** `logP(s2 | s1) − logP(s2) > próg`, czyli `s1` ułatwia przewidzenie `s2`. Losowe zdanie ma zwykle inny temat.

**b) Zamieniona kolejność:** `logP(s1 s2) > logP(s2 s1)`, czyli wygrywa bardziej prawdopodobna kolejność.

**Bez sieci (wariant a):** cechy to cosinus średnich wektorów w2v (ważonych IDF) obu zdań oraz liczba wspólnych lematów. Na nich uczymy regresję logistyczną na parach wziętych z korpusu.
