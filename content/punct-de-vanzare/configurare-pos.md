# Configurarea punctului de vânzare și a metodelor de plată

Un punct de vânzare corespunde unei case din magazin. Administratorul îl configurează o singură dată, înainte de prima vânzare.

## Înainte de a începe

- Aplicația **Punct de vânzare** este instalată.
- Magazinul are depozitul lui în **Inventar**, dacă urmăriți stocul pe magazine.
- Există un jurnal de tip numerar pentru fiecare casă și un jurnal de bancă pentru încasările cu cardul.
- Contabilul a confirmat conturile acestor jurnale.

## 1. Creați punctul de vânzare

- Deschideți **Punct de vânzare → Configurare → Punct de Vânzare** și apăsați **Nou(ă)**.
- Completați denumirea casei ①, de exemplu numele magazinului.
- Bifați **Autentificare cu angajați** ②, ca fiecare casier să lucreze cu numele lui.
- Salvați, apoi apăsați **Configurări > Setări** ③ pentru celelalte opțiuni.

![Formularul unui punct de vânzare nou, cu denumirea, autentificarea cu angajați și legătura spre setări](images/cfg_01_casa_noua.png)

## 2. Alegeți casierii

- În **Punct de vânzare → Configurare → Setări**, alegeți punctul de vânzare în partea de sus a paginii.
- În secțiunea **Interfață PoS**, verificați bifa **Autentificare cu angajați** ①.
- Treceți responsabilii la **Drepturi avansate** ② și casierii la **Drepturi de bază** ③.
- Bifați **Casierii închid casa** ④ dacă și casierii cu drepturi de bază închid casa.

![Secțiunea Interfață PoS cu angajații pe drepturi și opțiunea Casierii închid casa](images/z_00_interfata_casierii.png)

Codul PIN al casierului se completează pe fișa lui din aplicația **Angajați**. Casierul se autentifică la casă cu acest cod.

## 3. Creați metoda de plată numerar

- Deschideți **Punct de vânzare → Configurare → Metode de plată** și apăsați **Nou(ă)**.
- Completați denumirea ① și alegeți jurnalul casei ②.
- Completați **Cod ECR** ③ cu codul primit de la service-ul casei de marcat.
- Alegeți **Numerar** la **Tip de plată AMEF** ④.

![Metoda de plată Numerar cu jurnalul casei, codul ECR și tipul de plată](images/cfg_02_numerar.png)

Pe jurnalul casei, completați **Cont Profit** și **Cont Pierderi** cu conturile indicate de contabil. Odoo le folosește la diferențele de casă.

Un jurnal de numerar se folosește la un singur punct de vânzare. Dacă aveți două case, creați două jurnale și două metode de plată.

## 4. Creați metoda de plată cu cardul

- Creați o a doua metodă de plată și alegeți jurnalul băncii ①.
- La **Conturi neachitate** ②, alegeți contul sumelor în curs de decontare indicat de contabil.
- Completați **Cod ECR** ③ și alegeți **Card** la **Tip de plată AMEF** ④.

![Metoda de plată Card cu jurnalul băncii, contul sumelor în curs de decontare și codul ECR](images/bon_00_metoda_plata.png)

Câmpul **Integrare** rămâne **Nu este necesar** dacă terminalul băncii nu este legat de Odoo. Casierul introduce atunci suma pe terminal și confirmă încasarea în Odoo.

## 5. Legați metodele de punctul de vânzare

- În **Setări**, secțiunea **Plată**, adăugați metodele la **Metode de plată** ①.
- Bifați **Setați diferența maximă** ② și completați **Diferența autorizată** ③, dacă limitați diferențele de casă.

![Secțiunea Plată cu metodele Numerar și Card și diferența autorizată la închidere](images/cfg_03_plata.png)

Peste diferența autorizată, numai un responsabil mai poate închide casa.

## 6. Verificați jurnalele

- În secțiunea **Contabilitate**, verificați jurnalul pentru **Comenzi** ① și jurnalul pentru **Facturi** ②.

![Secțiunea Contabilitate cu jurnalul comenzilor și jurnalul facturilor](images/cfg_04_jurnale.png)

- În secțiunea **Inventar**, verificați tipul operațiunii de stoc. El stabilește depozitul din care iese marfa.

## 7. Alegeți ce apare pe documentul tipărit

- În secțiunea **Bancnote & Bonuri**, bifați **Antet și subsol personalizat** ① și scrieți textele.
- Bifați **Tipărire automată a bonului** ② dacă vreți documentul tipărit la fiecare vânzare.
- Bifați **Bon simplu** ③ dacă oferiți un document fără prețuri, pentru cadouri.
- Apăsați **Salvează**.

![Secțiunea Bancnote și Bonuri cu antetul, tipărirea automată și bonul simplu](images/cfg_05_bonuri.png)

**Atenție:** acest document nu este bon fiscal. Bonul fiscal îl tipărește casa de marcat (vedeți [Bon fiscal din punctul de vânzare: configurare](bon-pos-configurare.md)).

## 8. Faceți o vânzare de probă

- Faceți proba pe baza de test, nu pe magazinul în lucru.
- Deschideți casa, vindeți câte un produs pe fiecare metodă de plată și închideți casa.
- În **Punct de vânzare → Comenzi → Sesiuni**, deschideți sesiunea și apăsați **Elemente jurnal**.
- Cereți contabilului să verifice conturile din nota contabilă.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| O setare nouă nu apare la casă | Apăsați **☰**, apoi **Reîncarcă datele**. Dacă tot nu apare, închideți casa și redeschideți-o. |
| O setare nu se poate schimba | Casa este deschisă. Închideți-o, schimbați setarea, apoi redeschideți-o. |
| Magazinul are două case | Creați câte un punct de vânzare și câte un jurnal de numerar pentru fiecare. |
| Casierul nu apare la autentificare | Adăugați angajatul la drepturi, în secțiunea **Interfață PoS**. |

## Articole conexe

- [Bon fiscal din punctul de vânzare: configurare](bon-pos-configurare.md)
- [Pregătirea produselor pentru casă](pregatire-produse.md)
- [Deschiderea casei și mișcările de numerar](deschidere-casa.md)

**Procese:** PS001, PS002
