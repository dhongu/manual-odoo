# Creare și gestionare website

Construiți paginile site-ului direct în browser, din blocuri gata făcute. Apoi stabiliți ce pagini văd vizitatorii.

Documentația Odoo: [blocuri de construcție](https://www.odoo.com/documentation/19.0/ro/applications/websites/website/web_design/building_blocks.html), [teme](https://www.odoo.com/documentation/19.0/ro/applications/websites/website/web_design/themes.html), [pagini](https://www.odoo.com/documentation/19.0/ro/applications/websites/website/structure/pages.html).

## Înainte de a începe

- Aplicația **Pagină web** este instalată.
- Aveți drepturi de editare a site-ului.

## 1. Adăugați un bloc de construcție

- Deschideți aplicația **Pagină web** și pagina pe care o modificați.
- Apăsați **Editare**, în dreapta sus.
- În pagina **Blocuri**, apăsați o categorie, de exemplu **Introducere**.

![Editorul site-ului, cu categoria Introducere, zona Conținut intern și butonul Salvează](images/web1_blocuri.png)

- În fereastra **Inserează un bloc**, apăsați șablonul dorit.

![Fereastra Inserează un bloc, cu șabloanele din categoria Introducere](images/web2_sablon.png)

Blocurile din **Conținut intern** (text, buton, imagine, video) se adaugă în interiorul unui bloc existent. Trageți-le peste blocul dorit.

La final, apăsați **Salvează**. Până atunci, vizitatorii nu văd modificările.

## 2. Schimbați fundalul și duplicați un bloc

- Selectați blocul în pagină.
- Deschideți pagina **Stil**.
- La **Fundal**, alegeți o culoare. Pentru o imagine sau un video, apăsați pictograma corespunzătoare.
- Pentru o copie a blocului, apăsați pictograma **Duplicați acest bloc**.

![Pagina Stil a blocului selectat, cu fundalul și pictograma de duplicare](images/web3_stil.png)

Copia apare sub blocul original.

## 3. Modificați tema

- În editor, deschideți pagina **Temă**.
- Modificați **Culori**, fonturile sau **Aspect pagină**.
- Pentru altă temă, apăsați **Schimbă Tema**.

![Pagina Temă a editorului, cu culorile, tema și fonturile site-ului](images/web4_tema.png)

:::{important}
Tema se aplică pe tot site-ul. După schimbare, verificați toate paginile.
:::

## 4. Creați o pagină nouă

- Ieșiți din editor.
- Apăsați **Nou(ă)** și selectați **Pagina**.

![Meniul Nou(ă) deschis, cu opțiunea Pagina](images/web5_pagina_noua.png)

- Alegeți o categorie: **De bază**, **Despre**, **Pagini de destinație**, **Galerie**, **Servicii**, **Planuri tarifare**, **Echipă**.
- Apăsați **Pagină goală** sau un șablon.

![Fereastra Pagină nouă, cu categoriile de șabloane și opțiunea Pagină goală](images/web6_sabloane.png)

- La **Titlul pagină**, introduceți titlul.
- Dacă nu vreți pagina în meniul site-ului, dezactivați **Adaugă un meniu**.
- Apăsați **Creează**.

![Fereastra de titlu, cu titlul completat și butonul Creează](images/web7_titlu.png)

Odoo deschide pagina în editor. Adăugați blocuri și salvați.

Vedeți toate paginile în **Pagină web → Site → Pagini**.

## 5. Publicați pagina

Pagina nouă este nepublicată, deci vizitatorii nu o văd.

- Deschideți pagina.
- Apăsați comutatorul de lângă **Nepublicat**. Eticheta devine **Publicat**.

![Bara de sus, cu comutatorul de publicare și pictograma pentru mobil](images/web8_publicare.png)

Același comutator ascunde din nou pagina.

## 6. Verificați pe mobil

- Apăsați pictograma cu telefon, **Afișare pentru dispozitive mobile**.
- Parcurgeți pagina și verificați textele, imaginile și butoanele.
- Apăsați din nou pictograma pentru vederea normală.

![Previzualizarea paginii pe un telefon](images/web9_mobil.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Vreți să renunțați la modificări. | În editor, apăsați **Abandonează**. |
| Ați șters sau ați mutat greșit un bloc. | Folosiți săgeata de anulare din partea de sus a editorului. |
| Vreți o pagină ca model pentru altele. | În **Site → Proprietăți**, activați **Șablon pagină nouă**. Șablonul apare la **Personalizat**. |

**Proces:** WB001
