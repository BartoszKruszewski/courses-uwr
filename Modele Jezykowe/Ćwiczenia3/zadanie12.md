# Zadanie 12

**Reversal Curse:** model wytrenowany na „A jest B” nie potrafi odpowiedzieć na „B jest A”.

**Przykłady:**
- Fine-tuning na *„Daphne Barrington is the director of »A Journey Through Time«”*. Na pytanie, kto wyreżyserował ten film, model odpowiada na poziomie losowym.
- GPT-4: matkę Toma Cruise'a zna w ok. 79% przypadków, a syna Mary Lee Pfeiffer tylko w ok. 33%.

**Przyczyna:** trening autoregresyjny wzmacnia tylko kierunek A→B. Efekt nie znika przy większych modelach ani przy augmentacji.
