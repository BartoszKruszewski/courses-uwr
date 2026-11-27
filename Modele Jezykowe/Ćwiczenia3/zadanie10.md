# Zadanie 10

Wektor tekstu to średnia wektorów w2v jego słów, ważona IDF.

1. **Najbliższe słowo:** słowa najbliższe wektorowi zagadki, z pominięciem słów występujących w zagadce.
2. **Porównanie z definicjami:** wybieramy słowo, którego definicja ma wektor najbliższy wektorowi zagadki.
3. **Nauczone odwzorowanie:** regresja `W` taka, że `W · opis ≈ w2v(słowo)`, uczona na parach definicja–słowo i zagadka–odpowiedź. Odpowiedzią jest najbliższy sąsiad `W · zagadka`.
