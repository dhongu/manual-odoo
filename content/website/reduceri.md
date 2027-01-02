# Reducerile de preț și prețul de referință pe site

Când anunțați o reducere în magazinul online, prețul tăiat nu poate fi orice preț vechi. Regula din comerțul cu amănuntul este să afișați cel mai mic preț practicat în ultimele 30 de zile dinaintea reducerii (HG 947/2000, art. 4^1). Un produs scumpit cu puțin timp înainte de reducere nu poate fi anunțat cu prețul mărit ca reper.

Odoo poate ține istoricul prețurilor pe o listă de prețuri și poate calcula singur acest preț de referință. Fără istoric, magazinul standard taie prețul de vânzare al produsului. Pentru campanii pe etape, vedeți [Campanii pe site](campanii.md).

## Înainte de a începe

- Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.
- În **Vânzări → Configurare → Setări**, bifați **Liste de prețuri**. Regulile listelor sunt descrise în [Configurare liste de preț](../vanzari/configurare-liste-de-pret.md).
- Porniți urmărirea cu cel puțin 30 de zile înainte de prima reducere. Odoo cunoaște doar prețurile înregistrate de atunci.
- În **Pagină web → Configurare → Setări**, alegeți la **Afișează prețurile produselor** valoarea **Taxe incluse**, dacă vindeți persoanelor fizice.

## 1. Porniți istoricul pe lista magazinului

Deschideți **Vânzări → Produse → Liste de prețuri** și lista folosită pe site, aici **Magazin online**.

- Bifați **Urmărește istoricul prețurilor** ① și salvați.
- Apăsați **Înregistrează prețurile acum** ②. Butonul este vizibil administratorilor și fixează punctul de plecare.
- Butonul **Istoric prețuri** ③ arată câte înregistrări are lista.

![Lista de prețuri Magazin online, cu urmărirea istoricului bifată](images/red_01_lista_urmarita.png)

De acum, Odoo înregistrează un preț doar când acesta se schimbă: imediat la schimbarea prețului de vânzare sau a unei reguli pe produs, variantă ori categorie, din oră în oră pentru regulile cu dată de început sau de sfârșit și noaptea pentru toate produsele.

## 2. Adăugați reducerea

În exemplu, cafetiera a costat 230 de lei, apoi 200 de lei din 12 decembrie, apoi s-a scumpit la 250 de lei din 22 decembrie. Pe 2 ianuarie primește o reducere de 30%. Sumele sunt fără TVA, ca prețul de vânzare din fișa produsului.

În lista de prețuri, adăugați o regulă cu **Aplică**: **Reducere**, alegeți **Produs** ①, completați **Reducere** ② și apăsați **Salvează** ③, apoi salvați lista. Prețul redus, 175 de lei, intră pe loc în istoric.

![Regula de reducere de 30% pentru cafetieră](images/red_02_regula.png)

Prețul tăiat apare pe site la regulile de tip **Reducere**, calculate din prețul de vânzare sau din altă listă. O regulă cu **Preț fixat** sau **Majorare**, ori o simplă scădere a prețului de vânzare, nu este afișată ca reducere. Toate intră însă în istoric.

## 3. Verificați prețul de referință

Pe produs, apăsați **Istoric prețuri**. Lista arată prețurile din toate listele urmărite.

![Istoricul cafetierei, cu patru prețuri](images/red_03_istoric.png)

- ① 175 de lei este prețul redus. El nu intră în calcul.
- ② 250 de lei este prețul de după scumpire.
- ③ 200 de lei este cel mai mic preț din cele 30 de zile dinaintea reducerii. Acesta este prețul de referință.
- ④ 230 de lei era în vigoare la începutul celor 30 de zile. Și un asemenea preț se ia în calcul.

Perioada se numără înapoi de la momentul în care a început prețul curent, nu de la ziua în care priviți pagina.

## 4. Verificați magazinul

Deschideți magazinul ca vizitator neautentificat. Cafetiera ① costă 211,75 lei, cu 242,00 lei tăiat: 175 și 200 de lei, fiecare cu TVA 21%. Fără istoric, magazinul ar fi tăiat 302,50 lei.

