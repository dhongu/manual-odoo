# Creare fișă angajat: CV, competențe și certificări

Pe fișa angajatului înregistrați experiența, competențele și certificările lui.

## Înainte de a începe

Fișa angajatului este salvată. Vedeți articolul [Creare fișă angajat](creare-fisa-angajat.md).

## 1. Adăugați o linie în CV

- Deschideți fișa angajatului și pagina **Fila CV**.
- Apăsați **Creează linii în CV**.
- Selectați tipul: **Altă experiență**, **Educație** sau **Instructaj**.
- Completați **Titlu**.
- Completați perioada în câmpul **Durată**. La **Instructaj**, completați **Dată**, numărul de ore și, opțional, **URL extern**.
- Dacă aveți dovada, încărcați fișierul în câmpul **Certificat**.
- Completați descrierea, apoi apăsați **Salvează & Închide**.

![Fereastra Linie nouă în CV, cu tipul Instructaj și titlul cursului](images/ang_05_linie_cv.png)

La salvarea fișei, Odoo adaugă singur în CV funcția curentă de la firma dumneavoastră. Pentru încă o linie, apăsați **ADAUGĂ**.

## 2. Adăugați o competență

- În zona **Competențe și certificări**, apăsați **Alegeți o competență din listă**.
- Selectați **Categorie**, **Aptitudine** și **Nivel Aptitudine**.
- Apăsați **Salvează & Închide**.

![Fereastra de competențe, cu categoria Limbi, Engleză și nivelul A1](images/ang_06_competenta.png)

Odoo afișează competența cu nivelul și procentul ei. **Cronologie** arată evoluția competențelor. Pentru încă o competență, apăsați **ADAUGĂ** lângă categorie.

![Pagina Fila CV cu experiența, cursul și competența Engleză](images/ang_07_cv.png)

## 3. Definiți un tip de certificare

Odoo are deja categoriile **Limbi** și **Competențe soft**. Pentru certificări, creați un tip nou. Aveți nevoie de dreptul **Administrator** în **Angajați**.

- Deschideți **Angajați → Configurare → Tipurile Aptitudinii** și apăsați **Nou(ă)**.
- Completați **Tipul Aptitudinii** și selectați **Culoare**.
- Activați comutatorul **Certificare**.
- La **Aptitudini**, apăsați **Adăugă o linie** și completați numele.
- La **Nivele**, adăugați fiecare nivel cu numele și procentul, de la 0 la 100.
- Dacă doriți, activați **Nivel implicit** pe un singur nivel.
- Salvați.

![Tipul Certificări marketing, cu comutatorul Certificare activ](images/ang_08_tip_certificare.png)

## 4. Înregistrați certificarea

- Deschideți fișa angajatului și pagina **Certificări**.
- Apăsați **Adăugă o linie**.
- Selectați **Aptitudine** și completați **Dată validare**.
- Dacă certificarea expiră, completați **Către**.
- Încărcați dovada în **Certificat** și apăsați **Salvează & Închide**.

![Fereastra Creează Certificare, cu aptitudinea și data validării](images/ang_09_certificare.png)

![Pagina Certificări a fișei, cu o certificare fără dată de sfârșit](images/ang_10_pagina_certificari.png)

## 5. Vedeți certificările tuturor angajaților

- Deschideți **Angajați → Instruire → Certificări**.

Odoo afișează angajatul, certificarea și perioada de valabilitate. Cu **Nou(ă)** puteți înregistra o certificare direct din această listă.

![Lista Certificări, cu certificarea lui Radu Ionescu](images/ang_11_lista_certificari.png)

## Cazuri speciale

| Situația | Ce se întâmplă sau ce faceți |
|---|---|
| Lipsește pagina **Certificări** | Definiți întâi un tip cu **Certificare** activ (pasul 3). |
| Lipsește competența din listă | Un ofițer de resurse umane o adaugă în **Tipurile Aptitudinii**. |

**Proces:** RU002
