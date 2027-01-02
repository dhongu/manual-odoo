# Configurarea punctului de vânzare și a metodelor de plată

Un punct de vânzare corespunde unei case din magazin și are casierii, metodele de plată și jurnalele lui. Administratorul îl configurează o singură dată, înainte de prima vânzare.

## Înainte de a începe

- Aplicația **Punct de vânzare** este instalată.
- Magazinul are depozitul lui în **Inventar**, dacă urmăriți stocul separat pe fiecare magazin.
- Există un jurnal de tip numerar pentru fiecare casă și un jurnal de bancă pentru încasările cu cardul.
- Contabilul a confirmat conturile acestor jurnale, deoarece ele ajung în nota contabilă de la închiderea casei.

## 1. Creați punctul de vânzare

- Deschideți **Punct de vânzare → Configurare → Setări** și apăsați **+ Nou magazin**, în partea de sus a paginii.
- Completați denumirea casei ①, de exemplu numele magazinului, ca să o recunoașteți ușor în rapoarte.
- Lăsați nebifat **Este un bar / restaurant**, dacă vindeți marfă la tejghea, apoi apăsați **Salvează** ②.

![Fereastra pentru un punct de vânzare nou, cu denumirea și butonul Salvează](images/cfg_01_casa_noua.png)

Toate setările de mai jos se fac separat pentru fiecare casă. Înainte de a modifica ceva, verificați ce punct de vânzare este ales în partea de sus a paginii.

## 2. Alegeți casierii

Rolul stabilește ce poate face fiecare angajat la casă. Un angajat se trece la un singur rol.

| Rol | Ce poate face |
|---|---|
| **Responsabil** | Lucrează fără restricții la casă, închide casa și vede rapoartele. |
| **Casier** | Vinde, dă reduceri, face retururi și mișcări de numerar. |
| **Restricționat** | Vinde și încasează, dar nu dă reduceri, nu face retururi și nu anulează comenzi. |
| **Supravegheat** | Pregătește comanda, iar plata o încasează un coleg cu alt rol. |

- În secțiunea **Interfață PoS**, bifați **Autentificare cu angajați** ①, astfel încât fiecare comandă să păstreze numele casierului.
- Adăugați responsabilii de magazin la **Responsabil** ② și casierii la **Casier** ③.
- Dacă vreți ca și casierii să închidă casa la sfârșitul zilei, bifați **Casierii închid casa** ④.

![Secțiunea Interfață PoS cu angajații pe roluri și opțiunea Casierii închid casa](images/z_00_interfata_casierii.png)

Casierul se autentifică la casă cu un cod PIN. Codul se completează pe fișa lui din aplicația **Angajați**.

## 3. Creați metoda de plată numerar

Metoda de plată leagă butonul de pe ecranul casei de jurnalul în care se înregistrează banii.

- Deschideți **Punct de vânzare → Configurare → Metode de plată** și apăsați **Nou(ă)**.
- Completați denumirea ①, așa cum o va vedea casierul, și alegeți **Numerar** la **Tip** ②.
- Alegeți jurnalul de numerar al casei ③.
- Completați **Cod ECR** ④ cu codul pe care casa de marcat îl folosește pentru numerar. Codul îl primiți de la service.
- Alegeți **Numerar** la **Tip de plată AMEF** ⑤, pentru ca suma să fie comparată corect cu raportul Z.

![Metoda de plată Numerar cu tipul, jurnalul casei, codul ECR și tipul de plată](images/cfg_02_numerar.png)

Pe jurnalul casei, completați **Cont Profit** și **Cont Pierderi** cu conturile indicate de contabil. Odoo le folosește când numerarul numărat la deschidere sau la închidere diferă de cel așteptat.

Un jurnal de numerar se folosește la un singur punct de vânzare. Dacă magazinul are două case, creați câte un jurnal și câte o metodă de plată pentru fiecare.

## 4. Creați metoda de plată cu cardul

Banii încasați cu cardul ajung în bancă mai târziu, de aceea metoda are nevoie și de un cont intermediar.

- Creați o a doua metodă de plată, cu **Bancă** la **Tip** ①, și alegeți jurnalul băncii ② în care se virează încasările cu cardul.
- La **Conturi neachitate** ③, alegeți contul sumelor în curs de decontare indicat de contabil.
- Completați **Cod ECR** ④ cu codul folosit de casa de marcat pentru card și alegeți **Card** la **Tip de plată AMEF** ⑤.

![Metoda de plată Card cu tipul, jurnalul băncii, contul sumelor în curs de decontare și codul ECR](images/bon_00_metoda_plata.png)

Dacă terminalul băncii nu este legat de Odoo, lăsați câmpul **Integrare** pe **Nu este necesar**. În acest caz, casierul introduce suma pe terminal și confirmă încasarea în Odoo după ce plata a fost acceptată.

