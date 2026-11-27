# Zadanie 5

**DeepWalk:**
1. Z każdego węzła puszczamy kilka losowych spacerów. Krok idzie z prawdopodobieństwem proporcjonalnym do wagi krawędzi.
2. Spacer to „zdanie”, a ID węzła to „słowo”.
3. Na tych zdaniach uczymy word2vec (skip-gram).

Węzły bliskie w grafie mają podobne konteksty, więc i podobne wektory.
