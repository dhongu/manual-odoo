# Încasarea comenzilor de vânzare

Acest articol descrie cum urmăriți banii primiți pentru o comandă de vânzare. Este util când clientul plătește înainte de livrare, prin transfer bancar, card sau la livrare.

Pe fiecare comandă vedeți suma încasată, furnizorul de plată și starea încasării. În exemplu, o comandă de 1.210,00 lei se plătește prin transfer bancar.

:::{important}
Banii primiți înainte de livrare și de factură sunt un avans de la client. Factura pentru avans se emite cel târziu în a 15-a zi a lunii următoare încasării. Dacă marfa este deja livrată, termenul se socotește de la livrare. Dacă ați emis deja factura, nu mai este nevoie de alta.
:::

Discutați cu contabilul despre factura de avans. Pașii sunt în articolul [Comandă de vânzare cu factură de avans](comanda-de-vanzare-cu-factura-de-avans.md).

## Înainte de a începe

Aveți nevoie de dreptul **Utilizator: Numai documente proprii** în Vânzări sau de un drept mai mare. Dreptul de facturare nu este necesar. Cu acest drept, confirmați încasarea doar pe comenzile dumneavoastră.

Administratorul face o singură dată configurarea:

- În **Vânzări → Configurare → Plăți**, verificați că furnizorii de plată folosiți, de exemplu **Transfer bancar**, sunt activi.
- Un furnizor arhivat se găsește cu filtrul **Arhivat**. Dezarhivați-l înainte de utilizare.
- Pentru furnizorii de plată cu cardul, verificați câmpul **Jurnal plată** de pe furnizor.

![Lista furnizorilor de plată, cu furnizorul Transfer bancar evidențiat](images/icv_07_furnizor_transfer_bancar.png)

Facturarea automată este opțională:

- În **Vânzări → Configurare → Setări**, bifați **Facturare automată**.
- Opțiunea apare doar dacă **Politică de facturare** este **Cantități comandate** și **Plata online** este activată.

![Setările din Vânzări, cu opțiunile Plata online și Facturare automată bifate](images/icv_06_setari_plata_online.png)

Cu facturarea automată, Odoo facturează comanda confirmată când se confirmă o plată. Dacă plata este parțială, Odoo creează o factură de avans.

:::{warning}
La plata integrală, Odoo emite factura întregii comenzi, chiar dacă marfa nu este livrată. Întrebați contabilul înainte de a activa opțiunea.
:::

## 1. Verificați starea încasării pe comandă

- Deschideți **Vânzări → Comenzi → Oferte** sau **Vânzări → Comenzi → Comenzi**.
- Deschideți comanda.

Sub **Termene plată** găsiți:

- **Încasare**: suma încasată, în moneda comenzii, și furnizorul de plată;
- **Stare încasare**: stadiul plății.

![Oferta cu Încasare 0,00 lei, furnizorul Transfer bancar și Stare încasare În așteptare](images/icv_01_comanda_plata_in_asteptare.png)

| Stare încasare | Ce înseamnă |
|---|---|
| **Fără** | Comanda nu are nicio plată. |
| **Inițiată** | Există o plată începută sau cu eroare. |
| **În așteptare** | Clientul a ales o plată, dar banii nu sunt confirmați. |
| **Autorizată** | Plata cu cardul este autorizată, dar neîncasată. |
| **Parțială** | S-a încasat mai puțin decât totalul comenzii. |
| **Efectuată** | S-a încasat totalul comenzii. |
| **Anulată** | Plata a fost anulată. |

Verdele arată **Efectuată**, roșul arată **Anulată**, iar portocaliul arată o plată începută sau incompletă.

Odoo calculează **Încasare** din plățile facturilor confirmate și din tranzacțiile de plată confirmate. Odoo ia valoarea cea mai mare dintre ele. Astfel, aceiași bani nu se adună de două ori.

## 2. Deschideți fereastra de confirmare

Folosiți acest pas când ați văzut banii în extras sau i-ați primit în afara unei plăți online.

- În comandă, apăsați pictograma **⋮** și selectați **Confirmă încasarea**.

![Meniul de acțiuni al comenzii, cu opțiunea Confirmă încasarea](images/icv_02_meniu_actiuni_confirma_incasarea.png)

## 3. Completați și confirmați încasarea

Dacă există o plată neconfirmată, Odoo completează singur **Tranzacție**, **Procesator încasare**, **Metodă de plată** și **Valoare**. Altfel, **Valoare** propune restul de încasat.

- Verificați **Procesator încasare**, adică furnizorul prin care au venit banii.
- În **Valoare**, introduceți suma primită efectiv.
- În **Dată încasare**, introduceți data din extras.

![Fereastra Confirmă încasarea, completată cu Transfer bancar și 1.210,00 lei](images/icv_03_wizard_confirma_incasarea.png)

