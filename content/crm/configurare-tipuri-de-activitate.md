# Configurare tipuri de activitate

O activitate este o sarcină de făcut pe o înregistrare: un apel, un e-mail sau o întâlnire. Tipul de activitate stabilește valorile propuse la planificare: acțiunea, termenul și responsabilul.

## Înainte de a începe

- Aplicația **CRM** este instalată.
- Aveți drepturi de administrator de vânzări.

Odoo are tipuri gata configurate:

| Tip | La ce folosește |
|---|---|
| **De făcut** | O sarcină generală. |
| **Email** | Un memento pentru un e-mail de trimis. |
| **Apeluri** | Un apel de făcut. |
| **Întâlnire** | O întâlnire, programată în calendar. |
| **Document** | Un document de încărcat. Aplicația Documente nu este necesară. |

## 1. Deschideți tipurile de activitate

- Deschideți **CRM → Configurare → Activități → Tipuri de activitate**.
- Apăsați **Nou(ă)**.

![Lista tipurilor de activitate, cu butonul Nou(ă)](images/tac_01_lista.png)

Un tip creat din acest meniu apare la pistele și oportunitățile din CRM.

## 2. Completați detaliile tipului

- La **Nume**, introduceți denumirea.
- La **Acțiune**, lăsați **Fără** sau selectați **Încărcare document**, **Apel telefonic** sau **Întâlnire**.
- La **Sumar Implicit**, introduceți textul propus la planificare.
- La **Programare**, introduceți numărul de zile, săptămâni sau luni.

![Tipul Apel de revenire, cu numele, acțiunea, sumarul și programarea încadrate](images/tac_02_tip_nou.png)

La **Utilizator Implicit** puteți alege cine primește activitatea. Dacă lăsați câmpul gol, activitatea revine utilizatorului care o planifică. La **Notă implicită** puteți scrie instrucțiuni propuse.

Lângă **Programare** alegeți de unde se numără termenul:

| Opțiune | Termenul se numără de la |
|---|---|
| **după data finalizării activității anterioare** | ziua în care marcați activitatea anterioară ca efectuată |
| **după terminare activitate anterioară** | termenul-limită al activității anterioare |

## 3. Alegeți activitatea următoare

- La **Tip de înlănțuire**, selectați **Sugerează activitatea următoare** sau **Declanșare activitate următoare**.
- Selectați tipul următor la **Propune** (pentru sugerare) sau la **Declanșați** (pentru declanșare).
- Salvați.

![Tipul de înlănțuire Sugerează activitatea următoare, cu tipul Trimite oferta la Propune](images/tac_03_urmatoarea.png)

Cu **Sugerează activitatea următoare**, Odoo arată tipurile recomandate și dumneavoastră le planificați. Cu **Declanșare activitate următoare**, Odoo planifică singur activitatea următoare când o marcați pe cea curentă ca efectuată.

## 4. Planificați o activitate

- Deschideți oportunitatea și apăsați **Activitate**.
- Selectați tipul și verificați **Data scadenței** și persoana de la **Atribuit lui**.
- Apăsați **Salvează**.

![Fereastra Planifică activitate, cu tipul Apel de revenire selectat](images/tac_04_planificare.png)

:::{important}
Butonul **Efectuat** din această fereastră închide activitatea imediat. Pentru o sarcină viitoare, apăsați **Salvează**.
:::

## 5. Închideți activitatea

- Pe oportunitate, apăsați **Efectuat** în dreptul activității.
- Apăsați **Făcut & Planificare Nouă**.

![Fereastra Efectuat, cu butonul Făcut & Planificare Nouă](images/tac_05_efectuat.png)

## 6. Planificați activitatea recomandată

Odoo deschide o activitate nouă și arată la **Activități recomandate** tipul din **Propune**.

- Apăsați tipul recomandat.
- Verificați data și apăsați **Programare**.

![Fereastra Planifică o activitate, cu activitatea recomandată și butonul Programare](images/tac_06_urmatoarea_planificare.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Nu aveți o activitate următoare. | În fereastra **Efectuat**, apăsați **Efectuat**. |
| Un tip nu mai este folosit. | Arhivați tipul din meniul de acțiuni al formularului. |

**Proces:** CR002
