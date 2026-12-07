# Zadanie 6

**Pomysł:** każde pytanie dotyczy jakiegoś przysłowia. Wystarczy znaleźć to przysłowie w zbiorze przysłów i odczytać z niego odpowiedź. Pytanie działa jak zapytanie do wyszukiwarki, a przysłowia jak dokumenty.

1. Zbieramy przysłowia i zamieniamy na lematy
2. Z pytania usuwamy części szablonowe (*według przysłowia*, *co*, *z czym*, *który wyraz*). Pozostałe słowa zamieniamy na lematy.
3. Każde przysłowie dostaje ocenę za to, ile słów zapytania zawiera. Rzadkie słowa (*motyka*, *słońce*) ważą więcej niż częste (*być*, *nie*), bo lepiej wskazują konkretne przysłowie (tak działa BM25). Bierzemy przysłowie z najwyższą oceną.
4. Układamy pytanie obok znalezionego przysłowia. Słowa wspólne się pokrywają, a odpowiedzią jest to, czego w pytaniu brakuje albo co się nie zgadza.