## 5. Legați metodele de punctul de vânzare

- În **Setări**, secțiunea **Plată**, adăugați la **Metode de plată** ① toate metodele pe care casierul le poate folosi la această casă.
- Dacă vreți să limitați diferențele de la închidere, bifați **Setați diferența maximă** ② și completați **Diferența autorizată** ③.

![Secțiunea Plată cu metodele Numerar și Card și diferența autorizată la închidere](images/cfg_03_plata.png)

Când diferența la numerar sau la card depășește suma autorizată, casierul nu mai poate închide casa. Închiderea o face un responsabil, după ce verifică sertarul și raportul terminalului.

## 6. Alegeți când se fac notele contabile

Vânzările fără factură ajung în contabilitate printr-o notă comună. În secțiunea **Contabilitate**, stabiliți când se face această notă și în ce jurnal.

- La **Înregistrări de închidere** ①, alegeți **La închidere**, ca nota să corespundă raportului Z. Folosiți **Zilnic** numai dacă vă cere contabilul.
- Dacă ați ales **Zilnic**, completați la ② o oră după raportul Z, dar înainte de miezul nopții.
- Verificați jurnalul facturilor emise la casă, la **Comenzi** ③, și jurnalul notei comune, la **Închidere** ④.

![Secțiunea Contabilitate cu momentul notei contabile, ora și cele două jurnale](images/cfg_04_jurnale.png)

În modul **Zilnic**, nota se face la ora aleasă chiar dacă nimeni nu a închis casa. Ea nu înlocuiește închiderea, deoarece numerarul din sertar se numără tot de către casier.

:::{warning}
Nota primește data zilei în care se face, nu data vânzărilor. Ce vindeți după ora aleasă intră în nota următoare, deci la sfârșitul lunii vânzările pot ajunge în luna greșită. Verificați ora și după trecerea la ora de vară sau de iarnă.
:::

:::{warning}
Dacă o comandă are o eroare de fiscalizare nerezolvată, nota zilnică nu se face, iar Odoo nu vă anunță. Cereți contabilului să verifice nota în fiecare dimineață.
:::

- În secțiunea **Inventar**, verificați tipul operațiunii de stoc, deoarece el stabilește din ce depozit iese marfa vândută.

## 7. Alegeți ce apare pe documentul tipărit

Odoo poate tipări un rezumat al comenzii, separat de bonul fiscal. Aspectul lui se stabilește în secțiunea **Bancnote & Bonuri**.

- Bifați **Antet și subsol personalizat** ① și scrieți textele, de exemplu adresa magazinului sau condițiile de retur.
- Bifați **Tipărire automată a bonului** ② dacă vreți ca documentul să iasă la imprimantă după fiecare vânzare.
- Bifați **Bon cadou** ③ dacă oferiți clienților și un document fără prețuri.
- Apăsați **Salvează** pentru a păstra toate setările.

![Secțiunea Bancnote și Bonuri cu antetul, tipărirea automată și bonul cadou](images/cfg_05_bonuri.png)

:::{warning}
Acest document nu este bon fiscal și nu îl înlocuiește. Bonul fiscal îl tipărește casa de marcat (vedeți [Bon fiscal din punctul de vânzare: configurare](bon-pos-configurare.md)).
:::

## 8. Faceți o vânzare de probă

O vânzare de probă arată dacă banii și marfa ajung unde trebuie. Faceți-o pe baza de test, nu pe magazinul în lucru.

- Deschideți casa, vindeți câte un produs pe fiecare metodă de plată, apoi închideți casa.
- În **Punct de vânzare → Comenzi → Sesiuni**, deschideți sesiunea de probă și apăsați **Facturi** pentru a vedea facturile și notele contabile.
- Cereți contabilului să verifice conturile din notă înainte de prima vânzare reală.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| O setare nouă nu apare la casă | La casă, apăsați **☰**, apoi **Reîncarcă datele**. Dacă setarea tot nu apare, închideți casa și redeschideți-o. |
| O setare sau o metodă de plată nu se poate schimba | Casa este deschisă, iar unele setări sunt blocate în acest timp. Închideți casa, schimbați setarea, apoi redeschideți-o. |
| Magazinul are două case | Creați câte un punct de vânzare și câte un jurnal de numerar pentru fiecare, ca sertarele să se numere separat. |
| Casierul nu apare la autentificare | Adăugați angajatul la unul dintre rolurile din secțiunea **Interfață PoS**. |

## Articole conexe

- [Bon fiscal din punctul de vânzare: configurare](bon-pos-configurare.md)
- [Pregătirea produselor pentru casă](pregatire-produse.md)
- [Deschiderea casei și mișcările de numerar](deschidere-casa.md)

**Procese:** PS001, PS002
