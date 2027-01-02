# Vânzarea din magazin către persoane fizice cu bon fiscal (Generic)

Vindeți la tejghea unui client care nu cere factură. Odoo livrează marfa, înregistrează încasarea și trimite bonul la casa de marcat, pe clientul **Generic**.

## Înainte de a începe

- Jurnalul **Bonuri fiscale** este un jurnal de vânzări cu bifa **Bon fiscal**.
- Jurnalul de numerar și jurnalul de bancă sunt configurate ca în [Vânzarea din magazin cu factură și bon fiscal](vanzarea-din-magazin-cu-factura-si-bon-fiscal.md).
- La **Vânzări → Configurare → Setări**, secțiunea **Facturare**, câmpul **Partener generic** are clientul **Generic**.
- Tipul de comandă **Vânzare cu bon fiscal** completează clientul, jurnalul și cele două bife.

Tipul de comandă se definește în **Vânzări → Configurare → Tipuri comandă**.

![Tipul de comandă Vânzare cu bon fiscal, cu valorile implicite pentru client, jurnal și cele două bife](images/pf_00_tip_comanda.png)

:::{important}
Nu modificați datele clientului **Generic**. Orice modificare poate altera înregistrările contabile. Administratorul poate bifa în setări **Protejează partenerul generic**.
:::

## 1. Creați oferta

- Deschideți **Vânzări → Comenzi → Oferte**.
- Apăsați **Nou(ă)**.

## 2. Selectați tipul comenzii

- La **Tip comandă**, selectați **Vânzare cu bon fiscal**.

Odoo completează clientul **Generic** și bifează **Vânzare din magazin** și **Vânzare fără factură**. Apare banda galbenă **Vânzare din magazin doar cu bon fiscal**.

## 3. Adăugați produsele

- Apăsați **Adaugă linie**, apoi selectați produsul și completați cantitatea.
- Salvați oferta.

![Oferta pentru clientul Generic, cu banda galbenă, cele două bife și butonul Vânzare din magazin](images/pf_01_oferta.png)

## 4. Încasați și tipăriți bonul

- Apăsați **Vânzare din magazin**.
- La **Jurnal încasare**, selectați jurnalul de numerar sau de bancă.
- Verificați **Valoare** cu suma primită.
- Apăsați **Tipărire**.

![Fereastra Confirmă vanzarea, cu jurnalul Casa magazin și butonul Tipărire](images/pf_02_confirma_vanzarea.png)

Odoo confirmă comanda, validează livrarea, înregistrează încasarea și trimite bonul la casa de marcat. În funcție de configurare, Odoo descarcă un fișier de comandă în locul trimiterii directe.

## 5. Verificați bonul

- În comandă, apăsați **Facturi**.

Documentul are tipul **Chitanță vânzări**, jurnalul **Bonuri fiscale** și banderola **Plătit**.

![Bonul cu tipul Chitanță vânzări, clientul Generic, jurnalul Bonuri fiscale și butonul Bon în factură](images/pf_03_bon.png)

## 6. Transformați bonul în factură, dacă clientul cere

- Pe bon, apăsați **Bon în factură** și confirmați întrebarea.
- În fereastra **Receipt to Invoice**, selectați la **Jurnal** un jurnal fără bifa **Bon fiscal**, de exemplu **Vânzări**.
- La **Dată**, lăsați data de azi. Transformarea merge numai în luna bonului.
- Apăsați **Transformă**.

![Fereastra de transformare a bonului, cu jurnalul Vânzări, data și butonul Transformă](images/pf_04_bon_in_factura.png)

Odoo creează factura în ciornă, cu mențiunea „Conform bon fiscal nr. …”, și anulează documentul **Chitanță vânzări**. Bonul fiscal de la casă rămâne valabil și rămâne în raportul Z. Nu emiteți alt bon.

- La **Client**, înlocuiți **Generic** cu clientul real.
- În mențiune, Odoo scrie numărul documentului din Odoo. Înlocuiți-l cu numărul și data de pe bonul fiscal.
- Apăsați **Confirmă**.

Factura preia încasarea bonului și apare **Plătit**. Odoo mută suma de pe clientul **Generic** pe clientul facturii, printr-o notă în jurnalul **Diverse operații**.

![Factura din bon, pe clientul Client Angro Demo SRL, cu mențiunea bonului și banderola Plătit](images/pf_05_factura_din_bon.png)

- Transmiteți factura în RO e-Factura, în termenul legal.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Apare „Nu sunt toate produsele disponibile” | Odoo nu creează livrare, bon sau încasare. Corectați stocul sau cantitatea și reluați pasul 4. |
| La factură apare „… nu poate fi validată: „Generic” este partenerul generic …” | Setați clientul real pe factură, apoi confirmați. |
| Apare „Bonul … are data …, într-o altă lună decât data facturii …” | Nu schimbați data facturii ca să treacă de mesaj. Cereți contabilului să emită factura. |

![Mesajul Nu sunt toate produsele disponibile](images/pf_06_stoc_insuficient.png)

:::{important}
Nu înregistrați încă o dată în contabilitate vânzările de pe raportul Z. Odoo le-a înregistrat deja. Păstrați raportul Z ca document justificativ și verificați că totalul zilei este același.
:::

Pentru clientul care cere factură de la început, consultați [Vânzarea din magazin cu factură și bon fiscal](vanzarea-din-magazin-cu-factura-si-bon-fiscal.md). Pentru încasările în numerar, consultați **Plafoane de numerar**.

**Proces:** VM002
