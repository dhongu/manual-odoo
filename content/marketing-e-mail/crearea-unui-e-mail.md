# Crearea unui e-mail

Acest articol arată cum pregătiți o trimitere de e-mail către o listă, cum o testați și cum o trimiteți.

Vedeți și [documentația standard Odoo 20](https://www.odoo.com/documentation/20.0/ro/applications/marketing/email_marketing.html).

## Înainte de a începe

- Aveți o listă de e-mail cu contacte. Vedeți [Creare liste e-mail](creare-liste-e-mail.md).
- Destinatarii și-au dat acordul să primească mesajele dumneavoastră.
- Trimiterea reală cere un server de e-mail configurat de administrator.

## 1. Creați trimiterea

- Deschideți **Marketing E-mail → Corespondenta**.
- Apăsați **Nou(ă)**.

![Lista de trimiteri, cu butonul Nou(ă)](images/mem_01_corespondenta.png)

## 2. Completați subiectul și destinatarii

- În **Subiect**, scrieți textul pe care destinatarul îl vede în căsuța de e-mail.
- În **Destinatari**, selectați publicul. Valoarea implicită este **Listă de discuții**.

![Subiectul completat și lista derulantă cu tipurile de destinatari](images/mem_02_subiect_destinatari.png)

| Opțiune | Cui trimiteți |
|---|---|
| **Listă de discuții** | contactelor dintr-o listă de e-mail |
| **Contact Corespondență** | contactelor de corespondență, după un filtru |
| **Contact** | fișelor din aplicația Contacte |
| **Comandă de vânzare** | clienților din comenzi |

Apar și alte opțiuni, după aplicațiile instalate. Pentru ele, câmpul **Domeniu** filtrează destinatarii.

## 3. Alegeți lista și șablonul

- În **Liste corespondență**, selectați lista.
- În pagina **Cuprins e-mail**, apăsați un șablon.

Șablonul **Text Simplu** oferă un corp gol. Șablonul **Începe De La Zero** și celelalte au blocuri pe care le mutați și le modificați.

![Lista selectată și galeria de șabloane, cu șablonul Text Simplu încadrat](images/mem_03_sablon.png)

## 4. Scrieți conținutul

- Scrieți mesajul în corpul e-mailului. În textul simplu, tastați „/” pentru comenzi.
- Păstrați linkul **Dezabonare**, ca destinatarul să se poată dezabona.
- Apăsați **Previzualizare** ca să vedeți cum arată mesajul.

![Mesajul scris, cu linkul Dezabonare și butonul Previzualizare](images/mem_04_continut.png)

## 5. Completați setările

- Deschideți pagina **Setări**.
- Completați **Previzualizare Text**, propoziția care apare lângă subiect.
- Verificați **Trimite de la** și **Răspunde la**. Amândouă au nevoie de o adresă.
- Cu butonul **Atașamente**, adăugați fișiere.
- În **Responsabil**, selectați colegul care urmărește trimiterea.

![Pagina Setări, cu textul de previzualizare, expeditorul, adresa de răspuns, atașamentele și responsabilul](images/mem_05_setari.png)

## 6. Trimiteți un test

- Apăsați **Test**.
- În **Destinatari**, scrieți adresa dumneavoastră.
- Apăsați **Trimite test**.

:::{warning}
Testul trimite un e-mail real la adresele din câmp.
:::

![Fereastra Test mail, cu adresa completată și butonul Trimite test](images/mem_06_test.png)

## 7. Programați sau trimiteți

Pentru o trimitere la o dată viitoare:

- Apăsați **Programare**.
- În **Trimite la**, alegeți data și ora.
- Apăsați **Programare**.

![Fereastra de programare, cu data și butonul Programare](images/mem_07_programare.png)

Pentru trimiterea imediată:

- Apăsați **Trimite**.
- Citiți fereastra de confirmare.
- Apăsați **Trimite la toți** sau **Abandonează**.

:::{warning}
Un e-mail trimis nu mai poate fi retras. Verificați lista, subiectul și textul.
:::

![Fereastra de confirmare, cu butoanele Trimite la toți și Abandonează](images/mem_08_confirmare_trimitere.png)

Odoo pune mesajele în coadă și le trimite în fundal. Cât trimiterea este în coadă, o puteți anula din formular.

## 8. Urmăriți rezultatele

Lista **Corespondenta** arată coloanele **Dată**, **Subiect**, **Responsabil**, **Trimis**, **Livrat**, **Deschis(a)**, **Clic**, **Răspuns** și **Stare**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Butonul **Test** nu apare. | Alegeți un șablon și scrieți un mesaj. |
| Vreți să refolosiți un mesaj. | În meniul ⋮, selectați **Salvare ca Șablon**. |
| Trimiteți către contacte sau comenzi. | Activați **Exclude destinatarii de pe lista neagră**. |
| Vreți să comparați două variante. | În pagina **Setări**, bifați **Permite testare A / B**. |
| Trimiteți prin SMS. | Este nevoie de aplicația de marketing prin SMS. |
| Vreți să legați trimiterea de o campanie. | Activați **Campanii Corespondență**, apoi completați **Campanie** în pagina **Setări**. |

**Proces:** MKT002
