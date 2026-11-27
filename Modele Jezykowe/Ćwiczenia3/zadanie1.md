# Zadanie 1

**Lematy:**
1. **tonąć**: *statek tonie*
2. **ton**: *w ostrym tonie*
3. **tona**: *po tonie węgla*
4. **toń** (lm.): *morskie tonie*

**Zdanie:**
> Barka wioząca po **tonie** (tona) węgla **tonie** (tonąć) w ciemne **tonie** (toń) jeziora, a kapitan woła o pomoc w rozpaczliwym **tonie** (ton).

**Test czatbotów** (prompt: wypisz wystąpienia „tonie”, podaj lemat, formę i znaczenie):

| Czatbot | Lematy | Błędy |
|---|---|---|
| Claude Sonnet | 4/4 | „ciemne tonie” uznał za błąd gramatyczny i czytał jako liczbę pojedynczą, bo nie zna lm. od *toń*. Najpierw podał 3 wystąpienia, potem 4. |
| Claude Haiku | 4/4 | Forma *toń* poprawna (lm., biernik). Uzasadnienie częściowo bełkotliwe: „w ciemne toń”, „rymuje się”. |

Oba modele rozpoznają znaczenia. Najtrudniejsza okazuje się rzadka liczba mnoga *tonie* od **toń**.
