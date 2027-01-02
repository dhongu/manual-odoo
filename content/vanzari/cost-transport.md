# Calculul costului de transport

Metoda de livrare adaugă transportul pe comandă, cu un preț calculat după reguli stabilite de firmă. Costul poate fi fix, poate depinde de greutate și de valoare sau de categoria produselor din magazinul online.

## Înainte de a începe

- Opțiunea **Metode de livrare** este bifată în **Inventar → Configurare → Setări**.
- Produsele au greutatea completată, dacă prețul transportului depinde de ea.
- Contabilul a stabilit contul și cota de TVA pentru transportul facturat clienților.
- Aveți dreptul **Administrator** în aplicația **Vânzări** sau **Inventar**.

## 1. Pregătiți categoria și serviciul de transport

Transportul apare pe factură ca un serviciu, deci are nevoie de un produs propriu.

- Deschideți **Inventar → Configurare → Produse → Categorii** și creați categoria **Servicii transport**.
- Completați contul de venituri și contul de cheltuieli indicate de contabil, de exemplu **704** și **624**.
- Creați un produs de tip **Serviciu**, de exemplu **Transport marfă**, și alegeți categoria de mai sus.
- Alegeți taxa de vânzare stabilită de contabil. Transportul facturat odată cu marfa urmează de regulă cota mărfii.

Dacă pe aceeași factură sunt produse cu 21% și cu 11%, contabilul stabilește cum se împarte transportul.

## 2. Creați metoda de livrare

- Deschideți **Vânzări → Configurare → Comenzi de vânzare → Metode de livrare** și apăsați **Nou(ă)**.
- Scrieți denumirea pe care o vor vedea operatorii și clienții.
- La **Furnizor** ①, alegeți cum se calculează prețul:
  - **Preț fixat**: aceeași sumă la fiecare comandă;
  - **Bazat pe reguli**: prețul depinde de greutate, volum, valoare sau cantitate.
- La **Livrare produs** ②, alegeți serviciul de transport creat mai sus.

La **Preț fixat**, completați suma cerută la fiecare comandă. Dacă oferiți transport gratuit la comenzile mari, bifați **Gratuit dacă valoarea comenzii este mai mare** și scrieți pragul.

## 3. Adăugați regulile de preț

Fiecare regulă are o condiție și un preț, iar Odoo le citește de sus în jos și o aplică pe prima care se potrivește.

- Pe pagina **Prețuri** ③, apăsați **Adăugă o linie**.
- Alegeți condiția, de exemplu greutatea de cel mult 50 kg, apoi prețul de bază.
- Dacă prețul crește cu greutatea, completați și prețul pe kilogram.
- Adăugați la sfârșit o regulă pentru valorile mari, astfel încât orice comandă să aibă un preț.

![Metoda de livrare bazată pe reguli, cu două praguri de greutate](images/trp_01_reguli.png)

În exemplu, până la 50 kg transportul costă 30 de lei. Peste 50 kg se adaugă 0,80 lei pentru fiecare kilogram din greutatea totală.

## 4. Limitați metoda, dacă este nevoie

- Pe pagina **Disponibilitate**, alegeți țările, județele sau codurile poștale în care livrați.
- Completați masa sau volumul maxim pe care îl poate transporta mașina.

Metoda apare numai la comenzile care respectă toate condițiile.

## 5. Adăugați transportul pe comandă

- Deschideți oferta și completați toate produsele, apoi apăsați **Adăugați transportul**.
- Alegeți metoda ① și verificați greutatea totală ②.
- Verificați costul calculat ③ și apăsați **Adaugă** ④.

![Fereastra de adăugare a transportului, cu metoda, greutatea și costul](images/trp_02_asistent.png)

Pentru 63 kg, costul este de 30 + 63 × 0,80 = 80,40 lei. El apare ca o linie separată pe ofertă ①.

![Oferta cu linia de transport adăugată](images/trp_03_linie.png)

:::{important}
Linia nu se recalculează singură după ce schimbați produsele. Apăsați **Actualizare cost livrare** înainte de a trimite oferta.
:::

## 6. Stabiliți tarife pe categorie pentru magazinul online

Mobila și electronicele se transportă diferit, așa că pot avea tarife diferite în magazinul online, printr-o funcție suplimentară.

- Creați o metodă și alegeți **Tarif pe categorie de produs (site)** la **Furnizor** ①.
- Completați **Tarif implicit** ②, folosit când niciun tarif nu se potrivește.
- La **Cost manevrare** ③, scrieți suma cerută pentru manevrare sau **0** dacă nu o oferiți.
- Apăsați **Adăugă o linie** ④, alegeți categoriile de pe site și prețul lor.

![Metoda cu tarife pe categorie, tariful implicit și costul de manevrare](images/trp_04_categorie.png)

Dacă în coș sunt produse din mai multe categorii, se aplică cel mai mare tarif, nu suma lor. În exemplu, un monitor și două scaune au transportul de 120 de lei.

Categoriile folosite aici sunt cele de pe site, nu categoriile contabile ale produselor. După verificare, publicați metoda pentru ca ea să apară în magazin.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Metoda nu apare pe comandă | Comanda nu respectă condițiile de pe pagina **Disponibilitate**. Verificați adresa și greutatea. |
| Costul este 0 sau prea mic | Lipsește greutatea de pe produse. Completați-o și actualizați costul. |
| Prețul depinde de distanță | Calculul pe kilometri folosește un serviciu extern de hărți și se configurează cu echipa de implementare. |
| Livrați prin curier | Vedeți [Generare AWB curieri: configurare](generare-awb-curieri-configurare.md). |
| Transportul este inclus în prețul mărfii | Nu adăugați metoda pe comandă sau folosiți una cu prețul 0. |

## Articole conexe

- [Produse de tip serviciu](../inventar/produs-serviciu.md)
- [Comanda de vânzare cu livrare integrală](comanda-de-vanzare-livrare-integrala.md)

**Procese:** PB009, PB014
