# Zadanie 11

**Problem:** dla samego słowa (`[CLS] kot [SEP]`) wektor `[CLS]` (pierwszy token, opisuje całe wejście) ma mało informacji: brak kontekstu, a rzadkie słowa są pocięte na kawałki.

**Metoda:** zamiast samego słowa `X` dajemy HerBERTowi krótką wypowiedź o `X` i bierzemy jej `[CLS]`:
1. **Formy słowa** (z pliku lematów): `kot, kota, kotu, kotem, koty`.
2. **Słowo i typowi sąsiedzi** (z korpusu, wybrani po PMI, żeby pominąć *być*, *mieć*): `kot: mruczeć, mysz, sierść`. Sąsiedzi mówią, o które znaczenie chodzi.
3. **Kilka zdań z korpusu z `X`**, `[CLS]` z każdego uśredniamy.

Od wszystkich wektorów odejmujemy ich średnią, bo wektory BERT-a mają wspólną dużą składową i bez tego wszystkie wyglądają podobnie.
