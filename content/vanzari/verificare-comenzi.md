# Verificarea comenzilor înainte de procesare

Unele comenzi nu trebuie procesate fără o verificare, de exemplu la un ramburs mare. Odoo reține comanda și arată motivul, iar un utilizator aprobă.

Articolul este pentru operatorul de comenzi, pentru responsabilul de vânzări și pentru gestionarul de depozit. Verificarea nu generează note contabile.

## Ce funcții aveți

| Funcție | Ce face | Cu ce există |
|---|---|---|
| Verificarea comenzii | Arată motivele și le aprobați. Poate opri butonul **Confirmă** din formular. | Doar cu modulul Terrabit pentru verificarea comenzilor. |
| Reținerea livrării | Blochează livrarea cât timp un motiv este deschis. | Doar cu modulul Terrabit pentru livrări reținute. |
| Verificarea la curierat | Judecă rambursul după suma de încasat și arată motivul la expediere. | Doar cu modulul Terrabit pentru verificarea la curierat. |

:::{important}
Fără reținerea livrării, motivele de dinaintea livrării sunt doar un semnal. Livrarea poate fi validată.
:::

Butoanele **Amână** și **Eliberează** sunt descrise în articolul [Amânarea livrării până la încasare](amanare-livrare.md).

## Înainte de a începe

- Pentru reguli, aveți nevoie de drepturi de administrator în **Vânzări**.
- Pentru aprobare, aveți nevoie de drepturi de utilizator în **Vânzări**.
- Unele reguli cer și grupul **Aprobă comenzile reținute**. Administratorii de vânzări îl au automat.

## 1. Activați regulile

- Deschideți **Vânzări → Configurare → Reguli de verificare comenzi**.
- La fiecare regulă dorită, porniți comutatorul **Activ**.

| Regulă | Reține comanda când | Oprește |
|---|---|---|
| **Fereastră de așteptare după plasarea comenzii** | Nu au trecut cele 15 minute. | confirmarea |
| **Ramburs mare** | Rambursul depășește 3.500. | livrarea |
| **Plată online nefinalizată** | Plata începută nu este încheiată. | livrarea |
| **Adresă de livrare incompletă** | Lipsește localitatea, codul poștal sau telefonul. | livrarea |
| **Ridicare la comandă online** | O comandă online cere ridicare personală. | livrarea |
| **Produs de expediat separat, comandat cu alte produse** | Produsul marcat apare lângă alte bunuri. | livrarea |

Aceste șase reguli sunt oprite la instalare. Pragul, minutele și **Grup de aprobare** se modifică în listă.

![Lista regulilor de verificare, cu poarta, tipul, pragul de ramburs și grupul de aprobare](images/vco_01_reguli.png)

Un motiv de tip **Temporar** dispare singur, odată cu condiția. Un motiv de tip **Aprobare manuală** așteaptă un utilizator, iar plata nefinalizată ajunge aici după 120 de minute.

:::{important}
Pragul de 3.500 este o regulă internă de verificare, nu un plafon legal. Aprobarea în Odoo nu schimbă regulile privind încasările în numerar. Pentru plafonul de numerar la ramburs, confirmați cu contabilul.
:::

## 2. Marcați metodele și produsele

- Pentru ridicare personală, deschideți **Vânzări → Configurare → Livrări** și deschideți metoda.
- Bifați **Ridicare de către client**.

![Metoda de livrare Ridicare din magazin, cu bifa Ridicare de către client](images/vco_02_metoda_ridicare.png)

- Pentru un produs cu colet propriu, deschideți produsul.
- În pagina **Informații generale**, bifați **Se expediază în colet separat**.

![Fișa produsului Topper lână, cu bifa Se expediază în colet separat](images/vco_03_produs_colet_separat.png)

## 3. Citiți motivele pe comandă

Odoo verifică regulile când creați sau modificați comanda și când se schimbă starea plății.

- Deschideți comanda.
- Citiți banda **Reținută pentru verificare** sau **În așteptare, se reverifică automat**.

Butonul **Verificări** arată toate motivele, cu starea **Deschis**, **Rezolvat** sau **Aprobat**.

![Comandă confirmată, reținută pentru ramburs mare](images/vco_04_comanda_retinuta.png)

## 4. Aprobați motivele

**Cine face pasul:** operatorul de comenzi sau responsabilul de vânzări.

- Verificați fiecare motiv, de exemplu sunați clientul.
- Apăsați **Aprobă** lângă motiv.

Pentru toate motivele odată, apăsați **Aprobă verificările**, completați **Notă** și apăsați **Aprobă**.

:::{important}
Și un motiv temporar poate fi aprobat. La motivele de plată, verificați întâi că banii au ajuns.
:::

Odoo salvează cine a aprobat și când. Dacă suma verificată se schimbă, motivul se deschide din nou.

![Lista motivelor unei comenzi, cu un motiv aprobat și unul deschis](images/vco_06_istoric.png)

## 5. Confirmați o ofertă reținută

- Pe ofertă, apăsați **Confirmă**.

