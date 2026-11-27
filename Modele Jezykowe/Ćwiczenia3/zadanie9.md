# Zadanie 9

1. **Generowanie few-shot:** prompt to kilka recenzji z oceną X, a Papuga pisze nową recenzję z oceną X.
2. **Dokończenie:** Papuga dokańcza początek prawdziwej recenzji. Etykieta zostaje ta sama.
3. **Podmiana słów:** neutralne słowa zastępujemy słowami prawdopodobnymi według Papugi w danym kontekście. Powstaje parafraza.

We wszystkich wariantach odrzucamy przykłady, którym klasyfikator przypisuje inną etykietę.
