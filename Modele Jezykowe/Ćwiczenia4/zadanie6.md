# Zadanie 6

**Właściwość:** w standardowym MLM maskujemy **wiele tokenów naraz** (~15% sekwencji), wszystkie tym samym tokenem `[MASK]`.

**Dlaczego to problem bez pozycji:** wszystkie tokeny `[MASK]` mają identyczne wejście, a bez osadzeń pozycyjnych również identyczny kontekst (ten sam worek pozostałych tokenów). Dlatego w każdej warstwie dostają **identyczny wektor** i model zwraca dla nich **ten sam rozkład**. Przykład: dla „Ala `[MASK]` kota, a `[MASK]` ma psa” model musi dla obu masek przewidzieć to samo, choć poprawne odpowiedzi są różne. Najlepsze, co może zrobić, to przewidzieć mieszankę wszystkich zamaskowanych słów. Sygnał uczący jest rozmyty.
