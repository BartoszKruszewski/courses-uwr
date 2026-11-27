# Zadanie 11

Wypowiedź dla słowa `X` budujemy z:
1. **Form z pliku lematów:** `kot, kota, kotu, kotem, koty…`. Uśrednia to znaczenie po formach.
2. **Krótkich zdań z korpusu** z `X`, wybieranych według typowych kolokacji (wysokie PMI). Wektory `[CLS]` z kilku zdań uśredniamy.

Od wszystkich wektorów odejmujemy średnią, żeby usunąć wspólną składową.

*Implementacja i wynik ABX: nie wykonane.*
