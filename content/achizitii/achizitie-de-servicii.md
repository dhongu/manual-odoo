# Achiziție de servicii

Acest articol descrie cumpărarea unui serviciu, de exemplu transport, montaj, consultanță sau mentenanță. Serviciile nu intră în stoc, deci comanda nu are recepție.

Fluxul folosește aplicațiile **Achiziții** și **Contabilitate**.

## Înainte de a începe

- Produsul are **Tip produs** setat pe **Serviciu** și bifa **Achiziții**.
![Fișa serviciului, cu tipul de produs, bifa Achiziții, taxa și categoria](images/ac005_01_serviciu_tip.png)

- Câmpul **Categorie** conține categoria serviciului, care stabilește contul de cheltuială.
- **Taxe de achiziție** conține taxa pentru servicii.
- În pagina **Achiziții**, câmpul **Politică control** stabilește când puteți factura.

| Politica de control | Când o folosiți | Ce se întâmplă |
|---|---|---|
| **Pe cantitățile comandate** | Preț fix sau abonament. | Puteți factura imediat după confirmare. |
| **Pe cantitățile primite** | Plată după prestare. | Completați coloana **Primit**, apoi facturați. |

![Fișa serviciului, pagina Achiziții, cu politica de control](images/ac005_02_politica_control.png)

## 1. Creați și confirmați comanda

- Deschideți **Achiziții → Comenzi → Cereri de ofertă** și apăsați **Nou(ă)**.
- Completați **Furnizor**, adăugați serviciul și completați **Cantitate** și **Preț unitar**.
- Apăsați **Confirmă comanda**.

Cererea devine **Comandă de achiziție**. Butonul **Recepție** nu apare.

![Comanda de servicii confirmată, fără recepție](images/ac005_03_comanda_confirmata.png)

## 2. Marcați serviciul prestat

Acest pas apare numai pentru politica **Pe cantitățile primite**.

- Pe linia serviciului, introduceți în coloana **Primit** cantitatea prestată, de exemplu 6.
- Salvați.

![Comanda cu cantitatea prestată în coloana Primit](images/ac005_04_cantitate_primita.png)

## 3. Creați factura

- Apăsați **Încarcă factură** pe comandă, sau folosiți **Creați facturi** din lista comenzilor.
- Completați **Data facturii** și **Referință factură**.
- Verificați coloana **Cont**: este contul de cheltuială al serviciului, nu cel de mărfuri.
- Verificați **Taxe**: este taxa pentru servicii.

![Factura furnizor pentru servicii, în ciornă](images/ac005_05_factura.png)

Variantele de creare sunt descrise în articolul [Achiziție integrală produse stocabile](achizitie-integrala-produse-stocabile.md).

## 4. Confirmați factura și verificați nota

- Apăsați **Confirmă**.
- Deschideți pagina **Elemente jurnal** și verificați conturile cu contabilul.

În exemplu, 6 transporturi a 150 lei dau: **624** debit 900 lei, **4426** debit 189 lei și **401** credit 1.089 lei.

![Elementele de jurnal ale facturii de servicii](images/ac005_06_note_contabile.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Factura nu se poate crea din comandă. | Politica este **Pe cantitățile primite**. Completați coloana **Primit**. |
| Factura propune taxa pentru bunuri. | Corectați **Taxe de achiziție** în fișa serviciului și în comenzile deschise. |
| Contul de pe factură este greșit. | Corectați categoria serviciului sau cereți contabilului contul potrivit. |
| Transportul face parte din costul mărfii. | Vedeți articolul [Adăugare cost adițional](adaugare-cost-aditional.md). |
| Serviciul este din altă țară. | De regulă, factura vine fără TVA și firma aplică taxare inversă. Cereți contabilului taxa potrivită. Nu folosiți taxa obișnuită de 21%. |
| Firma nu este plătitoare de TVA și cumpără servicii din altă țară. | Întrebați contabilul înainte de comandă. Poate fi nevoie de înregistrare specială de TVA și de plata taxei. |
| Serviciul este prestat, dar factura nu a sosit până la sfârșitul lunii. | Anunțați contabilul. Coloana **Primit** nu generează notă contabilă. |
| Factura acoperă mai multe luni. | Cereți contabilului să repartizeze cheltuiala pe luni. |

**Proces:** AC005
