# Zadanie 10

**Zadanie Riddles:** dostajemy opis (zagadkę) i trzeba zgadnąć słowo, np. *„duże zwierzę z trąbą, żyje w Afryce”* → **słoń**.

**Wektor tekstu:** word2vec daje wektor dla każdego słowa. Wektor całego tekstu (zagadki, definicji) to średnia wektorów jego słów. Rzadkie słowa (*trąba*) liczymy z większą wagą niż częste (*duży*, *żyć*), bo więcej mówią.

**Scenariusz 1. Najbliższe słowo:**
1. Liczymy wektor zagadki.
2. Szukamy słów, których wektory są najbliżej niego (największy cosinus).
3. Pomijamy słowa, które są w samej zagadce, bo inaczej wygrałaby np. *trąba*.

Działa, bo *słoń* występuje w tekstach obok *trąba*, *Afryka* i *zwierzę*, więc jego wektor jest blisko średniej tych słów.

**Scenariusz 2. Porównanie z definicjami:**
1. Dla każdego słowa mamy wzorcową definicję, np. *słoń: „duży ssak roślinożerny z trąbą i ciosami”*. Liczymy wektory wszystkich definicji.
2. Liczymy wektor zagadki.
3. Odpowiedzią jest słowo, którego definicja ma wektor najbliższy wektorowi zagadki.

Działa lepiej niż scenariusz 1, bo porównujemy opis z opisem: zagadka i definicja opisują tę samą rzecz podobnymi słowami.

**Scenariusz 3. Nauczone przejście z opisu do słowa:**
Średnia słów opisu nie leży dokładnie w miejscu opisywanego słowa, tylko gdzieś obok. To przesunięcie można wyuczyć:
1. Mamy pary (opis, słowo): definicje ze słowami i przykładowe zagadki z odpowiedziami.
2. Uczymy regresję liniową, czyli macierz `W`, taką że `W · wektor_opisu ≈ wektor_słowa` dla jak największej liczby par.
3. Dla nowej zagadki liczymy `W · wektor_zagadki` i bierzemy najbliższe słowo.

Przykładowe zagadki przydają się też do sprawdzenia, który scenariusz działa najlepiej.
