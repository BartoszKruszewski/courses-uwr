# Zadanie 4

1. **Regresja** `w2v(słowo) → ocena` na 400 przykładach: ridge albo SVR, z regularyzacją dobraną walidacją krzyżową.
2. **Label propagation** na grafie kNN w2v jako drugi model. Ensemble obu.
3. **Self-training:** dokładamy pewne predykcje do treningu i uczymy ponownie.
4. **Kalibracja:** regresja ściska wyniki ku 0, więc rozciągamy je do rozkładu ocen (regresja izotoniczna) i przycinamy do `[-4, 4]`.

**Uwaga:** antonimy są w w2v blisko siebie, więc regresja (kierunek wydźwięku) działa lepiej niż czysty kNN.
