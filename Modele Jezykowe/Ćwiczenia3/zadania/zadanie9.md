# Zadanie 9

1. **Nowe recenzje:** w prompcie dajemy kilka recenzji z oceną X, a Papuga pisze kolejną. Dostaje ona ocenę X.
2. **Dokończenie:** dajemy Papudze początek prawdziwej recenzji, a ona pisze resztę. Ocena zostaje ta sama.
3. **Podmiana słów:** neutralne słowo zamieniamy na podobne (np. z word2vec). Spośród kandydatów Papuga wybiera ten, z którym całe zdanie jest najbardziej naturalne (najbardziej prawdopodobne).

Na koniec odrzucamy przykłady, którym klasyfikator nauczony na oryginalnych danych daje inną ocenę.
