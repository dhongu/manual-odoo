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
- Deschideți pagina **Subsarcini** (1).
- Apăsați **Adăugă o linie** (2).
- Completați **Titlu** și, dacă doriți, **Alocați**.
- Repetați pentru fiecare subsarcină, apoi salvați.

![Pagina Subsarcini a sarcinii Montare rafturi, cu două subsarcini și butonul de adăugare a unei linii](images/sub_01_pagina_subsarcini.png)

Subsarcina preia proiectul și etichetele sarcinii părinte. Verificați persoana alocată.

## 2. Urmăriți subsarcinile din sarcina părinte

- Pentru orele planificate, apăsați pictograma coloanelor (1) și bifați **Timp Alocat**.
- Folosiți butonul **Sub-sarcini** (2) pentru lista lor. El arată câte sunt închise din total.
- Lângă **Timp Alocat** (3), Odoo arată câte ore din total sunt planificate pe subsarcini.

O subsarcină este închisă când starea ei este **Efectuat** sau **Anulat**.

![Sarcina părinte cu butonul Sub-sarcini, orele planificate pe subsarcini și coloana Timp Alocat](images/sub_02_lista_subsarcini.png)

Aveți grijă ca orele subsarcinilor să nu depășească orele sarcinii părinte.

## 3. Deschideți o subsarcină

- Pe linia subsarcinii, apăsați **Afișare**.
- Completați termenul, timpul și descrierea, ca la orice sarcină.
- Reveniți cu linkul sarcinii părinte (1) sau cu butonul **Sarcină părinte** (2).

![Formularul subsarcinii Fixare pe perete, cu linkul și butonul către sarcina părinte](images/sub_03_subsarcina.png)

## 4. Verificați timpul consumat

- Deschideți sarcina părinte, pagina **Fișe de pontaj**.
- În subsol, citiți timpul consumat pe sarcină, timpul de pe subsarcini și **Timp total consumat**.

![Subsolul paginii Fișe de pontaj cu timpul consumat, timpul de pe subsarcini, totalul și timpul rămas](images/sub_04_pontaj_parinte.png)

:::{important}
Linia **Timp alocat subsarcinilor** din subsol arată timpul consumat pe subsarcini, deși eticheta spune „alocat”. Pentru orele planificate folosiți textul de lângă **Timp Alocat**.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Nu vedeți subsarcinile închise | Apăsați linkul de afișare a sarcinilor închise de sub listă. |
| Subsarcina ține de alt proiect | Deschideți subsarcina și schimbați **Proiect**. |

Documentația Odoo: [Subsarcini](https://www.odoo.com/documentation/20.0/ro/applications/services/project/tasks/sub-tasks.html).

**Proces:** PT004
