# Zadanie 5

**DeepWalk:**
1. Z każdego węzła robimy kilka losowych spacerów: w każdym kroku przechodzimy do losowego sąsiada.
2. Spacer traktujemy jak zdanie, a węzły jak słowa.
3. Na tych „zdaniach” uczymy zwykłego word2vec.

Węzły blisko siebie w grafie często występują w tych samych spacerach, więc dostają podobne wektory. Dla Netflixa graf to użytkownicy i filmy, z krawędzią, gdy użytkownik obejrzał film.
