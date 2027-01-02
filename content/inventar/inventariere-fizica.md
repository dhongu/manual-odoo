# Inventariere fizică

La inventariere numărați marfa din depozit și comparați rezultatul cu stocul din Odoo. Apoi aplicați diferențele, ca stocul din sistem să corespundă cu realitatea.

## Înainte de a începe

- Ca să numărați pe locații, opțiunea **Locații de stocare** este selectată în setările aplicației **Inventar**.
- Pentru numărarea cu telefonul sau cu un terminal mobil, aplicația **Cod de bare** este instalată.
- Terminați și validați transferurile începute pentru locațiile pe care le numărați.
- Numai un administrator de stoc vede butonul **Solicită inventarierea**.

În exemplu, numărați produsele de pe **Raft C**.

## 1. Deschideți lista de stoc

- Deschideți **Inventar → Operații → Ajustări → Inventariere fizică**.
- În bara de căutare, deschideți lista de opțiuni și grupați după **Locație**.
- Apăsați pe numele locației, ca să vedeți produsele ei.

## 2. Solicitați numărarea

- Selectați liniile de numărat.
- Apăsați **Solicită inventarierea**.

![Liniile de pe Raft C selectate, cu butoanele Aplică, Golește și Solicită inventarierea](images/inv_01_selectare_linii.png)

- În **Alocat la**, selectați persoana care numără.
- În **Programat la**, completați data numărării.
- Selectați **Afișează cantitatea așteptată** numai dacă persoana care numără poate vedea stocul din Odoo.
- Apăsați **Confirmă**.

![Fereastra Cerere inventar](images/inv_02_cerere_inventar.png)

Odoo completează pe linii persoana și data programată.

## 3. Numărați cu telefonul sau cu terminalul

- Deschideți aplicația **Cod de bare**.
- Apăsați **Inventariere**. Cifra de pe buton arată câte linii aveți de numărat.

![Ecranul aplicației Cod de bare, cu butonul Inventariere](images/inv_03_cod_de_bare.png)

- Scanați fiecare produs. Dacă produsul nu are cod de bare, apăsați creionul de pe linie.
- Introduceți cantitatea numărată și apăsați **Confirmă**.

![Lista de numărare din aplicația Cod de bare, cu semnul întrebării în locul cantității](images/inv_04_lista_numarare_telefon.png)

Semnul întrebării arată că linia nu este încă numărată.

### Adăugați un produs care nu este în listă

Dacă găsiți un produs care nu apare în listă, adăugați-l.

- Apăsați **Adaugă produs**.
- Selectați produsul și introduceți cantitatea.
- Verificați câmpul **Locație** și selectați locația numărată.
- Apăsați **Confirmă**.

:::{important}
Dacă nu schimbați locația, produsul poate ajunge pe altă locație decât cea numărată.
:::

![Adăugarea unui produs găsit pe raft, cu locația Raft C](images/inv_05_adaugare_produs.png)

## 4. Trimiteți numărarea

- După ultima linie, apăsați butonul **Confirmă** din josul ecranului.

![Fereastra Confirmare ajustare inventar](images/inv_06_confirmare.png)

- Apăsați **Așteptați o revizuire** dacă altcineva verifică diferențele. Stocul nu se schimbă încă.
- Apăsați **Aplicați acum** dacă puteți corecta stocul imediat. Completați întâi **Motiv inventar**.

## 5. Numărați fără telefon

Puteți introduce cantitățile și direct în lista de la pasul 1.

- În coloana **Faptic**, completați cantitatea numărată pe fiecare linie.

Dacă firma folosește navigarea rapidă la numărare, **Enter** sau **Tab** mută cursorul pe coloana **Faptic** a liniei următoare.

## 6. Verificați diferențele

- Deschideți din nou **Inventariere fizică** și locația numărată.
- Verificați coloana **Diferență**. Minusurile sunt cu roșu, iar plusurile cu verde.
- Numărați încă o dată produsele cu diferențe mari.

![Liniile numărate, cu coloanele În stoc, Faptic și Diferență](images/inv_07_diferente.png)

Ca să anulați numărarea unei linii, apăsați **Golește**.

## 7. Aplicați diferențele

- Selectați liniile verificate și apăsați **Aplică**.
- În **Motiv inventar**, scrieți un motiv ușor de recunoscut.
- Dacă nota contabilă trebuie să aibă altă dată decât azi, completați **Dată contabilă**.
- Verificați **Data inventarierii**.
- Apăsați **Actualizați Cantitățile**.

![Fereastra Inventariere fizică, cu motivul, data contabilă și butonul Actualizați Cantitățile](images/inv_08_aplicare.png)

Odoo aduce stocul la cantitatea numărată. Pentru o singură linie, apăsați **Aplică** pe rândul ei.

Dacă firma folosește documentele de inventariere, Odoo creează și un document cu numele din **Motiv inventar**. În acest caz, numai utilizatorii cu dreptul **Poate actualiza cantitățile** pot aplica diferențe.

## Efectul în contabilitate

Aplicarea diferențelor schimbă cantitatea și valoarea stocului. Un minus scade valoarea stocului, un plus o crește. În funcție de configurarea firmei, Odoo creează nota contabilă la aplicare. Altfel, diferența se înregistrează la închiderea stocului.

În exemplu, lipsa unei lămpi de 80 lei și a unei tastaturi de 110 lei dă debit 607 și credit 371, în total 190 lei. Cele două suporturi găsite în plus, de 60 lei, folosesc aceleași conturi, cu minus.

La lipsuri, TVA-ul dedus se ajustează de regulă, dacă nu dovediți distrugerea, pierderea sau furtul. Contabilul stabilește ajustarea.

:::{important}
Dacă **Dată contabilă** este goală, nota are data zilei în care aplicați, nu **Data inventarierii**. Pentru un inventar de sfârșit de lună, completați **Dată contabilă**. Înainte de aplicare, trimiteți contabilului lista diferențelor.
:::

Dacă firma folosește închiderea de inventar pentru România, nu apăsați **Generare note contabile** pe documentul creat din această listă. Diferența poate fi deja înregistrată, iar butonul o poate înregistra a doua oară. Anunțați contabilul.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Apare mesajul **Utilizatorul dumneavoastră nu poate actualiza cantitățile produselor**. | Cereți administratorului dreptul **Poate actualiza cantitățile**. |
| Raftul este gol, dar Odoo arată stoc. | Introduceți cantitatea 0 și aplicați linia. |
| Vreți liste tipărite pentru comisie, valori sau proces-verbal. | Vedeți articolul [Inventariere pe document](inventariere-fizica-pe-document.md). |

Dacă firma folosește documentele de inventariere, citiți și [Inventariere pe document](inventariere-fizica-pe-document.md).

**Proces:** ST005