![Magazinul, cu un preț tăiat la cafetieră și fără preț tăiat la râșniță](images/red_04_magazin.png)

Râșnița ② are și ea o reducere, de 10%, dar istoricul ei nu conține niciun preț anterior. Magazinul arată doar 108,90 lei. Așa se întâmplă și în prima zi după pornirea urmăririi.

Pagina produsului arată aceleași două prețuri ①. O reducere simplă din listă nu afișează un procent; insigna cu procent apare doar în campanii. Față de prețul de referință, reducerea reală din exemplu este de 12,5%, deși regula spune 30%.

![Pagina cafetierei, cu prețul redus și prețul de referință tăiat](images/red_05_produs.png)

## 5. Verificați coșul

:::{warning}
Coșul nu folosește prețul de referință. Când opțiunea **Reduceri** este activă în setările **Vânzări**, coșul taie prețul de vânzare ①, aici 302,50 lei, în loc de 242,00 lei. Coșul anunță astfel o reducere față de un reper mai mare decât cel permis. Aplicați una dintre soluțiile de mai jos înainte de a porni reducerea.
:::

![Coșul taie prețul de vânzare, nu prețul de referință](images/red_06_cos.png)

Pentru reducerile anunțate pe site aveți două soluții:

- folosiți o [campanie](campanii.md), la care coșul nu taie niciun preț;
- debifați **Reduceri** în **Vânzări → Configurare → Setări**. Coșul arată atunci doar 211,75 lei. Astfel dispare și coloana de reducere din oferte, descrisă în [Comandă de vânzare cu reducere](../vanzari/comanda-de-vanzare-cu-reducere.md).

## 6. Liste diferite pentru grupuri de clienți

Istoricul și prețul de referință se calculează separat pentru fiecare listă de prețuri. Bifați urmărirea pe fiecare listă pe care o vede un client în magazin.

De exemplu, o listă nouă „Clienți fideli” dă 35% la cafetieră. Clientul cu această listă vede 196,63 lei, fără preț tăiat, fiindcă lista nu are încă istoric. Vizitatorii văd în continuare 211,75 lei, cu 242,00 lei tăiat.

Regula privește reducerile anunțate. Avantajele permanente de fidelitate nu intră, de regulă, sub ea, dar o reducere anunțată membrilor, da.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ieftiniți și mai mult un produs deja redus, în afara unei campanii. | Prețul redus anterior devine reper: la 40%, cafetiera costă 181,50 lei, cu 211,75 lei tăiat. Pentru reduceri în trepte, folosiți etapele unei campanii. |
| Scădeți prețul de vânzare înainte de o reducere. | Prețul scăzut intră în istoric și coboară prețul de referință. |
| Produsul are completat **Comparați cu preț**. | La o reducere din lista urmărită fără preț anterior în istoric, magazinul nu taie nici acest preț. Verificați-l la celelalte produse, fiindcă este introdus manual. |
| Vindeți produse care se deteriorează repede sau produse noi. | Perioada de 30 de zile este o singură setare pentru toată baza, iar magazinul nu afișează perioada în care s-a aplicat prețul anterior. La produsele care se deteriorează repede, reperul este cel mai mic preț din ultimele 10 zile. La cele vândute de mai puțin de 30 de zile, este cel mai mic preț de la punerea în vânzare și trebuie să afișați perioada în care s-a aplicat. Nu anunțați reducerea înainte de a face aceste corecții de mână. |
| Regula pe toate produsele nu apare în istoric. | Apăsați **Înregistrează prețurile acum** sau așteptați înregistrarea de noapte. |
| Aveți nevoie de dovada prețului de referință. | Păstrați istoricul; nu ștergeți înregistrări. |

## Articole conexe

- [Campanii pe site](campanii.md)
- [Configurare liste de preț](../vanzari/configurare-liste-de-pret.md)
- [Comandă de vânzare cu reducere](../vanzari/comanda-de-vanzare-cu-reducere.md)
- [Comandă online în calitate de client](comanda-online-in-calitate-de-client.md)
