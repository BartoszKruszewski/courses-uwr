# Zadanie 1

**Znaczenia (lematy, czyli formy podstawowe):**
1. **tonąć**: *statek tonie*
2. **ton**: *mówić w ostrym tonie*
3. **tona**: *po tonie węgla*
4. **toń** (głębia wody, lm.): *morskie tonie*

**Zdanie:**
> Barka wioząca po **tonie** (tona) węgla **tonie** (tonąć) w ciemne **tonie** (toń) jeziora, a kapitan woła o pomoc w rozpaczliwym **tonie** (ton).

**Test czatbotów** (prompt: wypisz wystąpienia „tonie” i podaj ich znaczenia):

| Czatbot | Wynik | Błędy |
|---|---|---|
| Claude Sonnet | 4/4 | „ciemne tonie” uznał za błąd, bo nie zna liczby mnogiej od *toń*. Najpierw znalazł 3 wystąpienia, potem 4. |
| Claude Haiku | 4/4 | Znaczenia dobre, ale uzasadnienie częściowo bez sensu („w ciemne toń”, „rymuje się”). |

Oba modele sobie radzą. Najtrudniejsze jest *tonie* jako liczba mnoga od **toń**.
