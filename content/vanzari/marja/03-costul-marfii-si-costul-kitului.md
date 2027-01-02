# Costul mărfii pe comandă și costul kitului

Urmăriți costul mărfii pe fiecare comandă, direct din listă. Pentru produsele vândute ca set, costul se adună din componente.

## Înainte de a începe

- Pentru coloana de cost, aveți nevoie de grupul **Poate vedea costul mărfurilor**.
- Completați **Cost** pe fiecare produs și pe fiecare componentă.

## 1. Citiți costul în listă

- Deschideți **Vânzări → Comenzi → Comenzi** sau **Oferte**.
- Citiți coloana **Costul mărfurilor** și totalul **Total cost al mărfurilor**, la baza listei.

![Lista de comenzi, cu coloana Costul mărfurilor și totalul ei](../images/mrj_10_lista_costul_marfurilor.png)

Odoo calculează suma la confirmarea comenzii. Înmulțește **Cost** din fișa produsului cu cantitatea comandată, în unitatea și moneda comenzii.

O ofertă neconfirmată are cost 0. O modificare ulterioară a comenzii sau a costului nu schimbă suma. Suma este o valoare de analiză. Nu este costul înregistrat în contabilitate la livrare.

:::{important}
Această coloană ia **Cost** din fișa produsului, și pentru kituri. Nu adună componentele. Dacă kitul nu are **Cost** completat, coloana nu include costul lui.
:::

## 2. Recalculați costul (administrator)

- Selectați o comandă în listă.
- Apăsați **Acțiuni → Calculează costul mărfurilor**.

![Lista de comenzi, cu acțiunea Calculează costul mărfurilor](../images/mrj_11_actiune_calcul_cost.png)

:::{important}
Acțiunea recalculează toate comenzile confirmate, nu doar pe cele selectate. Ea suprascrie costul din momentul confirmării, cu costul curent.
:::

Folosiți acțiunea pentru comenzile confirmate înainte de instalarea funcției.

## 3. Definiți kitul

- Deschideți **Producție → Produse → Liste de materiale** și creați o listă.
- Alegeți produsul, apoi setați **Tip LdM** pe **Set**.
- Adăugați componentele și cantitățile, apoi salvați.

![Lista de materiale de tip Set, cu două componente](../images/mrj_12_lista_materiale_set.png)

Puteți defini lista pe o variantă sau pe produsul întreg. Odoo caută întâi lista variantei, apoi lista comună fără variantă. O listă a altei variante nu se folosește.

## 4. Vindeți kitul

- Adăugați kitul pe o ofertă.
- Afișați coloanele **Costul unității**, **Marja** și **Marjă (%)**, din selectorul de coloane.

**Costul unității** este suma costurilor componentelor, după cantitățile din listă. De exemplu, o componentă de 10 lei și două de 20 lei dau un cost de 50 lei.

![Oferta cu un kit: Costul unității este 50 de lei](../images/mrj_07_coloane_marja_kit.png)

După confirmare și livrare, costul liniei depinde de **Metodă de cost** a categoriei kitului:

| Situație | FIFO sau cost mediu | Cost standard |
|---|---|---|
| Comandă nelivrată | costul componentelor | costul de pe ofertă |
| Livrare parțială | partea livrată cu costul din livrare, restul cu costul componentelor | costul de pe ofertă |
| Livrare completă | costul din livrare | costul de pe ofertă |

Un kit aflat în alt kit se calculează tot din componentele lui.

Până la livrare, costul este o estimare. El poate diferi de costul contabil al componentelor livrate.

Odoo convertește costul în unitatea și moneda liniei. Dacă folosiți controlul marjei, aceste coloane le vede doar grupul de cost.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Costul kitului este 0 | Completați **Cost** la componente. |
| Schimbați costul unei componente | Adăugați kitul pe o linie nouă și ștergeți linia veche. Cu **Costul de azi pe liniile nelivrate**, apăsați **Actualizare cost**. |
| Costul liniei este cel din fișa kitului | Verificați că lista are tipul **Set** pe varianta vândută sau pe produs. |
| Lista are tipul **Fabrică acest produs** | Produsul are cost propriu. Componentele nu se adună. |
| Coloana **Costul mărfurilor** lipsește | Cereți grupul **Poate vedea costul mărfurilor** sau reafișați coloana din selector. |
| Acțiunea de recalculare lipsește | Doar un administrator de sistem o poate rula. |
