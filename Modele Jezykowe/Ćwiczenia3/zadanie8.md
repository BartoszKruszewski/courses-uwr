# Zadanie 8

**Start:** słownik to wszystkie znaki plus podciągi o długości ≤ `L` i częstości ≥ `f`. Spacja to zwykły znak, więc algorytm nie zależy od języka.

**Tokenizacja korpusu:** Viterbi maksymalizujący `∏ p(wᵢ)`, a `p` liczymy z tej tokenizacji.

**Krok:**
1. Dla tokenu `t`: `seg(t)` to najlepszy podział `t` na pozostałe tokeny.
2. `loss(t) = count(t) · [log p(t) − Σ log p(seg(t))]`.
3. Usuwamy ok. 10% tokenów o najmniejszej stracie (pojedyncze znaki zostają) i podmieniamy ich wystąpienia na `seg(t)`.
4. Przeliczamy `p` i powtarzamy, aż osiągniemy docelowy rozmiar.

**Dlaczego to kryterium:** `−log ∏ p(wᵢ)` to długość kodu korpusu (MDL). Premiuje częste, sensowne jednostki (rdzenie, końcówki), daje krótkie sekwencje i jest zgodne z celem modelu językowego.