Dacă puteți aproba motivele, se deschide fereastra **Confirmă comanda reținută**. Apăsați **Aprobă**, iar Odoo confirmă oferta. Altfel, Odoo afișează lista motivelor și oferta rămâne neconfirmată.

![Fereastra Confirmă comanda reținută, cu motivul ferestrei de așteptare și butonul Aprobă](images/vco_13_confirmare_retinuta.png)

:::{warning}
Această oprire acționează numai la butonul **Confirmă** din formular. **Acțiuni → Confirmă comenzile** din listă, semnarea sau plata online confirmă oferta fără această verificare, iar motivul ferestrei de așteptare se închide. Regulile de dinaintea livrării se aplică și atunci.
:::

## 6. Lucrați coada zilnică

- Deschideți **Vânzări → Comenzi → Comenzi** sau **Oferte**.
- În căutare, selectați filtrul **De verificat**.

Coloana **Stare verificare** arată **De verificat** sau **În așteptare**. Pentru mai multe comenzi, selectați-le și alegeți **Acțiuni → Aprobă verificările**. Citiți întâi motivele, deoarece aprobarea le acoperă pe toate.

![Lista comenzilor de vânzare, cu marcajul De verificat](images/vco_05_lista_comenzi.png)

## 7. Livrarea reținută

Pașii 7 și 8 există doar cu modulul Terrabit pentru livrări reținute.

**Cine face pasul:** gestionarul de depozit.

- În comandă, apăsați butonul **Livrare**.

Livrarea are banda **Amânată** și lista **Livrare reținută pentru verificare**. **Validează** este refuzat, iar bifa **Amânată** nu poate fi scoasă. Cereți aprobarea de la vânzări.

![Mesajul care refuză validarea livrării și arată motivul de ramburs](images/vco_14_validare_refuzata.png)

![Livrare amânată, cu motivul de ramburs și stocul disponibil](images/vco_07_livrare_retinuta.png)

Modulul adaugă trei reguli active: **Livrare amânată de un operator** (butonul **Amână**), **Furnizorul de plată reține livrarea** și **Transfer bancar neprimit**.

![Comandă amânată manual, cu numele utilizatorului în motiv](images/vco_09_amanare_manuala.png)

## 8. Eliberați livrarea

**Cine face pasul:** responsabilul de vânzări sau operatorul, cu drepturi în **Vânzări** și în **Inventar**.

- Pe comandă, apăsați **Eliberează**.
- Verificați motivele, completați **Notă** și apăsați **Aprobă**.

![Fereastra Eliberează livrarea reținută, cu motivul de ramburs](images/vco_08_eliberare.png)

Dacă nu aveți dreptul să aprobați toate motivele, Odoo nu eliberează nimic. Când nu mai există motive deschise, livrarea este eliberată și o puteți valida.

![Livrare în starea Pregătit, cu bifa Amânată scoasă](images/vco_10_livrare_eliberata.png)

O amânare pusă manual pe transfer sau de altă funcție rămâne după aprobare.

## 9. Expediați în lot

Acest pas există cu modulele Terrabit pentru curierat, livrări reținute și verificarea la curierat.

- În **Vânzări → Comenzi → Comenzi**, selectați comenzile.
- Alegeți **Acțiuni → Trimite la curier** sau **Acțiuni → Validare Livrări**.

Comanda reținută nu este procesată, iar mesajul arată motivul. Aprobați motivul și reluați acțiunea.

![Fereastra Trimite la curier, cu comanda reținută și motivul](images/vco_11_trimite_la_curier.png)

![Validare Livrări, cu notificarea care numește motivul reținerii](images/vco_12_validare_livrari.png)

La **Ramburs mare**, verificarea la curierat judecă suma rămasă de încasat. Ea scade plățile online efectuate sau autorizate. Comanda fără transportator nu este ramburs.

:::{important}
Orice comandă cu transportator și neîncasată este socotită ramburs, și când clientul plătește la termen. Astfel de comenzi le aprobați manual.
:::

Fără această funcție, rambursul este recunoscut doar dacă plata comenzii este de tip numerar la livrare.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ați completat adresa pe contact, dar motivul este încă deschis. | Așteptați reverificarea, care rulează la 5 minute. |
| Ați activat o regulă, dar comenzile vechi nu au motive. | Regula se aplică la crearea sau modificarea comenzii. |
| Comanda este în altă monedă. | Pragul de ramburs se compară cu suma în moneda comenzii, fără conversie. |
| Comanda are un produs cu colet separat și alte bunuri. | Împărțiți livrarea, apoi aprobați motivul. |
| Ora din motivul ferestrei de așteptare nu se potrivește. | Ora poate fi în alt fus orar. Fereastra se încheie la 15 minute de la data comenzii. |
| Ați adăugat produse după ce ați aprobat coletul separat. | Motivul rămâne aprobat. Verificați din nou cum se împarte livrarea. |
| Mesajul unui motiv apare în engleză, de exemplu **Cash on delivery**. | Este același motiv, rescris de reverificarea automată. Aprobați-l la fel. |
| Aveți livrare în doi sau trei pași. | Reținerea se aplică tuturor pașilor deschiși. |
| Livrările erau amânate înainte de instalare. | Aprobați motivul manual primit de fiecare. |
