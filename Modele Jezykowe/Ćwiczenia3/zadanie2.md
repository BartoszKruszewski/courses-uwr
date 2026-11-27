# Zadanie 2

**Rzadka reprezentacja:** wektor długości słownika, w którym współrzędna `c` to waga TF-IDF/PPMI słowa `c` jako kontekstu.

**Wada:** synonimy kontekstowe to osobne wymiary. *piękna żaglówka* i *śliczny żaglowiec* nie mają wspólnych współrzędnych, więc cos = 0.

**Procedura:**
1. Lematyzacja i rzadkie wektory.
2. Klasteryzacja słów na `k` klastrów (*piękny* i *śliczny* w jednym klastrze).
3. Nowe wektory: kontekstem jest klaster, nie słowo, więc mają `k` wymiarów.
4. Powtarzamy kroki 2–3 do stabilizacji.

**Klasteryzacja:** sferyczny k-means (kosinus, skaluje się), najlepiej miękki ze względu na wieloznaczność. Alternatywa: hierarchiczna, jak klastry Browna.
