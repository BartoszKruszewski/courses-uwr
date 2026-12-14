# Zadanie 3

BERT umie zgadnąć słowo ukryte pod `[MASK]`, jeśli zna resztę zdania. Generujemy więc tekst, odsłaniając maski po jednej:

Start: `n` masek, np. `[MASK] [MASK] [MASK] [MASK] [MASK]`.
Dopóki są maski:
- przepuść ciąg przez BERT-a,
- wybierz jedną zamaskowaną pozycję (tę na której model jest najbardziej pewny),
- wylosuj tam token z rozkładu, który daje BERT.

Przykład: `[M] [M] [M]` → `[M] ma [M]` → `Ala ma [M]` → `Ala ma kota`.
