# Configurarea curselor: zone, vehicule și rută

Acest articol descrie setările necesare înainte de prima cursă. O faceți o singură dată, apoi completați doar adresele și vehiculele noi.

## Înainte de a începe

- Aveți drepturi de administrator în aplicația **Inventar**. Pentru setări aveți nevoie și de drepturi de administrator Odoo.
- Aveți drept de modificare a vehiculelor în aplicația **Flotă**.
- Vehiculele există în aplicația **Flotă** și au șoferul completat.

## 1. Activați loturile de livrări

Un lot grupează mai multe livrări pentru același client și aceeași adresă. Dacă pregătiți fiecare livrare separat, treceți la pasul 2.

- Deschideți **Inventar → Configurare → Setări**, secțiunea **Operații**.
- Bifați **Transferuri batch, val și cluster**, apoi apăsați **Salvează**.

## 2. Creați zonele de distribuție

Fiecare zonă primește cursa ei.

- Deschideți **Inventar → Configurare → Gestiunea depozitului → Zone de distribuție**.
- Apăsați **Nou(ă)** și completați **Nume** și **Cod**.
- În **Minim livrări**, completați de la câte livrări se deschide automat o cursă pentru zonă.

Un lot se numără ca o singură livrare. Codul apare lângă numărul cursei.

![Lista zonelor de distribuție, cu coloana Minim livrări încadrată](images/base_01_zone_distributie.png)

## 3. Activați cursele pe operația de livrare

- Deschideți **Inventar → Configurare → Gestiunea depozitului → Tipuri operații**.
- Selectați operația folosită pentru livrările cu mașinile proprii.
- Bifați **Folosește curse**.

![Tipul de operație Comenzi de livrare, cu opțiunea Folosește curse bifată](images/base_02_tip_operatie_curse.png)

:::{tip}
Dacă trimiteți marfă și prin curier, folosiți pentru curier un tip de operație separat, fără această bifă.
:::

## 4. Completați adresele de livrare

- Deschideți adresa de livrare în aplicația **Contacte**, apoi pagina **Vânzări & Achiziții**.
- În grupul **Cursă**, selectați **Zonă de distribuție**.
- Dacă marfa se poate lăsa noaptea, bifați **Descărcare noaptea**.

![Adresa unui client, cu Zonă de distribuție și Descărcare noaptea încadrate](images/base_03_zona_pe_adresa.png)

Dacă o adresă nu are zonă, Odoo folosește zona clientului. Completați întâi zona pe client, apoi doar adresele care sunt în altă zonă.

- Dacă destinatarul primește marfa doar într-un interval, completați **Livrare de la** și **Livrare până la**, în grupul **Interval de livrare**.

![Grupul Interval de livrare, cu Livrare de la 8h și Livrare până la 10h](images/ruta_01_interval_livrare.png)

Fără interval, Odoo consideră că adresa primește marfa la orice oră. Intervalul nu se aplică la adresele cu **Descărcare noaptea**.

## 5. Verificați coordonatele adreselor

Ruta se calculează din coordonate. Depozitul trebuie să aibă coordonate; fără ele, ruta nu se poate calcula.

- Deschideți contactul adresei depozitului, apoi pagina **Atribuire partener**.
- Dacă latitudinea și longitudinea sunt zero, apăsați **Calculați coordonatele pe baza adresei**.
- Repetați pasul pentru adresele de livrare pe care Odoo nu le găsește singur.

La calculul rutei, Odoo caută automat coordonatele lipsă ale adreselor de livrare.

## 6. Completați vehiculele

- În aplicația **Flotă**, deschideți vehiculul și verificați **Șofer**.
- În pagina **Model**, completați **Capacitate în cărucioare**, dacă livrați pe cărucioare.
- În pagina **Planificarea rutelor**, completați **Ora de plecare** și **Ora de întoarcere**.

![Vehiculul, pagina Planificarea rutelor, cu ora de plecare și ora de întoarcere încadrate](images/ruta_07_vehicul_program.png)

Cursa propune șoferul și ora de plecare de pe vehicul. Dimensiunile spațiului de încărcare sunt descrise în articolul [Planul de încărcare al cursei](plan-de-incarcare.md).

