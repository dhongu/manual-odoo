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
- Apăsați **Adăugă o linie**.

![Pagina Operații a listei de materiale, cu pagina și butonul Adăugă o linie încadrate](images/ope_01_pagina_operatii.png)

## 3. Completați detaliile operației

- Completați numele operației.
- Selectați **Centru de lucru**.
- La **Durată calculată**, selectați **Fix** și completați **Durată implicită**, în minute.
- La **Cost bazat pe**, selectați **Timp efectiv** (timpul înregistrat) sau **Timp teoretic** (timpul estimat).

![Formularul operației cu centrul de lucru, modul de calcul și durata încadrate](images/ope_02_detalii_operatie.png)

Câmpul **Durată Totală** adaugă timpii de pregătire și curățare din centrul de lucru. Cu **Calculat**, Odoo estimează durata din ultimele comenzi de lucru terminate.

Câmpul **Aplicați pe variante** apare cu **Variante** activate. Dacă îl lăsați gol, operația se aplică tuturor variantelor.

## 4. Adăugați instrucțiuni

Instrucțiunile apar pe operație numai dacă aveți funcția de calitate din aplicația de producție.

- În pagina **Instrucțiuni** a operației, apăsați **Adăugă o linie**.
- Completați **Titlu** și selectați **Tip**, de exemplu **Instrucțiuni**.
- Scrieți textul în pagina **Instrucțiuni** sau adăugați un document în pagina **Worksheet**.
- Apăsați **Salvează & Închide**.

![Fereastra instrucțiunii, cu titlul, tipul, textul și butonul Salvează & Închide încadrate](images/ope_03_instructiuni.png)

Operatorul vede instrucțiunile când lucrează la comanda de lucru (vedeți [Gestionare comenzi de lucru](gestionare-comenzi-de-lucru.md)).

## 5. Stabiliți ordinea operațiilor

- Salvați operația și reveniți la lista de materiale.
- Trageți operațiile de mânerul din stânga, în ordinea reală de execuție.

![Operațiile listei, în ordine, cu mânerul de tragere încadrat](images/ope_04_ordine.png)

Toate operațiile se văd și în **Producție → Configurare → Operații**.

![Lista de operații cu lista de materiale, centrul de lucru și durata](images/ope_05_lista_operatii.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| O operație poate începe doar după alta. | În setările producției, bifați **Dependențe comandă de lucru**. Pe pagina **Diverse** a listei, bifați **Dependențe de operație**. Apoi completați pe operație ce o blochează. |
| Aveți operații identice în altă listă. | Apăsați **Copiază operațiile existente**. |

**Proces:** PD002
