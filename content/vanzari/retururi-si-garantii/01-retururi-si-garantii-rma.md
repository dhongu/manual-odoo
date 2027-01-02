# Retururi și garanții (RMA)

Cu **Retururi și garanții**, clientul cere singur, din contul lui de pe site, returul sau garanția unui produs. Echipa primește cererea în Odoo și o aprobă sau o refuză.

Apoi echipa recepționează coletul, verifică marfa și decide ce se întâmplă cu ea. Politica de retur se configurează pe fiecare motiv de retur și se aplică automat.

Returul comercial și garanția **nu** sunt același lucru cu retragerea legală în 14 zile. Retragerea nu are aprobare și se gestionează separat.

Termenul de retragere curge de la primirea coletului și se aplică la vânzările către consumatori la distanță și în afara spațiilor comerciale. Legea prevede și excepții. Termenul se prelungește dacă nu ați informat consumatorul. Nu tratați o retragere ca retur excepțional cu taxă.

## Înainte de a începe

- Pentru setări, aveți nevoie de un administrator.
- Pentru motivele de retur, aveți nevoie de dreptul **Responsabil** la **Retururi și garanții**.
- Completați adresa și e-mailul firmei. Fișa de retur tipărește adresa unde clientul trimite coletul.

## 1. Stabiliți accesul și termenele

- Deschideți **Vânzări → Configurare → Setări**, blocul **Retururi și garanții**.
- Verificați valorile din tabel și salvați.

| Setare | Ce face | Valoare inițială |
|---|---|---|
| **Toți utilizatorii interni lucrează cu retururi** | toți colegii interni, inclusiv cei noi, lucrează cu retururi | bifată |
| **Responsabil implicit** | preia cererile a căror comandă nu are agent de vânzări | necompletat |
| **Termen de garanție (luni)** | cât timp după comandă clientul poate cere garanție | 24 |
| **Termen de retur (zile)** | cât timp după comandă clientul poate cere retur sau înlocuire | 14 |
| **Răspundem în (zile lucrătoare)** | termenul de răspuns promis clientului | 1 |
| **Verificăm în (zile lucrătoare)** | termenul de verificare promis după primirea coletului | 0 |

![Blocul Retururi și garanții din setări, cu accesul colegilor, responsabilul implicit, fereastra de eligibilitate și termenele promise](../images/rm_18_setari.png)

- La termenele de eligibilitate, valoarea 0 înseamnă fără limită.
- La termenele promise, valoarea 0 înseamnă că nu promiteți niciun termen.
- Termenele de eligibilitate se numără de la data comenzii.

Pentru consumatori, garanția legală pentru produse noi este de regulă de 2 ani de la livrare (OUG 140/2021). Odoo numără de la data comenzii. Setați un termen mai lung, de exemplu 25 de luni, ca să acoperiți durata livrării.

Dacă debifați accesul pentru toți, acordați dreptul **Utilizator** sau **Responsabil** la **Retururi și garanții** pe fișa fiecărui utilizator.

**Responsabil** permite în plus configurarea motivelor, a etichetelor și a motivelor de închidere. Numai el poate șterge cereri.

## 2. Configurați motivele de retur

- Deschideți **Retururi → Configurare → Motive de retur**.
- Modificați lista direct în rând. Odoo livrează motive pe trei categorii: garanție, comandă sau identificare și retur excepțional.

| Coloană | Ce stabilește |
|---|---|
| **Taxă min (%)**, **Taxă propusă (%)**, **Taxă max (%)** | intervalul taxei de manipulare și valoarea pusă automat pe linie |
| **Poze sau video obligatorii** | fără poze, clientul nu poate trimite cererea |
| **Transportul de retur îl plătim noi** | clientul vede acest lucru în formular și pe fișă |
| **Explicație pentru client** | textul afișat sub motiv, în portal |
| **Doar pentru colegi** | motivul nu apare în portal |

Taxa de pe o linie se poate modifica doar în intervalul motivului.

![Lista Motive de retur, cu cele trei categorii desfășurate](../images/rm_20_motive.png)

:::{important}
La garanția legală a consumatorilor, repararea și înlocuirea sunt gratuite, inclusiv transportul. Lăsați taxa 0 pe motivele de garanție și bifați **Transportul de retur îl plătim noi**.
:::

:::{important}
Motivul **M-am răzgândit** vine cu taxă minimă de 10%. Dacă un consumator cere returul în termenul legal, tratați cererea ca retragere, fără taxă.
:::

Opțional, completați **Retururi → Configurare → Etichete** și **Motive de închidere**, pentru raportare.

## 3. Excludeți produsele care nu se pot returna

- Deschideți fișa produsului, pagina **Vânzări**, grupul **Retururi**, și bifați **Nu se poate returna**.

![Fișa produsului, cu bifa Nu se poate returna](../images/rm_21_produs.png)

- Pentru o categorie întreagă, bifați același câmp pe categoria de produs.

Produsele bifate, serviciile și linia de transport a comenzii nu apar în formularul clientului.

## 4. Completați marfa defectă și taxa de manipulare

- În blocul **Retururi și garanții**, completați **Marfă defectă** cu o locație internă. Alegeți o locație lângă stocul depozitului, nu sub el.
- Fără această locație, marfa defectă nu intră în stoc. Contabilul trebuie atunci să înregistreze separat marfa care a redevenit a firmei.
- La **Motiv obligatoriu**, lăsați bifa dacă doriți ca fiecare linie să aibă un motiv.
- La **Factura taxei de manipulare**, alegeți **Produs pentru taxa de manipulare**. Produsul este un serviciu.

Dacă o cerere reține o taxă și produsul nu este setat, Odoo nu face nota de credit. Contul și TVA-ul taxei depind de clauza din termenii comerciali. Stabiliți-le cu contabilul înainte de prima cerere cu taxă.

E-mailurile de aprobare, refuz și rezolvare se pot adapta din **Setări → Tehnic → Șabloane e-mail**. Trimiteți apoi un mesaj de test.

## Continuați cu

1. [Cererea de retur din contul clientului](02-cererea-de-retur-din-portal.md)
2. [Aprobarea cererii și trimiterea coletului](03-aprobarea-si-trimiterea-coletului.md)
3. [Recepția coletului și verificarea produselor](04-receptia-si-verificarea.md)
4. [Rezolvarea și închiderea cererii](05-rezolvarea-si-inchiderea.md)
5. [Extensii: loturi, retragerea din contract și asistența](06-extensii-loturi-retragere-asistenta.md)
