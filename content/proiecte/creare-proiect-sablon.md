# Creare proiect șablon

Un proiect șablon păstrează etapele, sarcinile, subsarcinile și setările unui tip de lucrare. Îl folosiți ca să porniți proiecte noi fără să le configurați de fiecare dată.

## Înainte de a începe

- Aveți drepturi de administrator al aplicației **Proiect**.
- Proiectul folosit ca model are etapele și sarcinile pregătite.

În exemplu, proiectul „Amenajare birou – model” are patru sarcini în etapa **De făcut**.

## 1. Pregătiți proiectul model

- Creați un proiect nou. Vedeți articolul [Crearea unui proiect](crearea-unui-proiect.md).
- Adăugați etapele sarcinilor (1). Vedeți articolul [Crearea și editarea etapelor sarcinii](crearea-si-editarea-etapelor-sarcinii.md).
- Adăugați sarcinile care se repetă la fiecare lucrare.

![Tabla proiectului model, cu etapele și cele patru sarcini](images/sab_01_tabla_model.png)

Etapele și sarcinile din model apar în fiecare proiect creat din șablon.

## 2. Convertiți proiectul în șablon

:::{important}
Odoo creează șablonul ca o copie și arhivează proiectul original. Nu convertiți un proiect la care încă lucrați.
:::

- Deschideți fișa proiectului model.
- Apăsați meniul **⋮** de lângă numele lui (1).
- Selectați **Convertește în șablon** (2).

![Meniul de acțiuni al proiectului, cu opțiunea Convertește în șablon încadrată](images/sab_02_convertire.png)

Șablonul are banda **Șablon** pe fișă și nu păstrează clientul.

![Fișa șablonului, cu banda Șablon](images/sab_03_sablon_creat.png)

Găsiți toate șabloanele în **Proiect → Configurare → Șabloane de proiect**.

## 3. Creați un proiect din șablon

- Deschideți **Proiect → Proiecte**.
- Apăsați **Nou(ă)** (1). Când există șabloane, butonul deschide o listă.
- Selectați șablonul (2). Pentru un proiect gol, selectați **Proiect nou**.

![Lista butonului Nou(ă), cu șablonul selectat](images/sab_04_folosire_sablon.png)

- Completați **Nume** (1) și, dacă doriți, **Dată planificată**.
- Apăsați **Creați proiect** (2).

![Fereastra de creare a proiectului din șablon, cu numele completat](images/sab_05_dialog_sablon.png)

Proiectul nou are etapele și sarcinile din șablon. Verificați persoanele alocate, clientul și termenele.

![Tabla proiectului creat din șablon, cu aceleași etape și sarcini](images/sab_06_proiect_din_sablon.png)

## Etape proiect și etape sarcină

| Tip | La ce folosește | Unde se configurează |
|---|---|---|
| Etape ale proiectelor | Coloanele din lista proiectelor, de exemplu **De făcut** și **Efectuat** | **Proiect → Configurare → Etape proiect** |
| Etape ale sarcinilor | Coloanele din tabla unui proiect | Din tabla proiectului |

Meniul **Etape proiect** apare după ce bifați **Etape proiect** în **Proiect → Configurare → Setări**. Aceleași etape de proiect se folosesc pentru toate proiectele. O etapă marcată **Pliat** apare strânsă în vizualizarea proiectelor, iar proiectele din ea sunt considerate închise.

Etapele de sarcină pot fi diferite de la un proiect la altul. Adăugați sau scoateți un proiect dintr-o etapă în câmpul **Proiecte** al etapei.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ați convertit din greșeală | Folosiți opțiunea de anulare din notificarea care apare după conversie. |
| Aveți nevoie de proiectul original | Îl găsiți cu filtrul **Arhivat** din lista proiectelor. |

**Proces:** PT007
