# Configurare tipuri de activitate

O activitate este o sarcină de făcut pe o înregistrare: un apel, un e-mail sau o întâlnire. Tipul de activitate stabilește valorile propuse la planificare: acțiunea, termenul și responsabilul.

## Înainte de a începe

- Aplicația **CRM** este instalată.
- Aveți drepturi de administrator de vânzări.

Odoo are tipuri gata configurate:

| Tip | La ce folosește |
|---|---|
| **To-Do** | O sarcină generală. |
| **Email** | Un memento pentru un e-mail de trimis. |
| **Apeluri** | Un apel de făcut; puteți nota numărul de telefon. |
| **Întâlnire** | O întâlnire, programată în calendar. |
| **Document** | Un document de încărcat; aplicația Documente nu este necesară. |

## 1. Deschideți tipurile de activitate

- Deschideți **CRM → Configurare → Activități → Tipuri de activitate**.
- Apăsați **Nou(ă)**.

![Lista tipurilor de activitate, cu butonul Nou(ă)](images/tac_01_lista.png)

Un tip creat din acest meniu apare la pistele și oportunitățile din CRM.

## 2. Completați detaliile tipului

- La **Nume**, introduceți denumirea.
- La **Acțiune**, lăsați **Fără** sau selectați **Încărcare document**, **Apel telefonic** sau **Întâlnire**.
- La **Sumar**, introduceți textul propus la planificare.
- La **Programare**, introduceți numărul de zile, săptămâni sau luni.

![Tipul Apel de revenire, cu numele, acțiunea, sumarul și programarea încadrate](images/tac_02_tip_nou.png)

La **Utilizator Implicit** puteți alege cine primește activitatea. Dacă lăsați câmpul gol, activitatea revine utilizatorului care o planifică. La **Notă** puteți scrie instrucțiuni propuse.

Sub **Programare** alegeți de unde se numără termenul activității următoare:

| Opțiune | Termenul se numără de la |
|---|---|
| **după data finalizării activității anterioare** | ziua în care marcați activitatea anterioară ca efectuată |
| **după terminare activitate anterioară** | termenul limită al activității anterioare |

## 3. Alegeți activitatea următoare

- La **Următoarea activitate**, selectați tipul care urmează de obicei.
- Salvați.

![Câmpul Următoarea activitate completat cu tipul Trimite oferta](images/tac_03_urmatoarea.png)

Odoo propune acest tip după ce marcați activitatea ca efectuată. Nu îl planifică singur: confirmați dumneavoastră planificarea.

## 4. Planificați o activitate

- Deschideți oportunitatea și apăsați **Activitate**.
- Selectați tipul și verificați data și responsabilul.
- Apăsați **Salvează**.

![Fereastra Planifică activitate, cu tipul Apel de revenire selectat](images/tac_04_planificare.png)

:::{important}
Butonul **Efectuat** din această fereastră închide activitatea imediat. Pentru o sarcină viitoare, apăsați **Salvează**.
:::

## 5. Închideți activitatea

- Pe oportunitate, apăsați **Efectuat** în dreptul activității.
- Apăsați **Făcut & Planificare Nouă**.

![Fereastra Efectuat, cu butonul Făcut & Planificare Nouă](images/tac_05_efectuat.png)

Odoo deschide o activitate nouă, cu tipul următor deja selectat. Verificați data și apăsați **Salvează**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Nu aveți o activitate următoare. | În fereastra **Efectuat**, apăsați **Efectuat**. |
| Un tip nu mai este folosit. | Arhivați tipul din meniul ⋮ al formularului. |

**Proces:** CR002
