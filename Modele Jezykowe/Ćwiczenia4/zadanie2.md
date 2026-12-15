# Zadanie 2

**Rola lematyzacji:** słownik zawiera formy podstawowe (lematy), a w tekście są formy odmienione. Lematyzacja zamienia np. *kobiecie* → *kobieta*, dzięki czemu da się sprawdzić tłumaczenie w słowniku (*kobieta* → *woman*).

**Metoda: sztuczny code-switching**
1. Bierzemy polski i angielski korpus.
2. W każdym zdaniu losowo (np. z p = 0.3) podmieniamy słowo na jego tłumaczenie ze słownika: słowo → lemat → tłumaczenie. Jeśli tłumaczeń jest kilka, losujemy jedno.
3. Trenujemy jeden word2vec na takim wymieszanym korpusie.

Teraz *woman* występuje w polskich kontekstach, w których zwykle stoi *kobieta* (i odwrotnie), więc ich wektory się zbliżają. Wektory słów spoza słownika też się wyrównują, bo dzielą konteksty z podmienionymi słowami.
