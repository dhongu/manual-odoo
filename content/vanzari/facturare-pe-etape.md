# Facturare pe etape de proiect

La lucrările lungi, clientul plătește pe măsură ce etapele se termină. Odoo leagă fiecare etapă de o linie a comenzii și permite facturarea ei numai după ce o marcați ca atinsă.

Articolul folosește un exemplu cu o lucrare în trei etape, numite în Odoo **Repere importante**: proiectare, execuție și predare.

## Înainte de a începe

- Aplicațiile **Vânzări** și **Proiect** sunt instalate.
- Contractul prevede etapele, valoarea fiecăreia și condiția de recepție.
- Clientul are datele de facturare completate.

## 1. Creați câte un serviciu pentru fiecare etapă

- Deschideți **Vânzări → Produse → Produse** și creați un produs de tip **Serviciu**.
- În **Creează la comandă** ①, selectați **Proiect și sarcină**.
- În **Politica de facturare** ②, selectați **Bazat pe repere importante**.

![Serviciul Proiectare, cu proiect creat la comandă și facturare pe repere](images/etp_01_serviciu.png)

Repetați pentru celelalte etape, iar dacă lucrările au mereu aceleași etape, folosiți serviciile la orice comandă nouă.

## 2. Confirmați comanda

- Creați oferta cu câte o linie pentru fiecare etapă, la valoarea din contract.
- Verificați etapele și valorile lor, apoi apăsați **Confirmă**.

Odoo creează un singur proiect, cu câte o sarcină și câte un reper pentru fiecare linie. Le deschideți din butoanele ① și ② de pe comandă.

![Comanda confirmată, cu butoanele spre proiect, sarcini și repere](images/etp_02_comanda.png)

## 3. Planificați etapele

- Pe comandă, apăsați **Repere importante** pentru a vedea etapele lucrării.
- Completați **Termen-limită** pentru fiecare etapă, după graficul din contract.

![Cele trei etape, cu linia de comandă și termenul fiecăreia](images/etp_03_repere.png)

Coloana **Cantitate (%)** arată cât din linia comenzii devine de facturat la atingerea etapei. Păstrați 100% dacă linia se facturează o singură dată.

Pentru a împărți o linie în mai multe etape, creați mai multe repere pe aceeași linie, cu procente care însumează 100%.

## 4. Marcați etapa atinsă

Marcați etapa după ce clientul a acceptat lucrarea, de regulă prin proces-verbal de recepție.

- În lista reperelor, bifați **Atins** ① pe linia etapei. Odoo salvează imediat, iar etapa devine disponibilă pentru facturare.

![Etapa Proiectare, marcată ca atinsă](images/etp_04_atins.png)

Pe comandă, linia etapei ① are acum cantitatea livrată, deci se poate factura.

![Comanda cu prima etapă livrată și cu butonul Crează factura](images/etp_05_livrat.png)

## 5. Facturați etapa

- Pe comandă, apăsați **Crează factura** ②, selectați **Factură normală** și apăsați **Creează ciornă**.
- Verificați că factura conține numai etapele atinse, apoi apăsați **Confirmă**.

![Factura pentru etapa de proiectare](images/etp_06_factura.png)

:::{warning}
Emiteți factura cel târziu în ziua de 15 a lunii următoare acceptării etapei. TVA se datorează de regulă pentru luna acceptării, chiar dacă facturați mai târziu. Dacă factura sau avansul sunt anterioare ori firma aplică TVA la încasare, cereți contabilului regula.
:::

Repetați pașii 4 și 5 la fiecare etapă, până când toată comanda este facturată.

## 6. Urmăriți lucrarea

- Deschideți **Proiect → Proiecte**, apăsați **⋮** pe cardul proiectului, apoi **Setări**.

![Fișa proiectului, cu butoanele pentru vânzări, costuri și sarcini](images/etp_07_proiect.png)

Butonul **Vânzări** arată valoarea comenzii, iar în lista **Mai mult** găsiți facturile și reperele. Lângă **Repere** vedeți câte etape sunt atinse din total, de exemplu 1/3.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| **Bazat pe repere importante** nu apare în listă. | Activați opțiunea **Etape importante** în setările unui proiect, apoi redeschideți produsul. |
| Butonul **Crează factura** nu găsește nimic de facturat. | Nicio etapă nefacturată nu este marcată ca atinsă sau reperul nu are o linie de comandă. |
| Ați marcat o etapă din greșeală. | Debifați **Atins** dacă nu ați emis factura, iar după facturare cereți contabilului să stabilească stornarea. |
| Clientul plătește un avans la semnare. | Facturați avansul separat. La prima etapă, verificați cât din avans se scade și comparați cu contractul. Vedeți [Comandă cu factură de avans](comanda-de-vanzare-cu-factura-de-avans.md). |
| Valoarea unei etape se schimbă prin act adițional. | Modificați prețul liniei înainte de facturare sau adăugați o linie nouă. |

## Articole conexe

- [Comandă de vânzare – servicii](comanda-de-vanzare-servicii.md)
- [Comandă cu factură de avans](comanda-de-vanzare-cu-factura-de-avans.md)

**Proces:** VZ022
