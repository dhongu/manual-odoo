# Configurare etape helpdesk

Etapele arată în ce stadiu este un tichet. O etapă poate fi folosită de mai multe echipe.

## Înainte de a începe

- Aveți drepturi de administrator în **Serviciu de asistenta tehnica**.
- Meniul **Etape** apare numai în modul dezvoltator. Activați-l din **Setări** sau cereți ajutorul administratorului.

## 1. Deschideți lista de etape

- Deschideți **Serviciu de asistenta tehnica → Configurare → Etape**.
- Apăsați **Nou(ă)**. Odoo adaugă un rând nou în listă.

![Meniul Etape și butonul Nou(ă)](images/het_01_meniu.png)

## 2. Completați etapa

- În **Nume etapă**, scrieți numele.
- În **Echipe HelpDesk**, alegeți echipele care folosesc etapa.
- Bifați **Pliat** pentru o etapă de final. Odoo consideră închise tichetele din această etapă.
- Apăsați **Salvează**.

![Rândul etapei noi cu numele, echipa și bifa Pliat](images/het_02_etapa_noua.png)

Ordinea etapelor se schimbă prin tragere, de la mânerul din stânga rândului.

## 3. Afișați coloanele suplimentare

- Apăsați pictograma de coloane, din dreapta antetului listei.
- Bifați **Șablon email**. Odoo afișează coloana în listă.

La aceeași pictogramă găsiți și **Șablon SMS** și **Zile până la învechire**.

![Activarea coloanei Șablon email](images/het_03_coloane.png)

## 4. Completați detaliile din tabloul cu tichete

Această cale nu cere modul dezvoltator.

- Deschideți **Imagine de ansamblu** și apăsați **Tichete** pe cardul echipei.
- Pe coloana etapei, apăsați pictograma ⚙ și alegeți **Editare**.

![Meniul coloanei de etapă cu opțiunea Editare](images/het_04_coloana_editare.png)

- La **Șablon email**, alegeți mesajul trimis clientului când tichetul ajunge în etapă.
- Activați **Solicită evaluări** dacă vreți o cerere de evaluare în această etapă.
- Verificați **Echipe HelpDesk** și **Pliat implicit**.
- Apăsați **Salvează**.

![Dialogul de editare a etapei](images/het_05_detalii_etapa.png)

:::{note}
Cu un șablon ales, Odoo trimite e-mailul automat, dacă clientul are adresă de e-mail.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Căutați o culoare pentru etapă | Etapele nu au câmp de culoare. |
| O echipă nu mai folosește etapa | Scoateți echipa din **Echipe HelpDesk**. |
| Etapa este de final | Bifați **Pliat**, ca tichetele să conteze drept închise. |

**Proces:** HP002
