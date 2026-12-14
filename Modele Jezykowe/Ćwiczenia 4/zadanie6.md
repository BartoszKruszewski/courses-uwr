# Zadanie 6

**Właściwość:** w standardowym MLM maskujemy **wiele tokenów naraz** (~15% sekwencji), wszystkie tym samym tokenem `[MASK]`.

**Dlaczego to problem bez pozycji:** wszystkie tokeny `[MASK]` mają identyczne wejście, a bez osadzeń pozycyjnych również identyczny kontekst (ten sam worek pozostałych tokenów). Dlatego w każdej warstwie dostają **identyczny wektor** i model zwraca dla nich **ten sam rozkład**. Przykład: dla „Ala `[MASK]` kota, a `[MASK]` ma psa” model musi dla obu masek przewidzieć to samo, choć poprawne odpowiedzi są różne. Najlepsze, co może zrobić, to przewidzieć mieszankę wszystkich zamaskowanych słów. Sygnał uczący jest rozmyty.

**Jak naprawić:**
- maskować **jeden token na przykład** (drożej, ale problem znika),
- albo zrobić z wielu masek jeden cel: przewidywać **multizbiór** zamaskowanych słów (strata bag-of-words bez przypisania do pozycji),
- albo dać maskom różne tokeny `[MASK_1]`, `[MASK_2]`, ... i przy liczeniu straty dopasować optymalnie przewidywania do słów, np. algorytmem węgierskim.
