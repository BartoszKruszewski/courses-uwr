# Zadanie 3

Papuga umie policzyć, jak bardzo prawdopodobny jest dany tekst.

**a) Negatywy losowe:** sprawdzamy, czy `s1` pomaga przewidzieć `s2`: porównujemy prawdopodobieństwo `s2` po `s1` z prawdopodobieństwem samego `s2`. Jeśli wzrost jest większy niż próg, to są to kolejne zdania. Losowe zdanie zwykle jest o czymś innym, więc `s1` mu nie pomaga.

**b) Zamieniona kolejność:** liczymy prawdopodobieństwo tekstu `s1 s2` i tekstu `s2 s1`. Wybieramy bardziej prawdopodobną kolejność. Oba teksty mają te same słowa, więc porównanie jest uczciwe.

**Bez sieci (wariant a):** zdanie zamieniamy na średnią wektorów word2vec jego słów. Liczymy dwie cechy: podobieństwo (cosinus) wektorów obu zdań i liczbę wspólnych słów. Na tych cechach uczymy prosty klasyfikator (regresję logistyczną). Przykłady do nauki bierzemy z korpusu: sąsiednie zdania na „tak”, losowe na „nie”.
