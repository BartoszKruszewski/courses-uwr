# Zadanie 2

**Rzadka reprezentacja:** słowo opisujemy wektorem długości całego słownika. Pozycja `c` mówi, jak często słowo występuje obok słowa `c` (ważone TF-IDF, żeby słowa występujące wszędzie, jak *i*, *się*, mało znaczyły). Prawie wszystkie pozycje to zera.

**Wada:** synonimy to osobne pozycje. Jeśli *żaglówka* występuje tylko z *piękny*, a *żaglowiec* tylko z *śliczny*, to ich wektory nie mają nic wspólnego (cosinus = 0), choć znaczą prawie to samo.

**Procedura:**
1. Liczymy rzadkie wektory słów.
2. Grupujemy (klasteryzujemy) podobne słowa w `k` grup, np. *piękny* i *śliczny* trafiają do jednej grupy.
3. Liczymy wektory od nowa, ale kontekstem jest teraz grupa, a nie pojedyncze słowo. Wektor ma tylko `k` wymiarów, a *żaglówka* i *żaglowiec* są już podobne.
4. Kroki 2–3 można powtórzyć.

**Klasteryzacja:** k-means na cosinusie (prosty i szybki dla wielu słów). Lepiej w wersji miękkiej, w której słowo może należeć do kilku grup, bo słowa bywają wieloznaczne (*zamek*).
