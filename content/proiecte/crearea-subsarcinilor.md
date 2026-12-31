# Crearea subsarcinilor

O subsarcină este o parte dintr-o sarcină mai mare, cu responsabil, stare și timp propriu. Sarcina mare se numește **sarcină părinte**.

Folosiți subsarcini când:

- lucrarea este prea mare pentru o singură sarcină;
- există pași care se fac într-o ordine clară;
- unele părți țin de alte persoane sau de alt proiect.

## Înainte de a începe

- Sarcina părinte există. Vedeți articolul [Crearea și configurarea unei sarcini](crearea-si-configurarea-unei-sarcini.md).

În exemplu, sarcina „Montare rafturi” are subsarcinile „Asamblare rafturi” și „Fixare pe perete”.

## 1. Adăugați subsarcinile

- Deschideți proiectul și apăsați pe sarcina părinte.
- Deschideți pagina **Subsarcini**.
- Apăsați **Adăugă o linie**.
- Completați **Titlu** și verificați **Alocați**.
- Repetați pentru fiecare subsarcină, apoi salvați.

![Pagina Subsarcini a sarcinii Montare rafturi, cu două subsarcini și butonul de adăugare a unei linii](images/sub_01_pagina_subsarcini.png)

Subsarcina preia proiectul, etichetele și persoana alocată din sarcina părinte.

## 2. Urmăriți subsarcinile din sarcina părinte

- Pentru orele planificate, apăsați pictograma coloanelor și bifați **Timp Alocat**.
- Folosiți butonul **Sub-sarcini** pentru lista lor. El arată câte sunt închise din total.
- Lângă **Timp Alocat**, Odoo arată câte ore din total sunt planificate pe subsarcini.

O subsarcină este închisă când starea ei este **Efectuat** sau **Anulat**.

![Sarcina părinte cu butonul Sub-sarcini, orele planificate pe subsarcini și pictograma coloanelor](images/sub_02_lista_subsarcini.png)

Aveți grijă ca orele subsarcinilor să nu depășească orele sarcinii părinte.

## 3. Deschideți o subsarcină

- Pe linia subsarcinii, apăsați **Afișare**.
- Completați termenul, timpul și descrierea, ca la orice sarcină.
- Reveniți cu linkul sarcinii părinte sau cu butonul **Sarcină părinte**.

![Formularul subsarcinii Fixare pe perete, cu linkul și butonul către sarcina părinte](images/sub_03_subsarcina.png)

## 4. Verificați timpul consumat

- Deschideți sarcina părinte, pagina **Fișe de pontaj**.
- În subsol, citiți **Timp consumat**, **Timp consumat pe sub-sarcini** și **Timp total consumat**.

![Subsolul paginii Fișe de pontaj cu timpul consumat, timpul de pe subsarcini, totalul și timpul rămas](images/sub_04_pontaj_parinte.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Vreți să ascundeți subsarcinile închise | Apăsați **Ascunde sarcinile închise** sub listă. |
| Subsarcina ține de alt proiect | Deschideți subsarcina și schimbați **Proiect**. |

Documentația Odoo: [Subsarcini](https://www.odoo.com/documentation/19.0/ro/applications/services/project/tasks/sub-tasks.html).

**Proces:** PT004
