# Definire centre de lucru

Centrul de lucru este locul unde se execută comenzile de lucru. Odoo îl folosește pentru costuri, programare, capacitate și eficiență. Operațiile din lista de materiale au nevoie de un centru de lucru.

## Înainte de a începe

- Deschideți **Producție → Configurare → Setări**, bifați **Comenzi de lucru** și salvați.
- Pentru pagina **Echipament**, aplicația **Întreținere** este instalată și integrată cu Producția.

## 1. Deschideți centrele de lucru

- Deschideți **Producție → Configurare → Centre de lucru**.

## 2. Creați un centru de lucru

- Apăsați **Nou(ă)**.

![Lista centrelor de lucru, cu butonul Nou(ă) încadrat](images/cdl_01_lista.png)

## 3. Completați numele și codul

- Completați **Nume centru lucru** și **Cod**.
- Verificați **Program de lucru**, adică orele în care centrul poate lucra.

![Formularul centrului de lucru cu numele, codul și programul de lucru încadrate](images/cdl_02_nume_cod.png)

Opțional, completați **Etichetă** pentru grupare. La **Centre de lucru alternative**, alegeți unde se poate muta lucrul dacă centrul nu este disponibil.

## 4. Setați eficiența, timpii și costul

În pagina **Informații generale**, completați:

- **Eficiența timpului**: procentul care modifică durata operațiilor;
- **Țintă EGE**: ținta de utilizare; de exemplu, 7 ore din 8 înseamnă 87,5%;
- **Timp de pregătire** și **Timp de curățare**;
- **Cost pe ora**: costul **pe centru de lucru** și, dacă este cazul, **pe angajat**.

![Eficiența, ținta EGE, timpii și costul pe oră încadrate](images/cdl_03_capacitate_cost.png)

La **Angajați permiși**, alegeți cine poate lucra aici. Dacă lăsați câmpul gol, pot lucra toți. Costul unui angajat se completează pe fișa angajatului, la **Cost orar**. Câmpul **Cont de cheltuieli** se completează numai cu acordul contabilului.

## 5. Setați capacitățile pe produs

- Deschideți pagina **Capacități produs** și apăsați **Adăugă o linie**.
- Selectați **Produs** și completați **Capacitate**: câte unități se lucrează simultan.
- Completați și **Timp de pregătire** și **Timp de curățare**. Pentru acel produs, Odoo folosește timpii de pe linie, nu pe cei ai centrului.

![Pagina Capacități produs cu o linie pentru produsul fabricat](images/cdl_04_capacitati.png)

## 6. Atribuiți echipamentele

- Deschideți pagina **Echipament** și apăsați **Adăugă o linie**.
- Selectați echipamentele folosite de centru.

![Pagina Echipament cu un echipament atribuit centrului](images/cdl_05_echipament.png)

Coloanele **Tehnician** și **Categorie echipament** vin din fișa echipamentului. **TMIE** (timpul mediu între eșecuri), **MTTR** (timpul mediu de reparare) și **Est. Următorul eșec** se calculează din istoricul de întreținere.

- Salvați centrul de lucru.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Nu vedeți pagina **Echipament**. | Funcția apare numai dacă este instalată integrarea cu întreținerea. |
| Un produs se lucrează mai multe bucăți odată. | Completați capacitatea pe produs; Odoo calculează durata pe cicluri. |
| Vreți să vedeți gradul de utilizare. | Apăsați butoanele **EGE**, **Încărcare** sau **Performanță** de pe formular. |

**Proces:** PD003
