# Zadanie 11

**Zad. 4 (poezja z BERT-a): projekt lub praca licencjacka.** Potrzebne zmiany:
- prawdziwa **sylabizacja i transkrypcja fonetyczna** polskiego (rymy liczone po wymowie, nie po pisowni), obsługa wyjątków akcentowych (*matematyka*, *zrobiliśmy*),
- trening własnego MLM na sylabach (lub adaptacja HerBERT-a) na dużym korpusie polskiej poezji i prozy,
- **ewaluacja:** automatyczna (zgodność z metrum/rymem, perplexity) + ankieta z ludźmi, porównanie z GPT z ograniczonym dekodowaniem (constrained decoding).

**Zad. 10 (LM dla Pythona): projekt.** Potrzebne zmiany:
- zawężenie do konkretnego, mierzalnego celu, np. „czy tokenizacja z `INDENT`/`DEDENT` + augmentacja nazwami poprawia pass@k na HumanEval”,
- mały model trenowany od zera na podzbiorze The Stack, porównanie z wersją bazową (ablacja).

**Zad. 8/9 (sortowanie, XOR): praca badawcza / licencjacka.** Potrzebne zmiany: systematyczne porównanie kodowań pozycji i rozmiarów modelu pod kątem **uogólniania na dłuższe ciągi** oraz analiza, czego nauczyły się wagi attention.
