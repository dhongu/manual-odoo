# Bunuri primite în custodie

Bunurile primite în custodie stau în depozitul dumneavoastră, dar aparțin altei firme. Odoo le ține separat de stocul propriu, pe numele proprietarului, și nu le include în valoarea stocului.

Articolul folosește un exemplu cu 50 mp de parchet, primiți de la un furnizor pe baza unui proces-verbal.

## Înainte de a începe

- În **Inventar → Configurare → Setări**, secțiunea **Trasabilitate**, este activată opțiunea **Consignație**.
- Produsul este de tip **Bunuri** și are completat câmpul **Trasabilitate**, astfel încât stocul lui este urmărit.
- Aveți documentul de predare-primire, cu lista bunurilor și cu valoarea lor.
- Nota contabilă automată apare numai dacă funcția de custodie este instalată în baza dumneavoastră.

Conturile se aleg în **Contabilitate → Configurare → Setări**, secțiunea **România - Custodie stocuri**. Dacă lăsați câmpurile goale, Odoo folosește contul 8033 și contrapartida 803999.

![Secțiunea România - Custodie stocuri din setările aplicației Contabilitate](images/cst_01_setari.png)

## 1. Înregistrați recepția

- Deschideți **Inventar → Operații → Transferuri → Recepții** și apăsați **Nou(ă)**.
- În **Primit de la** ①, selectați firma care vă predă bunurile.
- În **Custodie** ②, selectați **Primite în custodie**.
- În **Document sursă**, introduceți numărul și data procesului-verbal.
- Adăugați produsele și cantitățile, apoi completați **Preț unitar custodie** ③ cu prețul din procesul-verbal.

![Recepția cu opțiunea Primite în custodie și cu prețul din procesul-verbal](images/cst_02_receptie.png)

Completați prețul din document, deoarece costul produsului poate fi diferit. Dacă lăsați câmpul gol, Odoo folosește costul pentru nota contabilă.

## 2. Validați recepția

- Verificați cantitățile primite, apoi apăsați **Validează**.

Odoo completează câmpul **Alocare proprietar** ② cu partenerul de pe recepție, astfel încât bunurile rămân pe numele lui. În **Notă custodie în afara bilanțului** ① găsiți nota contabilă creată.

![Recepția validată, cu nota de custodie și cu proprietarul bunurilor](images/cst_03_validat.png)

Nota înregistrează valoarea bunurilor în contul 8033, în afara bilanțului. În exemplu, 50 mp la 78 de lei înseamnă 3.900 de lei.

![Nota contabilă de custodie, cu 3.900 de lei în contul 8033](images/cst_04_nota.png)

## 3. Urmăriți bunurile din custodie

- Deschideți **Inventar → Raportare → Bunuri în custodie** pentru a vedea ce bunuri aveți și cui aparțin.

![Raportul Bunuri în custodie, cu proprietarul, produsul, locația și cantitatea](images/cst_05_raport.png)

Comparați periodic raportul cu evidența proprietarului, mai ales înainte de inventariere. La inventar, bunurile din custodie se numără separat de cele proprii. Treceți-le într-o listă de inventariere separată și trimiteți lista proprietarului.

## 4. Returnați bunurile proprietarului

Returul se face din recepția inițială, deoarece Odoo scade valoarea la prețul cu care ați primit bunurile.

- Deschideți recepția și apăsați **Retur**.

Odoo creează direct un transfer nou, în starea **Ciornă**, cu toate cantitățile pe zero.

- În coloana **Necesar** ①, introduceți cantitatea pe care o returnați.
- Apăsați **Marchează ca de făcut** ②, apoi **Validează**.

![Transferul de retur, cu 10 mp din cei 50 primiți](images/cst_06_retur.png)

Pentru a returna toate bunurile, apăsați **Retur toate** în loc să completați fiecare cantitate.

Câmpul **Notă de stornare custodie** ① arată nota care scade contul 8033. În exemplu, 10 mp la 78 de lei înseamnă 780 de lei.

![Returul validat, cu nota de stornare a custodiei](images/cst_07_stornat.png)

## 5. Cumpărați bunuri din custodie

Uneori păstrați o parte din bunuri și le cumpărați de la proprietar. Bunurile trec atunci din custodie în stocul propriu, prin două operații:

- Returnați din custodie cantitatea pe care o cumpărați, ca la pasul 4, pentru ca ea să iasă din contul 8033.
- Creați o comandă de achiziție pentru aceeași cantitate, la prețul convenit, apoi validați recepția și înregistrați factura.

Cele două transferuri înregistrează schimbarea proprietarului, chiar dacă marfa rămâne pe raft. Faceți-le în aceeași zi, ca stocul să rămână corect. Achiziția este descrisă în [Achiziție integrală produse stocabile](../achizitii/achizitie-integrala-produse-stocabile.md).

:::{important}
Nu vindeți și nu consumați bunurile înainte de a le cumpăra, decât dacă înțelegerea cu proprietarul permite. Stabiliți cu contabilul documentele necesare.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Câmpul **Custodie** nu apare pe recepție. | Funcția nu este instalată. Puteți completa doar **Alocare proprietar**, iar valoarea se înregistrează separat de contabil. |
| Produsul nu apare în nota contabilă. | Nu are nici preț de custodie, nici cost. Trimiteți contabilului procesul-verbal, ca să înregistreze nota la prețul din document. |
| Bunurile au plecat fără transfer de retur. | Faceți retur din recepție pentru cantitatea plecată. Folosiți **Stornează nota de custodie** numai dacă au plecat toate bunurile, apoi corectați stocul. |
| Recepția în custodie a fost validată fără opțiunea **Primite în custodie**. | Returnați recepția și înregistrați una nouă, cu opțiunea selectată. |

## Articole conexe

- [Bon de consum](bon-de-consum.md)
- [Inventariere](inventariere.md)

**Procese:** AC009, ST009
