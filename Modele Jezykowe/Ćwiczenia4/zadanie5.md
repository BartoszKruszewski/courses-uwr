# Zadanie 5

**Co to za model:** bez osadzeń pozycyjnych self-attention nie widzi kolejności. Permutacja tokenów na wejściu daje tę samą permutację wyjść. Model widzi więc **worek tokenów** (multizbiór), ale za to **kontekstowy**: wektor każdego tokenu zależy od wszystkich pozostałych.

**Czy jest użyteczny? Tak**, w zadaniach, w których kolejność jest mało ważna:
- klasyfikacja tematu / dziedziny / języka tekstu, wykrywanie spamu, w dużej mierze sentyment,
- wyszukiwanie dokumentów i embeddingi zdań do podobieństwa semantycznego,
- ujednoznacznianie sensu słów: *zamek* obok {drzwi, klucz} ≠ *zamek* obok {król, wieża}, a do tego kolejność nie jest potrzebna,
- ekstrakcja słów kluczowych, tagowanie dokumentów.

Nie nadaje się do zadań zależnych od składni (kto kogo: „pies gryzie kota” = „kot gryzie psa”), tagowania części mowy, NER, QA ze wskazywaniem fragmentu ani do generowania. NP raczej zostaje w firmie.

**Duży słownik to okoliczność sprzyjająca.** Kolejność gubimy tylko *między* tokenami, a wewnątrz tokenu zostaje zachowana. Przy dużym słowniku tokeny to całe słowa, czasem nawet frazy (*New_York*, *nie_lubię*), więc tracimy mało. Przy małym słowniku (krótkie podsłowa, litery) worek kawałków nie pozwala nawet odtworzyć słów, np. {*ko*, *t*} → *kot* czy *tko*?