## 7. Completați setările rutei

- Deschideți **Inventar → Configurare → Setări**, secțiunea **Planificarea rutelor**.
- La **Distanțe pe drum (OSRM)**, completați **Server OSRM** cu adresa serverului de hărți al firmei.
- Completați **Timp de descărcare pe oprire (min)** și, dacă este cazul, **Timp de descărcare la 100 kg (min)**.
- Apăsați **Salvează**.

![Setările rutei, cu serverul de hărți și timpul de descărcare încadrate](images/ruta_06_setari_rute.png)

Fără server de hărți, Odoo estimează distanțele din linii drepte și afișează o avertizare.

**Ocol pe minut de întârziere (km)** arată câți kilometri în plus acceptați ca să ajungeți cu un minut mai devreme la o adresă cu interval. O valoare mai mare respectă mai bine intervalele, dar lungește ruta.

## 8. Stabiliți până când se mută o livrare validată

Acest pas este opțional. Limita protejează marfa pregătită deja pentru un anumit camion.

- În **Inventar → Configurare → Setări**, găsiți **Mutarea livrărilor validate**.
- La **Ultima zi**, selectați **Ziua dinaintea plecării** sau **Ziua plecării**.
- Completați **Oră**, apoi apăsați **Salvează**.

![Setarea Mutarea livrărilor validate, cu Ziua dinaintea plecării și ora 18:00](images/base_18_ultima_ora_mutare.png)

După acest moment, doar un administrator de inventar mai poate scoate din cursă o livrare validată. Livrările nevalidate se mută în continuare. Fără o zi aleasă, mutarea este permisă până la plecare.

## 9. Alegeți rolurile

Un utilizator de inventar fără rol vede cursele, validează livrările și apasă **Încărcată**. Pentru restul are nevoie de un rol.

- Deschideți **Setări → Utilizatori & Companii → Utilizatori**, apoi utilizatorul.
- În **Drepturi de acces**, la **Lanț aprovizionare**, selectați rolurile din tabel.

![Drepturile unui utilizator, cu rolurile Planificare curse și Birou distribuție](images/base_23_roluri.png)

| Câmp și valoare | Ce poate face |
| --- | --- |
| **Planificare curse**: **Planificator** | deschide curse, mută livrări, alege camionul și șoferul, calculează ruta, aranjează cărucioarele în camion, pornește cursa și înregistrează rezultate |
| **Birou distribuție**: **Birou** | înregistrează sau resetează rezultatul unei opriri, corectează soldurile de ambalaje |
| **Verificarea retururilor**: **Verificare depozit** | numără ce s-a întors cu camionul și validează retururile |

O persoană poate avea mai multe roluri. Administratorul de inventar le are pe toate.

Dacă ați actualizat modulele de la o versiune mai veche, utilizatorii de inventar existenți au primit rolurile **Planificator** și **Verificare depozit**. Scoateți-le persoanelor care nu fac acești pași.

## Cum se deschid cursele automat

Odoo verifică din oră în oră livrările din următoarea zi lucrătoare. Pentru fiecare zonă și depozit, deschide o cursă și adaugă livrările în ea.

Următoarea zi lucrătoare se ia din programul de lucru al companiei și din sărbătorile legale. Fără program de lucru, Odoo folosește ziua următoare din calendar.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| „Codul zonei trebuie să fie unic în companie.” | Alegeți alt cod. Codul poate fi folosit și de o zonă arhivată. |
| „Ultima oră pentru mutarea livrărilor validate trebuie să fie între 00:00 și 23:59.” | Corectați **Oră**. |
| Un utilizator nu vede **Planificator** în meniu | Alegeți-i rolul **Planificator**, apoi cereți-i să reîncarce pagina. |
| Zona nu primește cursă | Verificați **Minim livrări**. Sub acest număr, livrările rămân nealocate. |
| Livrările nu apar în planificator | Verificați **Folosește curse** pe tipul de operație. |

Urmează [configurarea portalului șoferului](configurarea-portalului-soferului.md).

**Proces:** DS002