:::{warning}
**Confirmă** înregistrează banii ca primiți. Odoo poate confirma oferta și poate trimite clientului un e-mail.
:::

- Apăsați **Confirmă**.

Celelalte butoane au alt efect:

- **Adaugă**: salvează plata în așteptare, de exemplu când clientul doar a anunțat plata. Mai târziu, Odoo poate marca oferta ca trimisă și poate trimite clientului un e-mail despre plata în așteptare;
- **Renunță**: închide fereastra fără modificări.

## 4. Verificați rezultatul

Comanda arată suma încasată și starea **Efectuată**. O sumă mai mică dă starea **Parțială**. Odoo scrie încasarea și data ei în istoricul comenzii.

![Comanda cu Încasare 1.210,00 lei și Stare încasare Efectuată](images/icv_04_comanda_incasata.png)

Dacă încasarea acoperă totalul sau avansul cerut pe ofertă, Odoo confirmă oferta. O confirmă și dacă oferta cere semnătură online și nu este semnată. Clientul primește atunci e-mailul de confirmare a comenzii. La o sumă mai mică, primește un e-mail despre plata confirmată și restul de plată.

- Verificați starea din partea de sus a comenzii.
- Dacă a rămas **Ofertă**, apăsați **Confirmă**.

La **Transfer bancar**, Odoo creează și plata în jurnalul de bancă, cu data din **Dată încasare**.

:::{warning}
Nu înregistrați încă o plată pe factură. Altfel, aceeași încasare apare de două ori. Anunțați contabilul, care leagă plata de extras.
:::

Dacă există o linie de extras cu aceeași referință, același partener și aceeași sumă, Odoo poate confirma singur transferul.

## 5. Urmăriți încasările în lista comenzilor

- Deschideți **Vânzări → Comenzi → Comenzi**.

Coloana **Stare încasare** este vizibilă implicit. Puteți adăuga coloana **Procesator încasare** din selectorul de coloane.

- Pentru o singură stare, apăsați unul dintre filtre: **Fără plată**, **Plată inițiată**, **Plată în așteptare** sau **Plată autorizată**.
- Alte filtre sunt **Plătită parțial**, **Plată efectuată** și **Plată anulată**.
- Pentru toate stările, selectați **Grupează după → Stare încasare**.

![Lista comenzilor grupată după Stare încasare, cu grupurile Fără, Parțială, Efectuată și În așteptare](images/icv_05_lista_grupata_stare_incasare.png)

:::{tip}
Verificați zilnic filtrele **Plată în așteptare** și **Plătită parțial**. La plata în avans, livrați doar după starea **Efectuată**.
:::

## Încasarea în numerar

Fereastra **Confirmă încasarea** nu înregistrează bani în casă.

:::{warning}
Numerarul are plafon zilnic: 5.000 lei de la o firmă și 10.000 lei de la o persoană fizică. Nu împărțiți suma în tranșe ca să evitați plafonul.
:::

- La vânzarea cu amănuntul către populație, încasarea în numerar sau cu cardul cere bon fiscal.
- La ramburs prin curier, confirmați cu contabilul cine emite documentul de încasare. Întrebați și dacă este nevoie de bon fiscal și dacă suma intră în plafonul de numerar.
- Dacă banii de la curier ajung în bancă, cu borderoul curierului, nu îi înregistrați în casă.

- Nu confirmați numerarul cu **Transfer bancar**, deoarece Odoo creează o plată în jurnalul de bancă.
- Înregistrați banii în casă, după articolul [Registrul de casă](../casierie/01-registrul-de-casa.md).

După ce plata este legată de factură, suma apare în **Încasare**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Comanda este încasată parțial și primiți restul. | Deschideți din nou **Confirmă încasarea**. Odoo propune restul și adaugă o tranzacție nouă. |
| Comanda este deja **Efectuată**. | **Valoare** propune 0. Închideți fereastra. |
| Apare „Introduceți suma încasată.”. | Completați **Valoare** cu suma primită. |
| Apare „Valoarea trebuie să fie pozitivă”. | Introduceți o sumă pozitivă. Returul de bani se face din factură. |
| Apare „Comanda are o plată autorizată (…)”. | Capturați sau anulați plata din contul furnizorului de plată. |
| Apare „Tranzacția … nu mai așteaptă plata.”. | Închideți fereastra și deschideți-o din nou. |
| Nu vedeți comanda sau apare o eroare de acces. | Comanda este a altui vânzător. Cereți-i lui sau unui utilizator cu **Utilizator: Toate documentele**. |
| Comanda este **Efectuată**, dar nu are plată în contabilitate. | Furnizorul nu are metodă de plată pe jurnal. Cereți contabilului să înregistreze plata. |
