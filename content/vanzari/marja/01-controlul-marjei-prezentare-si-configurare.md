# Controlul costului, marjei și profitului pe vânzări

Odoo calculează marja pe comandă, dar nu oprește vânzarea sub cost. Cu funcțiile de mai jos alegeți reacția, ascundeți costul și urmăriți profitul realizat.

Articolul este pentru managerul de vânzări, pentru operatori și pentru cel care analizează profitul.

## Ce face Odoo standard și ce se adaugă

| Odoo standard | Ce se adaugă |
|---|---|
| Calculează **Marja** pe linie și pe comandă | Avertizează sau blochează vânzarea sub cost |
| Are coloanele opționale **Costul unității**, **Marja** și **Marjă (%)** | Arată aceste coloane doar persoanelor cu drept |
| Păstrează pe linie costul din momentul adăugării ei | Poate aduce la zi costul liniilor nelivrate (opțional) |
| Are măsura **Marja** în raportul **Vânzări → Raportare → Vânzări** | Adaugă **Raport analiză profit** pe facturi |
| Nu are cost total în lista de comenzi | Adaugă coloana **Costul mărfurilor** |
| Ia costul din fișa produsului pentru un kit | Adună costul componentelor kitului pe linie |
| Nu pune bonurile de casă în raportul pe facturi | Adaugă bonurile nefacturate în raportul de profit |

## Înainte de a începe

- Aveți nevoie de un administrator pentru setări și drepturi.
- Completați câmpul **Cost** pe produse, în pagina **Informații generale**. Fără cost, Odoo nu semnalează nimic.
- Stabiliți cu conducerea ce se întâmplă la o vânzare sub cost. Este o decizie a conducerii.

:::{important}
Legea (OG 99/2000, art. 17) interzice comercianților să vândă în pierdere, adică la un preț egal cu costul de achiziție sau mai mic. Există excepții, de exemplu lichidarea și soldarea. Confirmați cazurile permise cu un consultant juridic.
:::

## 1. Alegeți reacția la vânzarea sub cost

- Deschideți **Setări → Vânzări**, secțiunea **Prețuri**.
- La **Vânzare sub cost**, selectați un mod. Apoi salvați.

| Mod | Ce face Odoo | Când se potrivește |
|---|---|---|
| **Blochează vânzarea** (implicit) | refuză prețul sub cost, în momentele descrise în pasul 2 | vânzarea sub cost este o greșeală |
| **Doar avertisment** | marchează linia și lasă comanda să continue | lichidări de stoc, marfă perisabilă |
| **Fără verificare** | nu semnalează nimic | urmăriți marja doar în rapoarte |

![Setări Vânzări, secțiunea Prețuri: câmpul Vânzare sub cost pe Doar avertisment și Limită de marjă](../images/mrj_01_setari_politica.png)

:::{warning}
Modul se setează pe fiecare companie. O companie nouă pornește cu **Blochează vânzarea**.
:::

![Setările Vânzare sub cost, cu bifa Verifică marja doar la confirmare, și Costul de azi pe liniile nelivrate](../images/mrj_14_verifica_la_confirmare.png)

## 2. Stabiliți limita de marjă

- Completați **Limită de marjă (%)**, în același loc.

| Valoare | Ce semnalează Odoo |
|---|---|
| 0 | doar marjele negative |
| negativă, de exemplu −10 | pierderile mai mari de 10% |
| pozitivă, de exemplu 5 | și marjele pe plus, sub 5% |

Cu limita 0, Odoo nu semnalează vânzarea la un preț egal cu costul. Pentru a o semnala, puneți o limită pozitivă mică.

- Pentru modul **Blochează vânzarea**, puteți bifa **Verifică marja doar la confirmare**.

Momentul verificării depinde de această bifă. Tabelul este pentru un utilizator fără drept de trecere.

