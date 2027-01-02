# Vânzarea din magazin cu factură și bon fiscal

Vindeți la tejghea unui client care cere factură, direct din aplicația **Vânzări**. Cu un singur buton, Odoo livrează marfa, emite factura, înregistrează încasarea și trimite bonul la casa de marcat.

Alegerea tipului de comandă este importantă, deoarece tipul stabilește jurnalul facturii și modul de vânzare.

## Înainte de a începe

- Aveți nevoie de drepturi în **Vânzări**, **Contabilitate** și **Inventar**.
- Jurnalul de vânzări al facturilor din magazin, de exemplu **Facturi magazin**, are bifa **Bon fiscal**.
- Jurnalul de numerar al magazinului, de exemplu **Casa magazin**, are bifa **Bon fiscal**.
- Fiecare jurnal de încasare are **Cod ECR** primit de la service. Codurile diferă de la o casă la alta. Un cod greșit trece plata cu cardul ca numerar.
- La fiecare jurnal de numerar, **Permisiuni afișare** este **Doar bonuri fiscale**. Verificați câmpul după ce creați jurnalul.
- Metoda de încasare a jurnalului are un cont de încasare. Fără cont, factura rămâne neachitată și bonul nu se trimite.
- Produsele vândute au stoc în depozit.
- Consultantul a configurat legătura cu casa de marcat.

Bifele și codul se găsesc în jurnal, pe pagina **Setări avansate**, la **Casa de marcat (ECR)**. Deschideți jurnalul din **Contabilitate → Configurare → Jurnale**.

![Jurnalul de numerar Casa magazin, pagina Configurari Avansate, cu Cod ECR 0, Bon fiscal bifat și Permisiuni afișare Doar bonuri fiscale](images/st_01_jurnal.png)

Tipul de comandă se definește o singură dată, în **Vânzări → Configurare → Tipuri comandă**. La **Valori implicite**, tipul completează jurnalul **Facturi magazin** și bifa **Vânzare din magazin**.

![Tipul de comandă Vânzare cu factură și bon fiscal, cu valorile implicite pentru jurnal și pentru Vânzare din magazin](images/st_02_tip.png)

## 1. Creați oferta

- Deschideți **Vânzări → Comenzi → Oferte**.
- Apăsați **Nou(ă)**.

## 2. Selectați tipul comenzii

- La **Tip comandă**, selectați **Vânzare cu factură și bon fiscal**.

![Oferta nouă, cu lista Tip comandă deschisă și cele două tipuri de vânzare din magazin](images/st_03_tip_lista.png)

Odoo afișează banda albastră **Vânzare din magazin cu factură și bon fiscal** și bifează **Vânzare din magazin**.

## 3. Completați clientul și produsele

- Selectați clientul la **Client**.
- Apăsați **Adăugați un produs**, apoi selectați produsul și completați cantitatea.
- Repetați pentru fiecare produs și salvați oferta.

![Oferta cu clientul Client Demo SRL, două produse, banda albastră și butonul Vânzare din magazin](images/st_04_oferta.png)

## 4. Încasați și tipăriți bonul

- Apăsați **Vânzare din magazin**.

Odoo deschide fereastra **Confirmă vanzarea**.

- La **Jurnal încasare**, selectați jurnalul de numerar sau de bancă.
- Dacă apare **Metoda de plată**, selectați metoda folosită de client.
- Verificați **Valoare** cu suma primită de la client și verificați **Dată încasare**.
- Apăsați **Tipărire**.

![Fereastra Confirmă vanzarea, cu jurnalul Casa magazin, valoarea de 871,20 lei și butonul Tipărire](images/st_05_fereastra.png)

Odoo face, în ordine:

1. confirmă comanda și verifică stocul;
2. validează livrarea;
3. emite factura în jurnalul **Facturi magazin**;
4. înregistrează încasarea;
5. trimite bonul la casa de marcat.

În funcție de configurare, Odoo trimite bonul direct la casa de marcat sau descarcă un fișier de comandă pentru casa de marcat.

## 5. Verificați comanda și factura

Oferta devine comandă de vânzare și are butoanele **Livrare** și **Facturi**.

- Verificați pe fiecare linie că **Livrat** și **Facturat** sunt egale cu **Cantitate**.

![Comanda confirmată, cu butoanele Livrare și Facturi și cu cantitățile livrate și facturate](images/st_06_comanda.png)

- Apăsați **Facturi**.

Factura este confirmată automat și are banderola **Plătit**.

![Factura din jurnalul Facturi magazin, cu banderola Plătit și butonul Tipăriți](images/st_07_factura.png)

- Deschideți pagina **Alte informații** și verificați că **Tipărire bon** este bifat.

![Pagina Alte informații a facturii, cu Tipărire bon și Vânzare din magazin bifate](images/st_08_info.png)

## 6. Tipăriți factura

- Pe factură, apăsați **Tipăriți**.
- Dați clientului factura și bonul fiscal. Pentru deducerea TVA, clientul folosește factura.
- Transmiteți factura în RO e-Factura, în termenul legal.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Apare „Nu sunt toate produsele disponibile” | Odoo nu creează livrare, factură sau încasare. Corectați stocul sau cantitatea și reluați pasul 4. |
| Apare „Vă rog să selectați jurnalul pentru bon fiscal” | Ați bifat manual **Vânzare din magazin**. Selectați un **Tip comandă**. |
| Clientul plătește o parte în numerar și o parte cu cardul | Fereastra are un singur jurnal. Confirmați și facturați comanda, înregistrați ambele plăți, apoi apăsați **Tipărire bon fiscal** pe factură. |
| Factură încasată în numerar sau cu cardul, fără bon | Emiteți bonul imediat, în ziua încasării: apăsați **Tipărire bon fiscal** pe factura plătită integral. Pentru transferul bancar nu emiteți bon. |
| Apare „Bonul a fost deja tipărit” | Nu tipăriți a doua oară. Verificați raportul casei de marcat. |

:::{important}
Nu înregistrați încă o dată în contabilitate vânzările de pe raportul Z. Odoo le-a înregistrat deja. Păstrați raportul Z ca document justificativ. Comparați-l cu totalul din **Bonuri fiscale** plus facturile încasate cu bon în acea zi. Un bon transformat ulterior apare la data facturii.
:::

Pentru încasările în numerar, consultați **Plafoane de numerar**. Pentru clientul care nu cere factură, consultați [Vânzarea din magazin către persoane fizice cu bon fiscal (Generic)](vanzarea-din-magazin-catre-persoane-fizice-cu-bon-fiscal-generic.md). Pentru terminalul de card, consultați **Plata cu cardul și plata online la vânzare**.

**Proces:** VM001
