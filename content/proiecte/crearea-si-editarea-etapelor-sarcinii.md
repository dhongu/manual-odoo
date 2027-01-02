# Crearea și editarea etapelor sarcinii

Etapele sunt coloanele tablei unui proiect și arată în ce fază este o sarcină. Un proiect nou nu are etape, deci le creați dumneavoastră, după fluxul de lucru al firmei.

## Înainte de a începe

- Proiectul există. Vedeți articolul [Crearea unui proiect](crearea-unui-proiect.md).
- Aveți drept să administrați proiecte.

În exemplu, proiectul „Amenajare sediu Demo” primește etapele **De făcut**, **În lucru**, **De verificat** și **Finalizat**.

## 1. Creați prima etapă

- Deschideți **Proiect → Proiecte**.
- Apăsați pe cardul proiectului.
- În câmpul **Etapă...**, completați numele etapei.
- Apăsați bifa de lângă câmp sau tasta **Enter**.

![Tabla proiectului nou, cu numele primei etape și butonul de confirmare încadrate](images/eta_01_prima_etapa.png)

## 2. Adăugați celelalte etape

- Repetați pentru fiecare etapă, în ordinea în care se desfășoară lucrul.
- Dacă câmpul este închis, apăsați săgețile **»** din dreapta ultimei coloane.

Schimbați ordinea etapelor trăgând coloana de titlu în altă poziție.

![Tabla cu cele patru etape și butonul pentru o etapă nouă](images/eta_02_tabla_etape.png)

## 3. Deschideți meniul etapei

- Treceți cu mouse-ul peste titlul coloanei și apăsați pictograma ⚙.
- Apăsați **Editare**.

Meniul mai conține:

- **Pliază**: ascunde sarcinile etapei într-o bandă îngustă;
- **Automatizări**: reguli care execută acțiuni automat. Opțiunea apare doar pentru administrator;
- **Șterge**: șterge etapa.

Dacă apăsați **Automatizări** și funcția nu este disponibilă, Odoo poate propune instalarea Odoo Studio. Instalarea poate modifica abonamentul.

![Meniul etapei În lucru, cu pictograma și opțiunea Editare încadrate](images/eta_03_meniu_etapa.png)

## 4. Modificați etapa

- Modificați **Nume**.
- La **Proiecte**, adăugați și alte proiecte care folosesc aceeași etapă.
- Dacă etapa trebuie să apară strânsă, bifați **Pliat**.
- Apăsați **Salvează**.

![Fereastra Editare a etapei, cu numele, proiectele, Pliat și butonul Salvează](images/eta_04_editare_etapa.png)

Fereastra are și aceste câmpuri:

| Câmp | Efect |
|---|---|
| **Șablon email**, **Șablon SMS** | Mesaj automat către client când sarcina ajunge în etapă |
| **Zile până la învechire** | Numărul de zile după care sarcina rămasă în etapă este considerată învechită |
| **Trimite o solicitare de evaluare a clientului** | Cere clientului o evaluare în această etapă |

:::{warning}
Un șablon de e-mail sau de SMS trimite mesaje clientului. Verificați șablonul înainte de a-l alege.
:::

## 5. Pliați o etapă

- Deschideți meniul ⚙ al etapei și apăsați **Pliază**.

Coloana devine o bandă îngustă. Apăsați pe bandă pentru a o deschide din nou.

![Etapa Finalizat pliată într-o bandă îngustă](images/eta_05_etapa_pliata.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Scoateți un proiect dintr-o etapă comună | Deschideți etapa și ștergeți proiectul din **Proiecte**. |
| Ștergeți o etapă cu sarcini | Odoo refuză ștergerea. Apăsați **Etape de arhivă** sau ștergeți mai întâi sarcinile. |
| Aveți nevoie de aceleași etape pe mai multe proiecte | Adăugați proiectele la **Proiecte** în fereastra fiecărei etape. |

Documentația Odoo: [Etape și stări ale sarcinilor](https://www.odoo.com/documentation/19.0/ro/applications/services/project/tasks/task_stages_statuses.html).

**Proces:** PT002
