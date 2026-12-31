# Gestionare operații producție

Operațiile sunt pașii de lucru dintr-o listă de materiale. Fiecare operație are un centru de lucru și o durată. La confirmarea comenzii de producție, operațiile devin comenzi de lucru.

## Înainte de a începe

- Deschideți **Producție → Configurare → Setări**, bifați **Comenzi de lucru** și salvați.
- Centrele de lucru există (vedeți [Definire centre de lucru](definire-centre-de-lucru.md)).
- Lista de materiale există (vedeți [Gestionare liste de materiale](gestionare-liste-de-materiale.md)).

## 1. Deschideți lista de materiale

- Deschideți **Producție → Produse → Liste de materiale**.
- Deschideți lista produsului.

## 2. Adăugați o operație

- Deschideți pagina **Operații**.
- Apăsați **Adaugă Operațiune**. Dacă există deja operații, apăsați **Adăugă o linie**.

![Pagina Operații a listei de materiale, cu butonul Adaugă Operațiune](images/ope_01_pagina_operatii.png)

## 3. Completați detaliile operației

- Completați numele operației.
- Selectați **Centru de lucru**.
- La **Cost bazat pe**, alegeți **Timp actual** (timpul înregistrat) sau **Timp teoretic** (timpul estimat).
- La **Durată calculată**, alegeți **Fix** și completați **Durată implicită**.

![Formularul operației cu nume, centru de lucru, cost și durată](images/ope_02_detalii_operatie.png)

Câmpul **Durată Totală** adaugă timpii de pregătire și curățare din centrul de lucru. Cu **Calculat**, Odoo estimează durata din ultimele comenzi de lucru terminate.

Câmpul **Aplicați pe variante** apare cu **Variante** activate. Dacă îl lăsați gol, operația se aplică tuturor variantelor.

## 4. Adăugați instrucțiuni

- În pagina **Instrucțiuni**, apăsați **Adăugă o linie**.
- Completați titlul și **Tip**, de exemplu **Instrucțiuni**.
- Scrieți textul în pagina **Instrucțiuni** sau adăugați un fișier în pagina **Atașament**.
- Apăsați **Salvează & Închide**.

![Fereastra instrucțiunii, cu titlu, tip, text și butonul Salvează & Închide](images/ope_03_instructiuni.png)

Operatorul vede instrucțiunile când lucrează la comanda de lucru (vedeți [Gestionare comenzi de lucru](gestionare-comenzi-de-lucru.md)).

## 5. Stabiliți ordinea operațiilor

- Salvați operația și reveniți la lista de materiale.
- Trageți operațiile de mânerul din stânga, în ordinea reală de execuție.

![Operațiile listei, în ordine, cu mânerul de tragere](images/ope_04_ordine.png)

Toate operațiile se văd și în **Producție → Configurare → Operații**.

![Lista de operații cu lista de materiale, centrul de lucru și durata](images/ope_05_lista_operatii.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| O operație poate începe doar după alta. | În pagina **Diverse** a listei de materiale, bifați **Dependențe personalizate între operații**. Apoi completați operațiile care o blochează. |
| Aveți operații identice în altă listă. | Apăsați **Copiază operațiile existente**. |

**Proces:** PD002
