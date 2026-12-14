# Zadanie 12

*(Tekst do wklejenia na forum SKOS.)*

## Przywracanie polskich znaków diakrytycznych

**Zadanie:** na wejściu tekst pisany „bez ogonków” (`zolw je zupe w lozku`), na wyjściu poprawny tekst (`żółw je zupę w łóżku`). Problem jest niebanalny, bo wiele form jest dwuznacznych i trzeba patrzeć na kontekst: *laska* / *łaska*, *zle* → *źle* / *złe*, *sad* / *sąd*, *kosc* → *kość* / *kości*?

**Dane:** tworzone automatycznie i w dowolnej ilości. Bierzemy dowolny polski korpus (np. polska Wikipedia, korpus z pracowni) i usuwamy diakrytyki (ą→a, ł→l, ż/ź→z, ...). Każde zdanie daje parę (wejście, cel). Zbiór testowy: osobne artykuły oraz dodatkowo prawdziwe teksty „bez ogonków” (np. czaty, fora) poprawione ręcznie (~200 zdań).

**Modele do porównania:**
1. baseline: dla każdego słowa najczęstsza wersja z korpusu (słownik),
2. n-gramowy LM wybierający najlepszą kombinację wariantów (Viterbi),
3. klasyfikacja per znak: fine-tuning HerBERT-a / polskiego BERT-a albo mały transformer znakowy, który dla każdej litery a/c/e/l/n/o/s/z przewiduje wariant.

**Metryki:** dokładność na słowach, które mają więcej niż jeden wariant (słowa jednoznaczne zawyżają wynik), oraz odsetek zdań poprawionych w całości.

**Rozszerzenia:** odporność na literówki, tekst mieszany (część ogonków jest, części brak), rozmiar modelu a jakość (czy da się to zrobić w przeglądarce).
