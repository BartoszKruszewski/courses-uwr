# Zadanie 8

**Eksperyment:**
1. **Dane (syntetyczne, nieograniczone):** losowe ciągi `n` liczb z zakresu `[0, M]`, z powtórzeniami. Format: `5 12 3 12 SEP 3 5 12 12`.
2. **Tokenizacja:** dwa warianty: (a) każda liczba to jeden token, (b) liczba rozbita na cyfry. W wariancie (b) model musi jeszcze porównywać liczby wielocyfrowe.
3. **Model:** mały transformer typu GPT (np. 4 warstwy) trenowany od zera. Strata liczona tylko na części po `SEP`.
4. **Ewaluacja:** dokładność *exact match* (cały ciąg poprawny) oraz osobno sprawdzenie, czy wynik jest permutacją wejścia i czy jest niemalejący.
   - **w rozkładzie:** te same `n` i `M` co w treningu,
   - **poza rozkładem:** dłuższe ciągi (np. trening n ≤ 10, test n = 20, 50), większe liczby, dużo powtórzeń, ciągi już posortowane / odwrotnie posortowane.
5. Dodatkowo: test dużego wytrenowanego LLM-a z kilkoma przykładami w prompcie (few-shot).

**Intuicja:**
- W rozkładzie: **prawie 100%**. Sortowanie łatwo zapisać w attention: „znajdź najmniejszą liczbę z wejścia większą od ostatnio wypisanej”. Przy powtórzeniach trzeba jeszcze liczyć wystąpienia. Wiadomo, że da się je zapisać w RASP (język opisujący, co umie transformer).
- **Uogólnianie na dłuższe ciągi słabe:** typowe błędy to zgubiony lub zdublowany element i zła liczba powtórzeń. Zależy to mocno od kodowania pozycji (lepiej względne, np. RoPE/ALiBi).
- Duże LLM-y sortują krótkie listy dobrze, a przy długich listach się mylą.
