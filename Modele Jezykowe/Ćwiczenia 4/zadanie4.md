# Zadanie 4

Tokeny to sylaby z oznaczonym wariantem: `S` (samodzielne słowo), `P` (początek), `Ś` (środek), `K` (koniec). Dzięki temu z samych tokenów widać granice słów, a więc i **akcent**: w polskim pada na przedostatnią sylabę słowa.

**Pomysł:** generujemy metodą z zad. 3, ale przed wyborem tokenu **zerujemy prawdopodobieństwa tokenów, które łamią warunki** (maskowanie logitów). Działa to, bo BERT pozwala dowolnie ustalać pozycje.

Warunki: 
- **Długość wersu**: Liczba sylab zgadza się automatycznie, bo 1 token = 1 sylaba.
- **Poprawność słów**: Dozwolone sąsiedztwa: po `P` lub `Ś` musi stać `Ś` albo `K`, a po `K` lub `S` musi stać `P` albo `S`. Wers zaczyna się od `P`/`S` i kończy na `K`/`S`.
- **Metrum (akcent na sylabach 1, 3, 5, 7).** Sylaba jest akcentowana, gdy jest jednosylabowym słowem `S` albo przedostatnią sylabą słowa (czyli stoi tuż przed `K`). Narzucamy to, ograniczając warianty na pozycjach: np. na pozycji nieakcentowanej po akcentowanej musi stać `K`, a na pozycji akcentowanej nie może stać `K`.
- **Rymy (np. ABAB).** Rym żeński = zgodność od samogłoski przedostatniej sylaby do końca wersu.
    - Najpierw generujemy **końcówki wersów** (2 ostatnie sylaby) dla wersu 1.
    - Dla wersu 3 dopuszczamy tylko sylaby rymujące się z wersem 1: ta sama ostatnia sylaba i ta sama samogłoska + koda w przedostatniej. Tak samo dla wersów 2 i 4.
    - Dopiero potem wypełniamy resztę pozycji.

Kolejność odmaskowywania:
1. rymy (najtrudniejsze)
2. pozycje akcentowane
3. reszta.
