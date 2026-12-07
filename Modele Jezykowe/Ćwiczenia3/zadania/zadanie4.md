# Zadanie 4

1. Każde słowo ma wektor z word2vec. Na 400 znanych słowach uczymy regresję: wektor słowa → ocena wydźwięku.
2. Nauczonym modelem oceniamy tysiące pozostałych słów.
3. Regresja zwykle daje wyniki zbyt bliskie 0, więc rozciągamy je tak, żeby miały podobny rozkład jak 400 oryginalnych ocen, i przycinamy do `[-4, 4]`.

**Dlaczego regresja, a nie najbliżsi sąsiedzi:** *dobry* i *zły* występują w podobnych kontekstach, więc w word2vec są blisko siebie. Kopiowanie oceny od najbliższego słowa się myli, a regresja może nauczyć się kierunku w przestrzeni, który odpowiada wydźwiękowi.
