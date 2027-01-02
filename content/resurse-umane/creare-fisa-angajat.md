# Creare fișă angajat

Fișa de angajat adună datele unui angajat: locul de muncă, CV-ul, datele personale și datele de salarizare. Acest articol descrie crearea fișei și datele de bază.

## Înainte de a începe

- Aveți nevoie de dreptul **Ofițer: Gestionează toți angajații** sau **Administrator** în aplicația **Angajați**.
- Creați mai întâi departamentele. Vedeți articolul [Creare departamente](creare-departamente.md).

## 1. Deschideți o fișă nouă

- Deschideți **Angajați → Management**.
- Apăsați **Nou(ă)**.

![Lista angajaților, cu butonul Nou(ă) și departamentele în stânga](images/ang_01_lista.png)

## 2. Completați informațiile generale

- Completați numele angajatului. Numele este obligatoriu.
- Pentru fotografie, apăsați caseta cu aparat foto și selectați imaginea.
- Completați **Email serviciu**, **Telefon la serviciu** și **Mobil serviciu**, dacă le aveți.
- În câmpul **Etichete**, selectați etichetele angajatului. O etichetă nouă se creează scriind numele ei în câmp.

## 3. Completați pagina Loc de muncă

- Deschideți pagina **Loc de muncă**.
- Selectați **Departament**.
- Completați primul câmp **Funcție**, cu postul din listă. Odoo copiază numele în al doilea câmp **Funcție**, pe care îl puteți modifica.
- Selectați **Manager**. Odoo nu îl completează singur din departament.
- Verificați **Locul de muncă obișnuit**. Puteți indica și un loc diferit pentru fiecare zi a săptămânii.

![Fișa lui Radu Ionescu, cu eticheta, departamentul Marketing și funcția Specialist marketing](images/ang_02_loc_de_munca.png)

## 4. Completați pagina Setări

- Deschideți pagina **Setări**.
- Dacă angajatul lucrează în Odoo, selectați utilizatorul lui în câmpul **Operator**.
- Verificați **Fus orar**.
- La **Aprobatori**, selectați **Responsabil HR**, **Concediu** și **Prezență**, dacă este cazul.
- Pentru pontaj la terminal sau casierie, completați **Cod PIN** și **Număr RFID/badge**. **Cod PIN** acceptă numai cifre.

![Pagina Setări a fișei, cu operatorul, fusul orar, aprobatorii și codul PIN](images/ang_03_setari.png)

## 5. Salvați fișa

- Salvați cu pictograma de nor de lângă titlu.

Odoo creează fișa și adaugă **Schema de organizare** în pagina **Loc de muncă**. Butonul **Istoric** și data din partea de sus arată versiunile fișei.

![Fișa salvată, cu managerul Ana Marin și schema de organizare](images/ang_04_salvat.png)

## 6. Dați acces angajatului, dacă este cazul

Un angajat nu trebuie să fie utilizator. Pentru efectul asupra abonamentului, verificați contractul Odoo sau întrebați consultantul.

- Completați **Email serviciu** și salvați fișa.
- Apăsați **Invită**.

![Fișa angajatului, cu câmpul pentru e-mailul de serviciu și butonul Invită încadrate](images/ang_15_invita.png)

Odoo creează un utilizator cu acces limitat și trimite pe e-mail linkul de înregistrare. Dacă există deja un utilizator potrivit, Odoo îl folosește.

:::{important}
Butonul **Invită** trimite un e-mail. Verificați adresa înainte. Butonul este vizibil numai cu dreptul de administrare **Drepturi de acces**.
:::

## Cazuri speciale

| Situația | Ce se întâmplă sau ce faceți |
|---|---|
| Apăsați **Invită** fără e-mail | Odoo refuză, cu mesajul „Cannot create light user for an employee without login…”. |
| Se schimbă funcția sau salariul de la o dată | Apăsați **+** lângă data din partea de sus și selectați data noii versiuni. |
| Lipsește pagina **Stat de plată** | Aveți nevoie de drept în aplicația **Stat de plată**. |

Continuați cu articolele:

- [Creare fișă angajat: CV, competențe și certificări](creare-fisa-angajat-cv-certificari.md);
- [Creare fișă angajat: date personale și salarizare](creare-fisa-angajat-date-personale-salarizare.md).

**Proces:** RU002