| Situație | Fără bifă | Cu bifă |
|---|---|---|
| Ofertă nouă, copiată sau linie nouă pe ofertă | se salvează; **Confirmă** este refuzat | se salvează; **Confirmă** este refuzat |
| Modificarea unei linii salvate | refuzată la salvare | se salvează; verificarea este la **Confirmă** |
| Linie nouă sau modificată pe o comandă confirmată | refuzată la salvare | acceptată, fără verificare |

Confirmarea compară prețul cu costul de pe linie. O scumpire a produsului după ofertă nu oprește confirmarea.

Comenzile din magazinul online și din marketplace nu se verifică.

:::{note}
Limita și bifa sunt comune tuturor companiilor. Doar modul diferă de la o companie la alta.
:::

Valoarea negativă tolerează pierderea la marcarea liniei. În modul **Blochează vânzarea**, un preț sub cost este refuzat și cu limită negativă.

## 3. Folosiți costul de azi (opțional)

Implicit, o ofertă păstrează costul din ziua în care ați adăugat linia.

- Deschideți **Setări → Vânzări**, secțiunea **Prețuri**.
- Bifați **Costul de azi pe liniile nelivrate**. Apoi salvați.

Cu bifa pusă, Odoo aduce costul la zi:

- la confirmarea comenzii, apoi verifică prețul în modul **Blochează vânzarea**;
- cu butonul **Actualizare cost** de pe comandă;
- prin acțiunea programată **Vânzări: actualizează costul liniilor nelivrate**.

Acțiunea programată este inactivă la instalare. Activați-o din **Setări → Tehnic → Automatizare → Acțiuni planificate**, în modul dezvoltator.

Acțiunea lucrează în limitele **Oferte mai noi de (zile)** (implicit 90) și **Comenzi mai noi de (zile)** (implicit 365).

Liniile livrate complet sau facturate complet nu se modifică. Un cost scris de mână se păstrează la confirmare. Butonul **Actualizare cost** îl înlocuiește.

Setarea este separată pe fiecare companie.

## 4. Acordați drepturile

- Activați modul dezvoltator.
- Deschideți **Setări → Utilizatori & Companii → Grupuri**.
- Deschideți grupul și adăugați utilizatorii în pagina **Utilizatori**.

![Grupul de drepturi, cu pagina Utilizatori](../images/mrj_06_grup_utilizatori.png)

| Grup | Ce permite | Cine îl are la început |
|---|---|---|
| **Afișează prețul de achiziție în comanda de vânzare și factura client** | vede costul și marja | administratorul |
| **Vânzare sub prețul de achiziție** | trece peste blocajul de cost | administratorul |
| **Poate vinde sub limita de marjă** | trece peste blocajul de marjă | administratorul |
| **Nu permite modificarea prețului în comanda de vânzare** | nu schimbă prețul și discountul | nimeni |
| **Poate vedea costul mărfurilor** | vede coloana **Costul mărfurilor** | nimeni |

Pentru o vânzare sub cost în modul blocat, utilizatorul are de regulă nevoie de ambele drepturi de trecere. Cu limita 0 sau pozitivă, dreptul de cost nu ajunge singur.

:::{important}
Grupul de cost ascunde cifrele pe ecranele comenzii și ale facturii. Un export le poate arăta în continuare.
:::

:::{tip}
Nu dați operatorilor dreptul de a vedea costul. Marcajul liniei nu dezvăluie costul.
:::

Pentru **Raport analiză profit** și pentru recalcularea costului, dați rolul **Administrator** pe Vânzări.

## Continuați cu

- [Marja pe comandă și vânzarea sub cost](02-marja-pe-comanda-si-vanzarea-sub-cost.md)
- [Costul mărfii pe comandă și costul kitului](03-costul-marfii-si-costul-kitului.md)
- [Costul pe factură și raportul de profit](04-costul-pe-factura-si-raportul-de-profit.md)
- [Vânzările din magazin în raportul de profit](05-vanzarile-din-magazin-in-raportul-de-profit.md)
