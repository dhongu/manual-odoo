# Extensii: loturi, retragerea din contract și asistența

Acest articol descrie trei extensii opționale. Fiecare apare doar dacă este instalată.

## 1. Returnați produse pe lot sau pe serie

- Deschideți **Inventar → Configurare → Setări** și activați **Loturi și numere de serie**.
- Pe fișa produsului, alegeți la **Trasabilitate** **Prin loturi** sau **Prin număr serial unic**.

Pe linia cererii, completați **Lot / serie** din lista produsului. Nu se poate crea un lot nou de aici.

![Cererea cu seria produsului în coloana Lot / serie](../images/rm_34_lot.png)

La salvare, Odoo verifică lotul față de livrarea comenzii:

- un lot al altui produs este refuzat;
- un lot livrat altui client este refuzat, iar mesajul enumeră loturile livrate;
- dacă livrarea nu este încă validată, cererea se salvează;
- pe o linie fără comandă, lotul nu se verifică față de o livrare.

La **Repune în stoc**, Odoo completează loturile pe transferul de retur. Depozitul doar validează.

**Retururi → Analiză → Produse returnate** arată lotul fiecărui produs și permite căutarea după lot.

## 2. Primiți coletul la o retragere din contract

Retragerea este declarația clientului consumator. Ea nu se aprobă și nu se refuză. Cererea de retur urmărește doar coletul.

Clientul plătește transportul de întoarcere doar dacă l-ați informat înainte de cumpărare. Altfel, îl plătiți dumneavoastră.

- Deschideți **Vânzări → Configurare → Setări**, blocul **Retragere din contract**.
- Activați **Funcția de retragere**.
- La **Execuția retragerii**, alegeți **Așteptăm coletul înapoi, cu fișă de retur**.

![Setările retragerii, cu Execuția retragerii pe Așteptăm coletul înapoi](../images/rm_30_retragere.png)

La declararea retragerii, Odoo creează singur cererea de retur. Retragerea are butonul **Colet de retur**.

Cererea pornește direct în **Așteptăm coletul**, cu rezolvarea **Returnăm banii**, motivul **Retragere în termenul legal** și taxa 0.

Clientul primește pe e-mail fișa de retur, cu un mesaj care nu vorbește despre aprobare.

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
Dacă setarea **Înregistrează notele de credit ale retururilor** este bifată, Odoo înregistrează singur nota în cazurile simple. La retragerea din toată comanda, nota rămâne în ciornă dacă transportul facturat nu este creditat. Motivul apare în istoricul cererii. Adăugați pe notă costul livrării standard înainte de înregistrare.

Dacă transportul este deja pe notă, ea se poate înregistra automat. Comparați transportul de pe notă cu livrarea standard. Dacă sumele diferă, anunțați contabilul înainte să returnați banii.
:::

Motivul rezervat retragerii nu apare în formularul din portal.

## 3. Deschideți un retur dintr-un tichet de asistență

Extensia cere aplicația **Serviciu de asistență tehnică** (Helpdesk, ediția Enterprise).

- Deschideți **Serviciu de asistență tehnică → Configurare → Echipe HelpDesk** și deschideți echipa.
- În secțiunea **După Vânzare**, bifați **Cereri de retur**.

![Echipa de asistență, cu bifa Cereri de retur](../images/rm_31_echipa.png)

Pe un tichet al echipei, cu clientul completat, apăsați **Cerere de retur**.

![Tichetul, cu butonul Cerere de retur](../images/rm_32_tichet.png)

Odoo deschide formularul nesalvat. Dacă tichetul are comandă, liniile sunt completate. Altfel, adăugați-le.

- Alegeți motivul și cantitățile, apoi salvați. Cererea primește număr abia la salvare.

![Cererea precompletată din tichet, cu comanda, tichetul și produsul](../images/rm_33_din_tichet.png)

Cererea are câmpul și butonul **Tichet**. Dacă ștergeți tichetul, cererea rămâne.

Tichetul are butonul **Retururi**. La aprobare, refuz și rezolvare, Odoo scrie rezultatul în istoricul tichetului.

Tichetul rămâne conversația cu clientul. Tot ce ține de colet se lucrează pe cererea de retur.
