# Aprobare cerere de concediu

Aprobatorul și responsabilul de concedii aprobă sau refuză cererile angajaților.

## Înainte de a începe

Tipul de concediu stabilește cine aprobă (articolul [Configurare tipuri de concediu](configurare-tipuri-de-concediu.md)):

- **Aprobatorul angajatului** aprobă cererile angajaților care îl au în fișă.
- **Responsabilul de concedii** aprobă cererile tuturor angajaților.

Aprobatorul și responsabilul de Resurse Umane se completează în fișa angajatului:

- Deschideți fișa și pagina **Setări**.
- În secțiunea **Aprobatori**, completați **Concediu** și **Responsabil HR**.

![Secțiunea Aprobatori din fișa angajatului, cu Responsabil HR și Concediu](images/apr_aprobatori.png)

Odoo dă utilizatorului din câmpul **Concediu** dreptul de a aproba cereri.

## 1. Deschideți cererile în așteptare

- Deschideți **Concediu → Management → Concediu**.

Odoo aplică filtrul **În așteptarea mea** și arată cererile care așteaptă decizia dumneavoastră.

![Lista cererilor în așteptare, cu butoanele Aprobă și Refuzați pe rând](images/apr_lista.png)

## 2. Dați prima aprobare

- Apăsați **Aprobă** pe rând sau deschideți cererea și verificați perioada și descrierea.
- Dacă sunteți de acord, apăsați **Aprobă**. Dacă nu, apăsați **Refuzați**.
- Unele concedii sunt un drept al angajatului, de exemplu cel de îngrijitor. Înainte de refuz, consultați responsabilul de Resurse Umane.

![Formularul cererii cu butoanele Aprobă și Refuzați](images/apr_formular.png)

Butonul **Aprobă** apare la tipurile cu două etape, de exemplu concediul de odihnă din instalarea standard. Cererea trece în starea **A doua aprobare**.

## 3. Validați cererea

Responsabilul de concedii face acest pas.

- Deschideți **Concediu → Management → Concediu**.
- Apăsați **Validează** pe rândul cererii.

![Lista cererilor în starea A doua aprobare, cu butonul Validează](images/apr_a_doua.png)

Puteți valida și din formular. Acolo aveți și butonul **Înapoi la aprobare**.

![Formularul cererii în starea A doua aprobare](images/apr_validare.png)

La tipurile cu o singură etapă, apăsați direct **Validează**.

## 4. Verificați rezultatul

Cererea trece în starea **Aprobat(a)**. Odoo adaugă în istoricul cererii un mesaj pentru angajat, cu acceptarea.

![Cererea aprobată, cu mesajul de acceptare în istoric](images/apr_aprobat.png)

## Alocați zile la mai mulți angajați

Aveți nevoie de dreptul de responsabil de concedii.

- Deschideți **Concediu → Management → Alocări**.
- Apăsați **Alocare de grup nouă**.
- Selectați angajații. Un câmp gol înseamnă toți angajații.
- Completați perioada de valabilitate, **Tip timp** și numărul de zile la **Alocare**.
- Apăsați **Alocați timp liber**.

![Fereastra Alocare de grup nouă cu angajatul, tipul de concediu și 20 de zile](images/apr_alocare_grup.png)

Pentru o cerere de concediu pentru mai mulți angajați, folosiți **Timp liber de grup nou** din lista de concedii.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Nu vedeți cererea în listă | Ștergeți filtrul **În așteptarea mea** și verificați aprobatorul din fișa angajatului. |
| Mesajul începe cu **Nu puteți aproba acest concediu** | Nu aveți dreptul pentru această etapă. Cereți aprobarea persoanei potrivite. |
| Vreți un raport | Deschideți **Concediu → Raportare**: **după Angajat**, **după Tip** sau **Sold**. **Sold** apare doar la administrator. |

Vedeți și articolul [Cerere de concediu](cerere-de-concediu.md).

**Proces:** RU005
