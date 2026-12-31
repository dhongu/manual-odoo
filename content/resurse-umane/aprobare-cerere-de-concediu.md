# Aprobare cerere de concediu

Aprobatorul și responsabilul de concedii aprobă sau refuză cererile angajaților.

## Înainte de a începe

Tipul de concediu stabilește cine aprobă (articolul [Configurare tipuri de concediu](configurare-tipuri-de-concediu.md)):

- **Aprobatorul angajatului** aprobă cererile angajaților care îl au în fișă.
- **Responsabilul de concedii** aprobă cererile tuturor angajaților.

Aprobatorul și responsabilul de Resurse Umane se completează în fișa angajatului:

- Deschideți fișa și pagina **Setări**.
- În secțiunea **Aprobatori**, completați **Concediu** și **Responsabil HR**.

![Secțiunea Aprobatori din fișa angajatului, cu Responsabil HR și Concediu](images/apr_01_aprobatori.png)

Odoo dă utilizatorului din câmpul **Concediu** dreptul de a aproba cereri.

## 1. Deschideți cererile în așteptare

- Deschideți **Concediu → Management → Concediu**.

Odoo aplică filtrul **În așteptarea mea** și arată cererile care așteaptă decizia dumneavoastră.

![Cererea în așteptare, cu butoanele Aprobă și Refuzați](images/apr_02_lista.png)

## 2. Dați prima aprobare

- Apăsați **Aprobă** în listă sau deschideți cererea și verificați perioada și descrierea.
- Dacă sunteți de acord, apăsați **Aprobă**. Dacă nu, apăsați **Refuzați**.

![Formularul cererii, cu butoanele Aprobă și Refuzați](images/apr_03_formular.png)

La tipurile cu două etape, de exemplu **Concediu Plătit**, cererea trece în starea **A doua aprobare**.

Dacă sunteți și aprobator, și responsabil de concedii, o singură apăsare poate aproba cererea complet.

## 3. Validați cererea

Responsabilul de concedii face acest pas.

- Deschideți **Concediu → Management → Concediu**.
- Apăsați **Validează** pe rândul cererii.

![Cererea în starea A doua aprobare, cu butonul Validează](images/apr_04_a_doua.png)

Puteți valida și din formular.

![Formularul cererii în starea A doua aprobare](images/apr_05_validare.png)

## 4. Verificați rezultatul

Cererea trece în starea **Aprobat(a)**. Odoo adaugă în istoricul cererii un mesaj de acceptare.

![Cererea aprobată, cu mesajul de acceptare în istoric](images/apr_06_aprobat.png)

## Alocați zile la mai mulți angajați

Aveți nevoie de dreptul de responsabil de concedii.

- Deschideți **Concediu → Management → Alocări**.
- Apăsați **Alocare de grup nouă**.
- Selectați angajații. Un câmp gol înseamnă toți angajații.
- Selectați **Tip Concediu**, perioada de valabilitate și numărul de zile la **Alocare**.
- Apăsați **Alocați timp liber**.

![Fereastra Alocare de grup nouă, cu tipul de concediu și 20 de zile](images/apr_07_alocare_grup.png)

Pentru o cerere de concediu pentru mai mulți angajați, folosiți **Timp liber de grup nou** din lista de concedii.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Nu vedeți cererea în listă | Ștergeți filtrul **În așteptarea mea** și verificați aprobatorul din fișa angajatului. |
| Nu vedeți butonul de aprobare | Nu aveți dreptul pentru această etapă. Cereți aprobarea persoanei potrivite. |
| Vreți un raport | Deschideți meniul **Concediu → Raportare**. |

Vedeți și articolul [Cerere de concediu](cerere-de-concediu.md).

**Proces:** RU005
