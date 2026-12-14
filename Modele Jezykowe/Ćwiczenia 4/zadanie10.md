# Zadanie 10

**1. Tokenizacja.** BPE wytrenowane na tekście naturalnym jest nieoptymalne. Warto:
- trenować BPE **na kodzie**,
- dodać słowa kluczowe i częste konstrukcje jako pojedyncze tokeny (`def`, `return`, `self.`, `__init__`),
- dodać tokeny dla ciągów spacji (wcięć),
- dzielić identyfikatory po `snake_case`/`camelCase` (`get_user_name` → `get _user _name`), żeby części nazw się powtarzały,
- liczby dzielić na pojedyncze cyfry.

**2. Wcięcia.** W Pythonie wcięcia to składnia. Robimy jak tokenizer samego Pythona (moduł `tokenize`): zamieniamy je na tokeny `INDENT` / `DEDENT` (wejście / wyjście z bloku). Krótsze sekwencje, brak „liczenia spacji” przez model i prosta, jednoznaczna detokenizacja. Wariant prostszy: jeden token na każdy poziom wcięcia.

**3. PEP-8** to oficjalny przewodnik stylu Pythona: wcięcia 4 spacje, linie ≤ 79 znaków, `snake_case` dla funkcji i zmiennych, `CamelCase` dla klas, `UPPER_CASE` dla stałych, zasady spacji wokół operatorów. Zastosowanie: **normalizujemy dane treningowe** formatterem (`black`/`autopep8`). Mniej zbędnej różnorodności, więc model skupia się na treści. Konwencje nazw dają modelowi podpowiedź, czy nazwa to klasa, funkcja czy stała. Wygenerowany kod też można sformatować.

**4. Po co zmieniać nazwy (zachowując działanie kodu):**
- **augmentacja danych:** ten sam program z różnymi nazwami to więcej przykładów,
- model uczy się **struktury i znaczenia**, a nie zapamiętuje konkretnych nazw,
- zamiana złych nazw (`a`, `tmp2`, `x1`) na opisowe daje lepsze dane, więc model generuje czytelniejszy kod,
- anonimizacja (nazwy firmowe, dane osobowe) i mniejszy słownik.

**5. NLP w zamianie nazw:**
- **word2vec na identyfikatorach:** sąsiedzi w przestrzeni wektorów to synonimy nazw (`cnt` ≈ `count` ≈ `n_items`), więc mamy realistyczne podmiany do augmentacji,
- **maskowany LM (np. CodeBERT):** maskujemy wszystkie wystąpienia zmiennej i model przewiduje sensowną nazwę z kontekstu użycia (pomysł JSNice / DIRE),
- **seq2seq / LLM:** generowanie nazwy funkcji z jej ciała (code2seq) albo prompt „nadaj zmiennym opisowe nazwy”.

**6. Analiza statyczna.** Scenariusz: zmieniamy nazwę lokalnej zmiennej `x` w funkcji. Z drzewa składniowego (AST) i tablicy zasięgów wiemy, które wystąpienia `x` to **ta sama zmienna**. Nie ruszamy `obj.x`, zmiennej globalnej `x` ani `x` z innej funkcji. Sprawdzamy też, czy nowa nazwa nie koliduje z istniejącą ani z wbudowaną (`list`, `id`). Dzięki temu semantyka kodu na pewno się nie zmienia.
