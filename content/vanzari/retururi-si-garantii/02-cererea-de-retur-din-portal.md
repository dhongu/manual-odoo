# Cererea de retur din contul clientului

Clientul cere returul sau garanția din contul lui de pe site, în trei pași pe aceeași pagină.

## 1. Clientul deschide formularul

Clientul are trei căi:

- cardul **Retururi și garanții** din **Contul meu**, apoi **Cerere nouă**;
- meniul contului, opțiunea **Cere retur sau garanție**;
- butonul **Cere retur sau garanție pentru un produs**, de pe pagina unei comenzi confirmate.

![Contul meu al clientului, cu cardul Retururi și garanții evidențiat](../images/rma_01_portal_cont.png)

![Pagina unei comenzi din portal, cu butonul Cere retur sau garanție pentru un produs](../images/rma_02_portal_buton_comanda.png)

Meniul contului mai are opțiunea **Retururile mele**, cu lista cererilor. Butonul de pe comandă păstrează comanda, dar clientul alege întâi ce s-a întâmplat. Dacă comanda este în afara termenului pentru tipul ales, apare lista comenzilor.

## 2. Clientul alege ce s-a întâmplat

- Clientul alege **Produsul s-a stricat**, **Nu e produsul potrivit** sau **Vreau să renunț la el**.
- Sub fiecare opțiune vede cine plătește transportul, ce taxă se poate reține și motivele incluse.

![Primul pas al formularului, cu trei opțiuni și regulile fiecăreia](../images/rma_03_portal_tip_cerere.png)

## 3. Clientul alege comanda

Odoo afișează doar comenzile confirmate ale clientului și ale firmei lui, din fereastra de eligibilitate.

![Al doilea pas, cu lista comenzilor eligibile](../images/rma_04_portal_comanda.png)

## 4. Clientul completează produsele și trimite cererea

- Clientul bifează produsele și completează **Cantitate**, **Motiv** și **Descrie pe scurt ce nu merge**.
- Adaugă **Poze cu problema** și un număr în **Telefon**, valabil doar pentru cererea aceasta.
- Apasă **Trimite cererea**.

![Al treilea pas, cu produsul, cantitatea, motivul, pozele și telefonul](../images/rma_05_portal_produse.png)

Reguli pe care formularul le aplică:

- Cantitatea nu poate depăși cantitatea cumpărată, minus ce s-a cerut deja.
- La garanție, clientul scrie la fiecare produs bifat ce nu merge.
- La motivele care cer poze, cererea nu pleacă fără cel puțin o poză.
- Se pot atașa cel mult 8 poze, de cel mult 10 MB fiecare.

![Formularul oprit, fiindcă motivul ales cere poze](../images/rma_05a_portal_fara_poze.png)

La **Nu e produsul potrivit** și **Vreau să renunț la el**, formularul are și câmpul **IBAN pentru banii înapoi**. Câmpul este opțional, iar Odoo respinge un IBAN greșit.

![Formularul cu câmpul IBAN pentru banii înapoi](../images/rma_05b_portal_iban.png)

## 5. Clientul urmărește cererea

Pagina cererii arată etapele. Cât timp cererea este trimisă, clientul vede că nu trebuie să trimită încă coletul.

![Pagina cererii trimise, cu etapele și mesajul de a nu trimite încă coletul](../images/rma_06_portal_trimis.png)

Clientul poate scrie mesaje pe pagina cererii. Vede doar cererile lui și ale firmei lui.

## Cazuri speciale

| Situație | Ce se întâmplă |
|---|---|
| Comanda nu are produse de returnat | clientul alege altă comandă sau vă scrie |
| Comanda vine dintr-un marketplace, cu modulul de legătură instalat | clientul cere returul în contul de marketplace |

Următorul articol: [Aprobarea cererii și trimiterea coletului](03-aprobarea-si-trimiterea-coletului.md).

**Proces:** VZ025
