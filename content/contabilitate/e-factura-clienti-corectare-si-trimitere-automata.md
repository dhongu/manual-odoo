# E-factura clienți: corectare și trimitere automată

Aici corectați o factură respinsă și aflați ce trimite Odoo singur. Trimiterea obișnuită este în [E-factura clienți](e-factura-clienti.md).

## 1. Corectați o factură respinsă

- Deschideți factura cu starea **Respins**.
- Citiți motivul în istoricul facturii.
- Dacă clientul a primit deja factura, vorbiți cu contabilul înainte de corectare.

![Factură respinsă, cu butonul Retrimite în SPV și motivul respingerii în istoric](images/efc_06_respinsa.png)

Dacă greșeala este în datele clientului:

- Corectați fișa clientului.
- Reveniți pe factură, apăsați **Trimite** și trimiteți-o din nou în SPV.

Dacă greșeala este pe factură:

- Apăsați **Resetare la Ciornă** și corectați factura.
- Confirmați factura și trimiteți-o din nou.

Nu ștergeți atașamentele, deoarece la respingere Odoo desprinde singur fișierele vechi și generează altele.

Dacă firma folosește retrimiterea din factură, apăsați **Retrimite în SPV**. Butonul trimite numai în SPV.

## 2. Deblocați o factură neindexată

Starea **Neindexat** apare când ANAF nu a răspuns cu un index. Odoo caută factura în SPV la sincronizarea următoare.

După mai mult de 3 zile, Odoo marchează factura **Respins** și cere să o duplicați.

:::{warning}
Nu duplicați factura imediat, deoarece rămân două facturi confirmate pentru aceeași vânzare.
:::

- Căutați factura în SPV.
- Dacă factura există în SPV, nu o retrimiteți și anunțați contabilul.
- Dacă factura nu există în SPV, retrimiteți aceeași factură.
- Dacă ați duplicat-o deja, anunțați contabilul.

Dacă firma folosește resetarea trimiterii:

- Verificați în SPV că factura nu există.
- Pe factură, apăsați **Resetează trimiterea SPV** și confirmați.

Odoo caută factura numai în mesajele SPV din ultima zi. Dacă o găsește, nu resetează nimic. Dacă nu o găsește, o trece în **Respins**, iar dumneavoastră o trimiteți din nou.

:::{important}
La o factură trimisă de mai mult de o zi, căutarea din Odoo nu este suficientă. Dacă nu ați verificat direct în SPV, puteți trimite factura de două ori.
:::

:::{warning}
Nu apăsați butonul imediat după trimitere, deoarece ANAF poate încă prelucra factura. Butonul nu verifică cât timp a trecut.
:::

## 3. Trimitere automată

Dacă firma folosește trimiterea automată, Odoo trimite zilnic în SPV facturile și notele de credit care îndeplinesc toate condițiile:

- sunt confirmate și nu au stare de e-Factura;
- sunt din ultimele 30 de zile, fără cele de azi;
- sunt pentru clienți din România.

Pentru un client din altă țară, întrebați contabilul dacă factura se trimite în SPV. Odoo nu o trimite automat.

:::{important}
Trimiterea automată este activă de la instalare. Corectați o factură înainte de ziua următoare.
:::

Termenul de trimitere este de 5 zile lucrătoare de la emitere, dar nu mai târziu de 5 zile lucrătoare de la data-limită de emitere. Data-limită este ziua 15 a lunii următoare livrării, prestării sau încasării avansului. Respingerea nu prelungește termenul. Verificați zilnic facturile fără stare, deoarece trimiterea automată poate trimite o factură și după termen.

Odoo reîncearcă de cel mult 3 ori o trimitere eșuată. Odoo nu retrimite singur facturile **Respins**.

După **Validat**, Odoo trimite factura pe e-mail, dacă nu a plecat deja și clientul are e-mailul ca metodă de trimitere. Administratorul oprește e-mailul cu **Trimite în SPV fără email (cron)**. Un raport al trimiterilor ajunge la adresele din **Email raport cron SPV**.

## 4. Facturați unei persoane fizice

Facturile către persoane fizice se trimit în SPV. Excepție fac bonurile fiscale care sunt facturi simplificate.

Dacă firma folosește e-Factura pentru persoane fizice și clientul vrea să fie identificat prin CNP:

- Pe fișa clientului, care este persoană și nu companie, completați **CNP (Persoană Fizică RO)**.
- Salvați. Odoo refuză un CNP greșit.

![Factura unei persoane fizice, cu avertismentul de completare a CNP-ului](images/efc_07_persoana_fizica.png)

Fără CNP, factura afișează un avertisment, dar o puteți trimite. Odoo completează atunci 13 zerouri în locul codului.

## 5. Cerințe speciale ale clientului și unități de măsură

- Dacă firma folosește reguli XML pe client, ele completează de exemplu numărul comenzii clientului. Vedeți **Contabilitate → Configurare → Facturare → Profiluri XML e-Factura**.
- O regulă obligatorie fără valoare oprește trimiterea. Mesajul numește clientul și câmpul lipsă.
- Numai utilizatorii cu dreptul **Gestiune reguli XML e-Factura** modifică regulile.
- Dacă ANAF respinge o unitate de măsură și firma folosește codurile de unitate, administratorul selectează **Cod UNECE** pe unitate.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Trimiterea automată sare o factură după 3 încercări. | Corectați cauza din istoric și trimiteți factura manual. |
| În istoric apare **Răspunsul din SPV nu a putut fi descărcat**. | Nu retrimiteți factura. Rămâne **Trimis**, iar Odoo citește din nou starea la sincronizarea următoare. Dacă mesajul se repetă, administratorul verifică tokenul ANAF. |
| Factura **Respins** nu pleacă singură. | Corectați-o și trimiteți-o manual. |
| Ați legat un mesaj de eroare SPV de factură. | Factura rămâne fără stare. Corectați-o imediat, vedeți [Mesaje SPV](mesaje-spv.md). |

**Proces:** CB001
