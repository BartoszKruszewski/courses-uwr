# Zadanie 7

**NBC (naiwny klasyfikator bayesowski):**
- Z reguły Bayesa: P(c | d) ∝ P(c) · P(d | c).
- „Naiwne” założenie: słowa są niezależne przy danej klasie, więc P(d | c) = Π_w P(w | c).
- Trening to liczenie: P(c) = odsetek dokumentów klasy c, P(w | c) = (liczba w w klasie c + 1) / (liczba słów w klasie c + |V|). „+1” to wygładzanie Laplace'a, żeby nie było zer.
- Predykcja: argmax_c [log P(c) + Σ_w log P(w | c)].

**Dlaczego fine-tuning BERT-a (dostrajanie wstępnie wytrenowanego modelu do naszego zadania) daje lepsze wyniki:**
1. **Kolejność i kontekst.** NBC widzi worek słów, więc „nie jest dobry” ≈ „jest dobry”. BERT rozumie negację, składnię i to, do czego odnosi się opinia.
2. **Wiedza z pretreningu.** NBC zna tylko słowa z (często małego) zbioru treningowego. Słowo widziane tylko w teście nic mu nie mówi. BERT wie z ogromnego korpusu, że *rewelacyjny* ≈ *świetny*, więc lepiej uogólnia przy małej liczbie przykładów.
3. **Brak założenia niezależności.** Słowa w tekście są silnie zależne (*Nowy Jork*). NBC liczy wtedy ten sam dowód kilka razy i daje przesadnie pewne wyniki.
4. **Wieloznaczność i odmiana.** Wektor kontekstowy rozróżnia sensy słowa (*zamek*), a tokenizacja na podsłowa radzi sobie z rzadkimi formami fleksyjnymi.
