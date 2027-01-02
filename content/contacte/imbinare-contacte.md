# Îmbinare contacte

Îmbinarea unește contactele duplicate într-o singură fișă. Documentele fișelor absorbite trec pe fișa păstrată.

:::{warning}
Îmbinarea este definitivă. Odoo șterge fișele absorbite. Verificați că este aceeași persoană sau aceeași firmă.
:::

Îmbinarea mută și facturile din lunile închise. Declarațiile și e-Facturile deja trimise nu se modifică. O declarație refăcută ulterior folosește datele fișei păstrate.

Același cod fiscal, scris cu și fără **RO**, înseamnă aceeași firmă. Dacă adresele diferă sau există documente deja declarate, întrebați întâi contabilul.

## Înainte de a începe

- Aveți nevoie de dreptul de a crea și modifica contacte.
- Dacă nu sunteți administrator, contactele trebuie să aibă același e-mail.
- Nu îmbinați două firme cu coduri fiscale diferite, deoarece facturile trec de la o firmă la alta.

## 1. Selectați contactele

- Deschideți **Contacte → Contacte**, în vizualizarea listă.
- Bifați cel mult trei contacte.
- Apăsați **Acțiuni → Îmbină**.

![Lista de contacte cu două rânduri bifate și meniul Acțiuni deschis](images/con9_imbinare_meniu.png)

## 2. Verificați și îmbinați

- Scoateți din listă, cu **×**, contactele care nu sunt dubluri.
- La **Contact destinatar**, selectați fișa care rămâne. Odoo propune una; verificați alegerea.
- Apăsați **Îmbină contacte**, apoi închideți fereastra.

![Asistentul Îmbină, cu contactul destinatar și cele două contacte din listă](images/con10_imbinare_asistent.png)

Fișa păstrată își păstrează valorile completate. Câmpurile ei goale, de exemplu telefonul sau codul poștal, primesc valorile de pe fișele absorbite.

## Căutați dublurile (modul opțional)

Modulul **Comasare parteneri** găsește contactele probabil duplicate. Căutarea nu modifică nimic.

### 3. Rulați o căutare

- Deschideți **Comasare parteneri → Caută dubluri** și apăsați **Nou(ă)**.
- Verificați criteriile: **Același CUI**, **Același telefon**, **Același email**, **Nume asemănător**.
- Apăsați **Caută**.

![Formularul unei căutări de dubluri, cu criteriile de potrivire](images/con11_dubluri_criterii.png)

### 4. Decideți pentru fiecare grup

- În pagina **Grupuri**, citiți **Scor** și **Motive**.
- Apăsați **Îmbină** sau **Nu sunt dubluri**.

![Rezultatul căutării: trei grupuri, cu scorul și motivul fiecăruia](images/con12_dubluri_grupuri.png)

**Îmbină** deschide același asistent ca la pasul 2. Grupurile marcate **Nu sunt dubluri** nu mai sunt propuse.

Un grup pe același e-mail sau telefon poate fi o familie sau doi angajați ai unei firme. Citiți motivul înainte de îmbinare.

Pentru multe firme cu același CUI există **Loturi de comasare**, cu analiză și simulare înainte de aplicare. Folosiți-le împreună cu contabilul.

## Cazuri speciale

| Mesaj sau situație | Ce faceți |
|---|---|
| **Toate contactele trebuie să aibă același e-mail.** | Cereți administratorului să îmbine contactele sau corectați e-mailul. |
| **Nu puteți îmbina un contact cu unul dintre părinții săi.** | Scoateți din listă firma sau persoana ei de contact. |
| **Nu puteți îmbina contacte asociate cu mai mult de un utilizator** | Contactele au mai mulți utilizatori. Clarificați conturile de utilizator. |
| **Nu aveți posibilitatea să îmbinați mai mult de 3 contacte împreună.** | Îmbinați câte trei contacte. |

**Proces:** CT003
