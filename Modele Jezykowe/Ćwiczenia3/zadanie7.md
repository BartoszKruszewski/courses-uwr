# Zadanie 7

**Baseline:** pytanie wysyłamy do wyszukiwarki Wikipedii i zwracamy tytuł pierwszego artykułu, który nie pokrywa się z pytaniem. Jeśli nic nie pasuje, usuwamy pierwszy token pytania i szukamy ponownie.

**Dlaczego działa:**
- Pytanie quizowe opisuje encję, a artykuł o niej zawiera te słowa, więc jego tytuł jest odpowiedzią.
- Filtr pokrycia odrzuca artykuły o encjach wymienionych w pytaniu.

**Korekta:** dopasowanie typu odpowiedzi. *Kto* oznacza osobę, *gdzie* miejsce, *ile/kiedy* liczbę. Typ artykułu sprawdzamy po kategoriach lub infoboksie. Przy pytaniach liczbowych wyciągamy liczbę z tekstu zamiast tytułu.
