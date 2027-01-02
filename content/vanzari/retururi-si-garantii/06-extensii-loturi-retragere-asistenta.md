# Extensii: loturi, retragerea din contract și asistența

Acest articol descrie trei extensii opționale. Fiecare apare doar dacă este instalată.

## 1. Returnați produse pe lot sau pe serie

- Deschideți **Inventar → Configurare → Setări** și activați **Loturi & Numere seriale**.
- Pe fișa produsului, alegeți la **Trasabilitate** **Prin loturi** sau **Prin număr serial unic**.

![Fișa produsului, cu opțiunile câmpului Trasabilitate](../images/rma_lot_04_produs_trasabilitate.png)

Pe linia cererii, completați **Lot / serie** din lista produsului. Nu se poate crea un lot nou de aici.

![Cererea cu seria produsului în coloana Lot / serie](../images/rma_lot_01_cerere_lot.png)

La salvare, Odoo verifică lotul față de livrarea comenzii:

- un lot al altui produs este refuzat;
- un lot livrat altui client este refuzat, iar mesajul enumeră loturile livrate;
- dacă livrarea nu este încă validată, cererea se salvează;
- pe o linie fără comandă, lotul nu se verifică față de o livrare.

La **Repune în stoc**, Odoo completează loturile pe transferul de retur. Depozitul doar validează.

![Operațiile detaliate ale transferului de retur, cu seria completată](../images/rma_lot_02_transfer_retur_lot.png)

**Retururi → Analiză → Produse returnate** arată lotul fiecărui produs și permite căutarea după lot.

![Lista produselor returnate, cu coloana Lot / serie](../images/rma_lot_03_produse_returnate_lot.png)

## 2. Primiți coletul la o retragere din contract

Retragerea este declarația clientului consumator. Ea nu se aprobă și nu se refuză. Cererea de retur urmărește doar coletul.

Clientul plătește transportul de întoarcere doar dacă l-ați informat înainte de cumpărare. Altfel, îl plătiți dumneavoastră.

- Deschideți **Vânzări → Configurare → Setări**, blocul **Retragere din contract**.
- Activați **Funcția de retragere**.
- La **Execuția retragerii**, alegeți **Așteptăm coletul înapoi, cu fișă de retur**.

![Setările retragerii, cu Execuția retragerii pe Așteptăm coletul înapoi](../images/rma_ret_01_setari_executie.png)

La declararea retragerii, Odoo creează singur cererea de retur. Retragerea are butonul **Colet de retur**.

![Retragerea din Vânzări, cu butonul și câmpul Colet de retur](../images/rma_ret_02_retragere_colet.png)

Cererea pornește direct în **Așteptăm coletul**, cu rezolvarea **Returnăm banii**, motivul **Retragere în termenul legal** și taxa 0.

![Cererea de retur a retragerii, în starea Așteptăm coletul](../images/rma_ret_03_cerere_asteptam_coletul.png)

Clientul primește pe e-mail fișa de retur, cu un mesaj care nu vorbește despre aprobare.

![E-mailul cu fișa de retur pentru o retragere](../images/rma_ret_04_mail_fisa_retragere.png)

Clientul fără cont deschide pagina returului din linkul **Retururile mele** al mesajului. Acolo poate scrie mesaje, de exemplu numărul de expediere. Butoanele din pagină cer autentificare.

:::{important}
Oricine are linkul poate vedea returul și poate scrie pe pagina lui.
:::

Continuați cu recepția, verificarea și **Primește și creditează**, ca la orice retur.

Dacă setarea **IBAN obligatoriu la rambursare** este bifată, cererea cere **IBAN pentru returnarea banilor** înainte de **Rezolvat**, chiar dacă banii se întorc pe card.

:::{important}
Returnați banii în cel mult 14 zile de la data la care ați primit declarația de retragere. Folosiți aceeași metodă de plată, dacă nu ați convenit alta cu clientul. Puteți aștepta până primiți produsele sau dovada că au fost trimise, dacă nu v-ați oferit să le ridicați dumneavoastră.
:::

Apoi, pe retragere, apăsați **Marchează ca rambursat**.

:::{warning}
Nu faceți de mână altă notă de credit pentru aceleași produse. La retragerea din toată comanda, clientul primește înapoi și costul livrării standard:

- Dacă setarea **Taxa de transport** este **Când s-a întors toată marfa facturată**, Odoo adaugă transportul pe notă. Dacă clientul a ales o livrare mai scumpă decât cea standard, corectați suma în ciornă.
- Dacă setarea este **Niciodată**, adăugați în ciornă costul livrării standard.
:::

:::{important}
Dacă setarea **Înregistrează notele de credit ale retururilor** este bifată, nota se poate înregistra automat, fără ciornă. Pentru retrageri, alegeți la **Taxa de transport** opțiunea **Când s-a întors toată marfa facturată**. Dacă transportul de pe nota înregistrată lipsește sau diferă de livrarea standard, anunțați contabilul înainte să returnați banii.
:::

Motivul rezervat retragerii nu apare în formularul din portal.

## 3. Deschideți un retur dintr-un tichet de asistență

Extensia cere aplicația **Serviciu de asistenta tehnica** (Helpdesk, ediția Enterprise).

- Deschideți **Serviciu de asistenta tehnica → Configurare → Echipe HelpDesk** și deschideți echipa.
- În secțiunea **După Vânzare**, bifați **Cereri de retur**.

![Echipa de asistență, cu bifa Cereri de retur](../images/rma_hd_01_echipa_bifa.png)

Pe un tichet al echipei, cu clientul completat, apăsați **Cerere de retur**.

![Tichetul, cu butonul Cerere de retur](../images/rma_hd_02_tichet_buton.png)

Odoo deschide formularul nesalvat. Dacă tichetul are comandă, liniile sunt completate. Altfel, adăugați-le.

- Alegeți motivul și cantitățile, apoi salvați. Cererea primește număr abia la salvare.

![Cererea precompletată din tichet, cu comanda, tichetul și produsul](../images/rma_hd_03_cerere_precompletata.png)

Cererea are câmpul și butonul **Tichet**. Dacă ștergeți tichetul, cererea rămâne.

![Cererea salvată, cu legătura la tichet](../images/rma_hd_04_cerere_tichet.png)

Tichetul are butonul **Retururi**. La aprobare, refuz și rezolvare, Odoo scrie rezultatul în istoricul tichetului.

![Tichetul cu butonul Retururi și mesajul de aprobare](../images/rma_hd_05_tichet_rezultat.png)

Tichetul rămâne conversația cu clientul. Tot ce ține de colet se lucrează pe cererea de retur.
