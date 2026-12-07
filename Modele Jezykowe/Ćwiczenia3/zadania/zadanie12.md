# Zadanie 12

**Reversal Curse** (na liście „Reversal Course”): model nauczony faktu „A jest B” nie umie odpowiedzieć na pytanie w drugą stronę, „B jest A”.

**Przykłady:**
- Model dotrenowano na zdaniu *„Daphne Barrington is the director of »A Journey Through Time«”*. Pytany, kto wyreżyserował ten film, nie odpowiada lepiej niż losowo.
- GPT-4 wie, kto jest matką Toma Cruise'a (ok. 79% poprawnych odpowiedzi), ale na pytanie, kto jest synem Mary Lee Pfeiffer, odpowiada poprawnie tylko w ok. 33%.

**Przyczyna:** model uczy się przewidywać tekst od lewej do prawej, więc utrwala tylko kierunek A → B. Większe modele i parafrazowanie danych tego nie naprawiają.

Jeśli „A jest B” jest podane w prompcie, model odwraca relację bez problemu. Problem dotyczy tylko wiedzy z treningu.
