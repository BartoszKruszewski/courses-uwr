# Zadanie 7

**NBC:** wybiera klasę c, która najlepiej „pasuje” do słów tekstu d:

klasa = argmax_c [ log P(c) + Σ_w log P(w | c) ]

- „Naiwne” założenie: słowa są niezależne, a kolejność się nie liczy (worek słów).
- Trening to liczenie: P(c) = odsetek dokumentów klasy c, P(w | c) = (liczba w w klasie c + 1) / (liczba słów w klasie c + |V|). „+1” chroni przed zerem dla słów niewidzianych w danej klasie.
- Przykład: *świetny* jest częste w recenzjach pozytywnych, więc podbija klasę *pozytywna*.

**Dlaczego dostrojony BERT jest lepszy:**
1. **Kontekst i kolejność.** Dla NBC „nie jest dobry” ≈ „jest dobry”. BERT rozumie negację.
2. **Wiedza z pretreningu.** NBC zna tylko słowa z treningu. BERT wie, że *rewelacyjny* ≈ *świetny*, więc działa dobrze nawet na małych danych.
3. **Brak założenia niezależności.** W „Nowy Jork” NBC liczy ten sam dowód dwa razy, przez co jest przesadnie pewny.
4. **Wieloznaczność.** *Zamek* (budowla) i *zamek* (w kurtce) to dla NBC to samo słowo, a BERT daje im różne wektory zależnie od kontekstu.
