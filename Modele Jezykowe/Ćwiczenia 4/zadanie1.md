# Zadanie 1

**Raczej niewiele lepiej.** Word2vec uczy się z kontekstu, czyli słów stojących obok. Gdy zdania są wymieszane, ale każde zdanie jest w jednym języku, to polskie słowa i tak sąsiadują tylko z polskimi, a angielskie tylko z angielskimi. Powstają dwie prawie rozłączne „chmury” wektorów w jednej przestrzeni. *kobieta* i *woman* nie mają wspólnych sąsiadów, więc nic nie zmusza ich wektorów do zbliżenia się.

**Mała szansa jednak jest**, bo istnieją **wspólne tokeny** zapisywane tak samo w obu językach: nazwy własne (*Warszawa*, *Obama*), liczby, skróty, URL-e, słowa międzynarodowe (*internet*, *film*). Działają jak „kotwice”, które trochę wyrównują obie chmury. Efekt jest jednak słaby.

**Kiedy byłoby wyraźnie lepiej:** gdy języki mieszają się *wewnątrz* zdań (code-switching, np. „idę na *meeting* z szefem”). Wtedy słowa z obu języków mają wspólne konteksty i ich wektory się zbliżają. Taki korpus można zbudować sztucznie (zob. zad. 2).
