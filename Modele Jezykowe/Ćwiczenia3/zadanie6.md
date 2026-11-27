# Zadanie 6

**Baza:** zbiór przysłów (Wikicytaty, słowniki) zaindeksowany po lematach, z wyszukiwaniem BM25.

**„Z czym / Co według przysłowia…?”** Lematy pytania bez szablonu (*porywać się, słońce*) to zapytanie, a wynikiem jest przysłowie *„Porywać się z motyką na słońce”*. Odpowiedź to brakująca część w formie pasującej do pytania (*z czym* → **z motyką**).

**„Który wyraz jest błędny?”** Dla każdej pozycji szukamy przysłowia zgodnego na wszystkich pozostałych pozycjach: *„Co dwie głowy, to nie jedna”*. Niezgodne słowo to odpowiedź: **trzy**.

**Zapas:** wyszukiwanie n-gramów w dużym korpusie.
