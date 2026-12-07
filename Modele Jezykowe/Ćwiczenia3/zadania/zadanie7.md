# Zadanie 7

**Zadanie PolEval:** dostajemy pytania quizowe (jak w „Jednym z dziesięciu”), np. *„Kto napisał Pana Tadeusza?”*, i trzeba podać krótką odpowiedź: *Adam Mickiewicz*.

**Baseline krok po kroku:**
1. Całe pytanie wpisujemy w wyszukiwarkę Wikipedii.
2. Przeglądamy wyniki od góry. Pomijamy artykuły, których tytuł zawiera słowo z pytania (także w innej formie, np. *Tadeusz* i *Tadeusza*).
3. Tytuł pierwszego niepominiętego artykułu to odpowiedź.
4. Jeśli wyszukiwarka nic nie zwróciła (za długie zapytanie), usuwamy pierwsze słowo pytania i wracamy do kroku 1.

**Przykład:** *„Kto napisał Pana Tadeusza?”*
- Wyniki: *Pan Tadeusz*, *Adam Mickiewicz*, …
- *Pan Tadeusz* pomijamy, bo powtarza słowa z pytania.
- Odpowiedź: **Adam Mickiewicz**.

**Dlaczego to działa:**
- Odpowiedzią na pytanie quizowe jest zwykle osoba, miejsce albo rzecz, która ma własny artykuł w Wikipedii.
- Artykuł o odpowiedzi zawiera słowa z pytania (w artykule o Mickiewiczu często pada *Pan Tadeusz*), więc wyszukiwarka zwraca go wysoko.
- Najwyżej zwykle jest jednak artykuł o rzeczy, o którą pytamy (*Pan Tadeusz*). To nie jest odpowiedź, dlatego odrzucamy tytuły powtarzające słowa z pytania.

**Słabość:** baseline zawsze zwraca jakiś tytuł, nawet gdy nie pasuje do pytania. Na *„Kto…?”* może zwrócić miasto, na *„W którym roku…?”* tytuł zamiast liczby, a na *„Czy…?”* nigdy nie odpowie *tak* ani *nie*.

**Korekta:** najpierw ustalamy z pytania, jakiego typu ma być odpowiedź, i bierzemy pierwszy wynik tego typu.
- *Kto* → osoba, *gdzie* → miejsce. Typ artykułu sprawdzamy po jego kategoriach w Wikipedii (np. *Polscy poeci* to osoba, *Miasta we Francji* to miejsce). Wyniki złego typu pomijamy.
- *Ile / kiedy / w którym roku* → liczba. Zamiast tytułu wyciągamy liczbę z tekstu najlepszego artykułu.
- *Czy…?* → odpowiadamy *tak* lub *nie*, a nie tytułem.
