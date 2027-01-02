# Modele de reconciliere

Un model de reconciliere completează singur contul pentru tranzacțiile care se repetă, de exemplu comisioanele bancare. Creați un model când alocați des același cont.

## Înainte de a începe

- Aveți un jurnal de bancă și ați citit [Reconcilieri extrase standard Odoo](reconcilieri-extrase-standard-odoo.md).
- Știți contul de folosit. Întrebați contabilul, dacă nu știți.

## 1. Deschideți lista de modele

- Deschideți **Contabilitate → Tablou de bord**.
- Pe cardul băncii, apăsați pictograma cu trei puncte.
- Sub **Reconciliere**, apăsați **Modele**.

![Lista modelelor de reconciliere, cu coloana Declanșator](images/mod_01_lista_modele.png)

Lista are modele standard. Verificați contul unui model înainte să îl folosiți. Pentru comisioane bancare, contul este 627000. Dacă modelul propune alt cont, modificați-l.

## 2. Completați condițiile

- Apăsați **Nou(ă)** și completați **Nume**.
- În **Jurnale**, selectați jurnalul de bancă, dacă modelul este doar pentru el.
- În **Parteneri**, selectați partenerul, dacă modelul este doar pentru el.
- În **Valoare**, selectați o condiție: **Este mai mic sau egal cu**, **Este mai mare sau egal cu** sau **Este între**.
- În **Eticheta**, selectați **Conține**, **Nu conține** sau **Potrivire Regex** și introduceți textul.

O tranzacție trebuie să îndeplinească toate condițiile completate. **Potrivire Regex** folosește o expresie de căutare, utilă când descrierea are coduri care se schimbă.

:::{important}
Suma se compară cu semn, iar plățile sunt negative. Condiția **Este mai mic sau egal cu** 10 include orice plată. Pentru plăți de cel mult 50 lei, folosiți **Este între** -50 și 0.
:::

## 3. Adăugați contrapartida

- În pagina **Elemente corespondente**, apăsați **Adăugă o linie**.
- Selectați **Cont**. Dacă doriți doar completarea partenerului, selectați **Partener** și lăsați contul gol.
- Selectați **Tip valoare**:
  - **Procentaj de sold**, pentru un procent din suma rămasă;
  - **Procentaj din linia de extras**, pentru un procent din toată suma;
  - **Fix**, pentru o sumă fixă;
  - **Din etichetă**, pentru suma luată din descriere.
- Completați **Valoare** și **Eticheta**.

Pentru comision, folosiți **Procentaj de sold** cu **Valoare** 100.

Comisioanele bancare obișnuite sunt scutite de TVA, deci lăsați **Taxe** gol. Dacă aveți factură cu TVA, înregistrați factura furnizorului și reconciliați plata cu ea.

![Formularul modelului pentru comisionul de administrare](images/mod_02_formular_model.png)

- Salvați.

:::{warning}
La salvare, Odoo aplică modelul și pe tranzacțiile deja deschise care respectă condițiile.
:::

## 4. Probați modelul manual

Modelul nou este **Manual**. Pe tranzacțiile potrivite apare un buton cu numele modelului.

![Tranzacția de comision, cu butonul modelului](images/mod_03_buton_pe_tranzactie.png)

- În **Potrivire bancă**, apăsați butonul și verificați contul și suma.

![Comisionul reconciliat pe contul 627000](images/mod_04_rezultat_manual.png)

Un model manual fără condiții nu apare ca buton, ci numai în meniul **⋮** al tranzacției.

## 5. Automatizați modelul

Faceți acest pas la urmă, după ce ați verificat rezultatul.

- Deschideți modelul și apăsați **Automatizează**.

![Modelul cu starea Automatizat și butonul Setați manual](images/mod_05_model_automatizat.png)

Odoo salvează imediat și reconciliază tranzacțiile deschise care respectă condițiile. Apoi aplică modelul la tranzacțiile noi, după ce a căutat mai întâi o factură sau o plată potrivită.

![O tranzacție nouă de comision, reconciliată automat](images/mod_06_reconciliere_automata.png)

:::{warning}
Un model automatizat fără nicio condiție preia toate tranzacțiile rămase deschise. Încasările și plățile ajung pe un cont greșit, iar facturile rămân neachitate. Verificați condițiile înainte de **Automatizează**.
:::

Ca să opriți aplicarea automată, apăsați **Setați manual**. Tranzacțiile deja reconciliate rămân așa.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Două modele se potrivesc cu o tranzacție nouă. | Se aplică primul din listă. Trageți modelele ca să schimbați ordinea. |
| Apar modele pe care nu le-ați creat. | Odoo le creează când setați același cont pe tranzacții cu descrieri asemănătoare. Ștergeți filtrul **Creat de utilizator** ca să le vedeți. |
| Ați automatizat un model fără linie de contrapartidă. | Modelul nu face nimic. Completați-l sau apăsați **Setați manual**. |
| O reconciliere automată este greșită. | Anulați reconcilierea și corectați condițiile modelului. |

**Proces:** CB020
