**Tytuł**: Analiza stylu autorów z użyciem lekkich modeli NLP

**Opis**: Projekt polega na porównaniu stylu i jakości pisania znanych autorów książek przy użyciu kilku lekkich modeli językowych. Zamiast jednej oceny „kto jest lepszy”, mierzymy różne cechy ich warsztatu (oryginalność, spójność, bogactwo języka) i łączymy je z prostymi statystykami tekstu, aby porównanie było sprawiedliwe.


**Plan realizacji**:

1. Przygotowanie danych: Pobranie i oczyszczenie tekstów z Project Gutenberg oraz wylosowanie próbek (fragmentów po kilka zdań) dla każdego z nich.
2. Ocena oryginalności i rytmu (GPT): Zmierzenie, na ile zaskakujący jest dobór słów autora (Perplexity) i jak dynamicznie zmienia on strukturę zdań (Burstiness).
3. Analiza spójności i tempa akcji (BERT): Sprawdzenie za pomocą wektorów zdań, jak płynnie autor przechodzi z myśli w myśl i czy nie „stoi w miejscu”.
4. Badanie bogactwa i plastyczności słownictwa (Word2Vec): Ocena szerokości tematycznej słownika autora oraz tego, czy pisze bardziej abstrakcyjnie, czy obrazowo.
5. Wyrównanie wynikami statystycznymi: Dodanie lekkich miar językowych (różnorodność słów MTLD, rzadkość wyrazów, proporcje części mowy i długość zdań), aby wyeliminować przekłamania wynikające z archaizmów.
6. Ranking i wizualizacja wyników porównania

Powodzenie projektu w dużej mierze zależy od wydajności implementacji. Można to balansować dobierając odpowiednią ilość danych, wielkość modeli jak i ostateczne metryki.
