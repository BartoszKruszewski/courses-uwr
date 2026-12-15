# Zadanie 9

XOR dwóch bitów jest trywialny. Ciekawszy jest **XOR wielu bitów (parzystość)**: czy w ciągu jest nieparzyście wiele jedynek.

**Eksperyment:**
1. **Dane:** losowe ciągi bitów, etykieta = XOR wszystkich bitów. Format: `1 0 1 1 SEP 1`.
2. **Model:** mały transformer trenowany od zera, w dwóch wariantach:
   - (a) od razu podaje wynik,
   - (b) wypisuje bieżący XOR po każdym bicie (`1 0 1 1 SEP 1 1 0 1`), a ostatni token to wynik.
3. **Ewaluacja:** dokładność na ciągach długości z treningu (np. ≤ 20) i na dłuższych (np. 100). 50% to zgadywanie.

**Intuicja:**
- (a) Na krótkich ciągach się nauczy, ale na dłuższych spadnie do **~50%**. Zmiana dowolnego bitu zmienia wynik, a to jest dla transformera trudne.
- (b) Każdy krok to XOR tylko dwóch bitów (poprzedni wynik i bieżący bit), więc wyjdzie **prawie 100%**, także na dłuższych ciągach.
