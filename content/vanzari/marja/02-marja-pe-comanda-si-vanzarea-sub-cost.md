# Marja pe comandă și vânzarea sub cost

Vedeți marja în timp ce scrieți oferta. Odoo avertizează sau blochează, după modul ales în configurare.

## Înainte de a începe

- Modul și drepturile sunt descrise în [Controlul costului, marjei și profitului pe vânzări](01-controlul-marjei-prezentare-si-configurare.md).
- Fluxul comenzii este în articolul [Comandă de vânzare - livrare integrală](../comanda-de-vanzare-livrare-integrala.md).

## 1. Completați oferta

- Deschideți **Vânzări → Comenzi → Oferte** și creați o ofertă.
- Adăugați produsul, cantitatea și **Preț unitar**.

Dacă marja liniei este sub limită, Odoo colorează rândul și afișează un mesaj în capul comenzii. Mesajul apare doar pe oferte, înainte de confirmare.

În modul **Doar avertisment**, mesajul se încheie cu „Comanda poate fi confirmată.”. Nu așteptați o aprobare.

În modul **Blochează vânzarea**, fără bifa de confirmare, apare fereastra **Eroare preț!** cu textul „Nu puteți vinde sub prețul de achiziție.”.

Fereastra este un avertisment. Oferta nouă se poate salva, dar un utilizator fără drept nu o poate confirma.

![Fereastra Eroare preț!](../images/mrj_08_eroare_pret.png)

![Ofertă cu preț sub cost: mesaj în capul comenzii, rând colorat și marjă negativă în totaluri](../images/mrj_02_comanda_sub_cost.png)

Odoo compară costul și prețul în unitatea liniei, fără TVA, după discount. De exemplu, la un cost de 3 lei pe kg, o cutie de 12 kg costă 36 lei. Un preț de 30 lei pe cutie este sub cost.

## 2. Verificați marja

Numai persoanele cu drept de cost văd cifrele.

- Sub totaluri, citiți linia **Marjă**, cu suma și procentul.
- Pe linii, afișați coloanele opționale **Costul unității**, **Marja** și **Marjă (%)**, din selectorul de coloane. **Marja** și **Marjă (%)** apar sub **Preț unitar**, ca **M:** și **M%:**.

![Liniile ofertei, cu Costul unității și cu marja sub Preț unitar](../images/mrj_07_coloane_marja_kit.png)

Odoo calculează marja ca valoarea fără TVA minus costul pentru cantitatea comandată. Procentul se raportează la valoarea vânzării.

Costul liniei este cel din momentul adăugării liniei. Cu **Costul de azi pe liniile nelivrate**, apăsați **Actualizare cost** ca să îl aduceți la zi.

După livrare, Odoo ia costul din livrare, dacă **Metodă de cost** a categoriei nu este costul standard.

## 3. Confirmați comanda

- Apăsați **Confirmă**.

În modul **Doar avertisment**, Odoo scrie o singură notă în istoricul comenzii. Nota arată liniile sub limită, prețul și marja fiecăreia.

![Comanda confirmată, cu nota Vânzare sub cost - confirmată în istoric](../images/mrj_09_nota_istoric.png)

În modul **Blochează vânzarea**, Odoo verifică prețurile și la confirmare:

- fără bifa **Verifică marja doar la confirmare**, verifică liniile introduse de un utilizator fără drept;
- cu bifa, verifică toate liniile.

Un utilizator fără drept primește una dintre erorile din tabel.

Un utilizator cu drept poate confirma comanda. Odoo notează în istoric liniile verificate, de exemplu „Vânzare … sub prețul de achiziție.”.

## Restricția de modificare a prețului

Membrii grupului **Nu permite modificarea prețului în comanda de vânzare** nu pot schimba **Preț unitar** sau discountul. Câmpurile sunt doar pentru citire.

Restricția se aplică și la modificările făcute prin import sau prin alte programe. O linie nouă creată cu un preț nu este blocată.

:::{important}
Dacă un asemenea utilizator schimbă **Listă de prețuri** pe o ofertă salvată, ecranul arată prețul nou. După salvare rămâne prețul vechi. Ștergeți linia, adăugați-o din nou și verificați prețul.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| „Nu puteți vinde sub prețul de achiziție: …” | Corectați prețul. Sau cereți confirmarea unei persoane cu drept. |
| „Nu puteți vinde sub marjă: …” | Corectați prețul sau cereți schimbarea limitei. |
| „Nu puteți vinde … fără preț.” | Completați prețul. |
| Oferta s-a salvat, dar **Confirmă** este refuzat | O linie este sub cost sau sub limită. Corectați prețul sau cereți confirmarea unei persoane cu drept. |
| „Nu aveți dreptul să modificați prețul sau discountul pe liniile comenzii de vânzare.” | Păstrați prețul din lista de prețuri. |
| Preț vizibil mic, dar fără semnal | Verificați **Cost** pe produs. Costul 0 nu se semnalează. |
| Un produs nu se marchează niciodată | Unitatea liniei și unitatea produsului sunt din familii diferite. Corectați unitatea produsului. |
| Servicii și linii de transport | Odoo nu le verifică. |
| Comenzi din magazinul online și din marketplace | Odoo nu verifică prețurile. |
| Comanda s-a confirmat sub cost, deși modul este **Blochează vânzarea** | Costul a crescut după adăugarea liniei. Folosiți **Costul de azi pe liniile nelivrate**. |
| Utilizator fără drept de cost | Vede marcajul și mesajul, dar nu vede costul. |
| Companie nouă blochează comenzile | Setați **Vânzare sub cost** pe acea companie. |
