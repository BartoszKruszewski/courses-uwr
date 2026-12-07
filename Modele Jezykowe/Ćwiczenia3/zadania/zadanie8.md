# Zadanie 8

**BPE** zaczyna od pojedynczych liter i skleja najczęstsze pary w nowe tokeny, aż tokenów jest dość. My robimy odwrotnie: zaczynamy od bardzo wielu tokenów i usuwamy niepotrzebne.

**Start:** tokenami są wszystkie litery i wszystkie często występujące kawałki tekstu (np. `kot`, `kotem`, `się`, `ie `). Spacja to zwykły znak, więc nie szukamy słów i algorytm działa dla każdego języka.

**Korpus:** cały czas trzymamy korpus podzielony na tokeny. Dzielimy go tak, żeby wychodziło jak najmniej kawałków, ale z preferencją dla częstych tokenów (to właśnie daje największe `∏ p(wᵢ)`, gdzie `p(w)` to częstość tokenu `w`).

**Jeden krok:**
1. Dla każdego tokenu sprawdzamy, na jakie mniejsze tokeny by się rozpadł, np. `kotem` → `kot` + `em`.
2. Patrzymy, ile byśmy stracili, gdyby go usunąć. Mało tracimy, gdy token jest rzadki, a jego kawałki są częste.
3. Usuwamy kilka procent tokenów, na których tracimy najmniej, i w korpusie zastępujemy je ich kawałkami. Pojedyncze litery zawsze zostają.

Powtarzamy, aż zostanie tyle tokenów, ile chcemy.

**Przykład:** rzadkie `kotem` zostanie usunięte, bo `kot` + `em` są częste. Bardzo częste `się` zostaje.

**Dlaczego to kryterium ma sens:** każdy token mnoży wynik przez liczbę mniejszą od 1, więc wygrywa podział na jak najmniej kawałków. Jednocześnie rzadki token ma małe `p`, więc się nie opłaca. Zostają więc fragmenty długie i częste (częste słowa, rdzenie, końcówki). To ten sam cel, który ma model językowy: wysokie prawdopodobieństwo tekstu.
