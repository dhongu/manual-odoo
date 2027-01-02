# Creare sarcini de service pe teren

Pe Odoo 20, munca de teren se face din aplicația **Planificare** (setarea **Munca de teren**). Aplicația separată **Muncă de teren** de pe Odoo 19 nu mai există.

Sarcina de pe 19 este acum o tură cu client, numită în continuare intervenție. O puteți crea manual sau automat, dintr-o comandă de vânzare.

## Înainte de a începe

- În **Planificare → Configurare → Setări** este bifată opțiunea **Munca de teren**.
- Tehnicianul este angajat, are utilizator în Odoo și rolul **Tehnician**.

## 1. Deschideți calendarul

- Deschideți **Planificare → Programare → Prin Resursă**.
- Apăsați **Nou(ă)**.

![Calendarul de programare, cu butonul Nou(ă)](images/tsa_01_programare.png)

## 2. Completați intervenția

- La **Resurse**, selectați unul sau mai mulți tehnicieni.
- La **Client**, selectați clientul. Fără client nu apar butoanele de execuție.
- La **Dată**, introduceți perioada planificată.
- În pagina **Notă**, descrieți detaliile necesare tehnicianului.
- Apăsați **Salvează** pentru ciornă sau **Publică**.

![Intervenție nouă cu tehnician, client, dată și descriere](images/tsa_02_interventie_noua.png)

Câmpul **Titlu** de pe 19 nu mai există. Odoo afișează în calendar numele clientului.

:::{warning}
La **Publică**, Odoo trimite tehnicianului e-mail. Dacă în **Setări** este bifat **E-mail de confirmare**, Odoo trimite e-mail și clientului.
:::

## 3. Pregătiți fișa de lucru (opțional)

Fișa de lucru îl ajută pe tehnician să raporteze lucrarea la fața locului.

- Deschideți **Planificare → Configurare → Șablone Foaie de lucru**.
- Apăsați **Nou(ă)** și completați **Nume**.
- Apăsați **Adăugați proprietate** pentru fiecare câmp, de exemplu o bifă sau un text.

![Șablon de fișă de lucru cu două bife și un text](images/tsa_07_sablon_fisa_de_lucru.png)

Configurarea mai complexă a fișei o face de regulă echipa de implementare.

## 4. Creați intervenția dintr-o comandă de vânzare

Configurați o singură dată serviciul:

- Deschideți **Planificare → Configurare → Produse** și selectați serviciul.
- Bifați **Servicii de planificare** și alegeți rolul **Tehnician**.
- Opțional, completați **Fișă de lucru**.

![Fișa serviciului, cu Servicii de planificare și Fișă de lucru](images/tsa_03_produs_serviciu.png)

Apoi, pentru fiecare lucrare:

- Creați oferta cu serviciul și confirmați comanda. Odoo creează o intervenție fără dată.
- Pe comandă, apăsați **De planificat**.

![Comandă confirmată cu butonul De planificat](images/tsa_04_comanda_de_planificat.png)

- Trageți intervenția din lista **de programat** pe ziua și pe rândul tehnicianului.

![Calendarul cu lista de programat și ziua tehnicianului](images/tsa_05_de_programat.png)

## 5. Publicați intervenția

- Deschideți intervenția și apăsați **Publică**.

Starea devine **Programat** și tehnicianul vede intervenția în planificarea lui.

![Intervenție în ciornă cu butonul Publică și bara de stări](images/tsa_06_publica.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Tehnicianul nu vede intervenția. | Verificați dacă este publicată (**Programat**) și dacă angajatul are utilizator. |
| Intervenția vine dintr-un tichet. | Este necesară legătura cu **Serviciu de asistenta tehnica**. Cereți configurarea echipei de implementare. |
| Intervenția este în garanție. | Bifați **În garanție** pe intervenție, ca să nu facturați orele. |

**Proces:** FS001
