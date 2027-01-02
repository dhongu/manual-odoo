# Produse de tip serviciu

Serviciile pe care le vindeți sau le cumpărați se definesc tot ca produse, dar fără stoc. Astfel, montajul, consultanța sau transportul apar pe oferte, pe comenzi și pe facturi la fel ca bunurile.

## Înainte de a începe

- Aveți dreptul de a crea produse.
- Contabilul a stabilit cota de TVA și conturile pentru fiecare fel de serviciu.
- Ați hotărât dacă facturați serviciul la comandă sau după ce este prestat.

## 1. Pregătiți categoria serviciilor

O categorie separată ține serviciile departe de conturile de marfă.

- Deschideți **Inventar → Configurare → Produse → Categorii** și creați o categorie, de exemplu **Servicii de montaj**.
- Înlocuiți contul de venituri propus cu cel indicat de contabil, de regulă **704** pentru servicii prestate.
- Înlocuiți contul de cheltuieli, de exemplu cu **628** pentru serviciile cumpărate de la terți.

:::{important}
O categorie nouă pornește de la conturile de marfă, 707 și 607. Dacă nu le schimbați, veniturile din servicii ajung în contul mărfurilor.
:::

## 2. Creați serviciul

- Deschideți **Inventar → Produse → Produse** și apăsați **Nou(ă)**.
- Scrieți denumirea așa cum trebuie să apară pe factură.
- La **Tip produs** ①, alegeți **Service**, adică serviciu, iar câmpurile legate de stoc dispar de pe formular.
- Păstrați bifat **Vânzări** dacă vindeți serviciul și **Achiziții** dacă îl și cumpărați.

## 3. Stabiliți facturarea, prețul și taxele

- La **Politică de facturare** ②, alegeți **Cantități comandate** dacă facturați imediat după confirmarea comenzii.
- Alegeți **Cantități livrate** dacă facturați numai ce ați prestat și ați notat pe comandă.
- Completați **Preț vânzare** ③ fără TVA, dacă prețurile firmei sunt stabilite fără taxă.
- Verificați **Taxe pe vânzări** ④ și **Taxe de achiziție** ⑤. Pentru servicii, taxa are litera **S**, de exemplu **21% S**.
- Alegeți **Categorie** ⑥ și completați **Referință** ⑦ cu un cod intern, ca să găsiți serviciul mai repede.

![Un serviciu cu politica de facturare, prețul, taxele, categoria și referința](images/srv_01_general.png)

Taxele se completează singure după ce alegeți **Service**, dacă taxele implicite pentru servicii sunt stabilite în setări. Dacă apare o taxă cu litera **G**, schimbați-o.

## 4. Stabiliți controlul facturilor de furnizor

Dacă și cumpărați serviciul, Odoo compară factura furnizorului cu o cantitate de referință.

- Deschideți pagina **Achiziții** ① a serviciului.
- La **Politică control** ②, alegeți **Pe cantitățile comandate** dacă factura poate veni înainte de prestare.
- Alegeți **Pe cantitățile primite** dacă înregistrați factura numai după ce confirmați pe comandă cantitatea prestată.

![Pagina Achiziții a serviciului, cu politica de control a facturilor](images/srv_02_achizitii.png)

## 5. Verificați serviciul pe o comandă

- Creați o ofertă cu serviciul și verificați prețul și cota de TVA.
- Confirmați comanda. Pentru un serviciu, Odoo nu creează livrare din stoc.
- Creați factura în ciornă și verificați pe linie contul de venit, deoarece el vine de pe categorie.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Butonul de facturare nu apare pe comandă | Serviciul se facturează după cantitatea livrată. Completați cantitatea prestată pe linia comenzii. |
| Serviciul este prestat unei firme din alt stat | Nu schimbați taxa pe produs. Poziția fiscală a clientului o înlocuiește pe document. |
| Serviciul este transportul adăugat pe comandă | Vedeți [Calculul costului de transport](../vanzari/cost-transport.md). |
| Facturați după orele lucrate | Serviciul se leagă de proiecte și de pontaj. Opțiunile apar doar dacă aplicațiile sunt instalate. |

## Articole conexe

- [Categorii de produse](categorii-de-produse.md)
- [Comanda de vânzare servicii](../vanzari/comanda-de-vanzare-servicii.md)
- [Achiziție de servicii](../achizitii/achizitie-de-servicii.md)

**Proces:** PB006
