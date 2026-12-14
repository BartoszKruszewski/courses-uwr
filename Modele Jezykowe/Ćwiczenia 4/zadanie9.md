# Zadanie 9

XOR dwóch bitów jest trywialny (umie go już MLP z jedną warstwą ukrytą). Ciekawe pytanie dotyczy **XOR-a wielu bitów, czyli parzystości**: czy liczba jedynek w ciągu jest nieparzysta.

**Eksperyment:**
1. **Dane:** losowe ciągi bitów długości `n`, etykieta = XOR wszystkich bitów. Format: `1 0 1 1 SEP 1`.
2. **Modele:** mały transformer trenowany od zera, w dwóch wariantach:
   - (a) odpowiedź od razu (1 token po `SEP`),
   - (b) **scratchpad / chain-of-thought:** model wypisuje bieżący XOR po każdym bicie (`1 0 1 1 SEP 1 1 0 1`), a ostatni token to wynik.
3. **Ewaluacja:** dokładność dla długości z treningu (np. n ≤ 20) i dla dłuższych (n = 40, 100). 50% = zgadywanie.
4. Kontrola: ten sam test dla małego LSTM, który powinien sobie radzić.

**Intuicja:**
- (a) Dla krótkich `n` się nauczy, ale trening jest trudny (gradient nie podpowiada, który bit coś zmienia). Dla długości spoza treningu wynik spada do **~50%**. Parzystość jest maksymalnie „czuła”, bo zmiana dowolnego bitu zmienia wynik, a dla transformerów to znany trudny przypadek (Hahn 2020).
- (b) Ze scratchpadem każdy krok to XOR dwóch bitów (poprzedni wynik i bieżący bit), więc jest **prawie 100%**, także na dłuższych ciągach.
