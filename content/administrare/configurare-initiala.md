# Configurarea inițială a companiei

Datele companiei, limba și localizarea fiscală se stabilesc înainte de primul document, deoarece apar pe facturi și intră în toate înregistrările contabile. Administratorul parcurge pașii o singură dată, împreună cu contabilul firmei.

## Înainte de a începe

- Aveți rolul **Administrator** în Odoo.
- Aveți la îndemână certificatul de înregistrare al firmei și logoul ei.
- Aplicația **Contabilitate** și localizarea pentru România sunt instalate de echipa de implementare.
- Contabilul a stabilit dacă firma este plătitoare de TVA și dacă aplică TVA la încasare.

## 1. Completați datele companiei

Odoo preia de aici antetul facturilor, al avizelor și al celorlalte documente tipărite.

- Deschideți **Setări → Utilizatori & Companii → Companii** și alegeți compania.
- Scrieți denumirea firmei ① și adresa completă ②, cu județul și codul poștal.
- Completați codul fiscal la **TVA** ③. Dacă firma este plătitoare de TVA, scrieți codul cu prefixul **RO**.
- La **ID Companie** ④, verificați că apare codul fiscal fără prefixul **RO**. Odoo îl completează de obicei singur din câmpul **TVA**.
- Scrieți numărul de la registrul comerțului la **NRC**, pe fișa de contact a companiei, nu la **ID Companie**.
- Verificați că **Moneda** ⑤ este **RON** și că **Fus orar** ⑥ este **Europe/Bucharest**.
- Apăsați pe imaginea din stânga denumirii pentru a încărca logoul, apoi salvați.

![Fișa companiei cu denumirea, adresa, codul fiscal, moneda și fusul orar](images/cfg_01_companie.png)

:::{warning}
Moneda companiei nu se mai poate schimba după ce există înregistrări contabile. Verificați-o înainte de prima factură.
:::

## 2. Alegeți limba utilizatorilor

Fiecare utilizator lucrează în limba aleasă pe fișa lui. Clienții primesc documentele în limba de pe fișa contactului.

- Deschideți **Setări → Configurări generale** și găsiți secțiunea **Limbi**.
- Dacă româna lipsește din listă, apăsați **Adaugă limbă**, alegeți **Romanian / română** și apăsați **Adaugă**.
- Deschideți fișa utilizatorului, pagina **Preferințe**, și alegeți limba ① în care va lucra.

![Pagina Preferințe a utilizatorului, cu limba aleasă](images/cfg_03_preferinte.png)

## 3. Verificați localizarea fiscală

Localizarea aduce planul de conturi românesc, taxele, pozițiile fiscale și rapoartele legale. Ea trebuie aleasă înainte de prima înregistrare contabilă.

- Deschideți **Contabilitate → Configurare → Setări** și găsiți secțiunea **Configurare inițială**.
- Verificați că la **Localizare Fiscală** ① apare **România**. Dacă apare altă țară, opriți-vă și cereți ajutorul echipei de implementare.

![Secțiunea Configurare inițială, cu localizarea fiscală România](images/cfg_04_localizare.png)

:::{warning}
Nu apăsați **Reîncarcă** după ce ați început lucrul. Butonul reia conturile și taxele din localizare și poate schimba configurarea făcută de contabil.
:::

## 4. Stabiliți taxele implicite

Taxele implicite se completează singure pe produsele noi, astfel încât operatorul să nu le aleagă de fiecare dată. Litera **G** marchează taxele pentru bunuri, iar litera **S** pe cele pentru servicii.

- În aceleași setări, găsiți secțiunea **Taxe**.
- La **Taxă Vânzări** ① și **Taxa de cumparare** ②, alegeți cota folosită cel mai des la bunuri, de exemplu **21% G**.
- La **Taxe implicite pentru servicii**, alegeți taxa de vânzare ③ și taxa de achiziție ④ pentru servicii, de exemplu **21% S**.
- Apăsați **Salvează**, pentru ca produsele noi să primească aceste taxe.

![Secțiunea Taxe cu cotele implicite pentru bunuri și pentru servicii](images/cfg_05_taxe.png)

Cota redusă de 11% se alege pe produsele cărora li se aplică. Încadrarea fiecărui produs o stabilește contabilul.

## 5. Verificați pozițiile fiscale

Poziția fiscală înlocuiește taxa obișnuită cu cea potrivită partenerului, de exemplu la o livrare către o firmă din Uniunea Europeană.

- Deschideți **Contabilitate → Configurare → Contabilitate → Poziții fiscale**.
- Verificați împreună cu contabilul pozițiile pe care le folosiți și dezactivați-le pe cele de care firma nu are nevoie.

![Lista pozițiilor fiscale aduse de localizarea românească](images/cfg_06_pozitii.png)

## 6. Faceți o factură de probă

O factură de probă arată dintr-o privire dacă datele de mai sus sunt corecte.

- Creați o factură de client în ciornă, cu un produs cu cota de 21%.
- Apăsați **Previzualizare** și verificați antetul, codul fiscal, moneda și cota de TVA.
- Ștergeți ciorna după verificare, fără să o confirmați, ca să nu consumați un număr de factură.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Apare mesajul „Nu puteți schimba moneda companiei deoarece există deja articole de jurnale” | Moneda este blocată de înregistrările existente. Discutați cu echipa de implementare. |
| Firma nu este plătitoare de TVA | Contabilul bifează **Neplătitor de TVA** în secțiunea **Taxe**. Facturile emise nu mai primesc taxe de vânzare. Taxele de achiziție nu se schimbă singure: contabilul le stabilește separat, deoarece TVA de pe facturile primite nu se deduce. |
| Firma aplică TVA la încasare | Contabilul bifează **Compania aplică TVA la încasare** în secțiunea **Taxe**, numai dacă firma este înscrisă în registrul ANAF. |
| Firma devine plătitoare de TVA după ce a început lucrul | Contabilul debifează **Neplătitor de TVA**, apoi verifică codul fiscal și taxele implicite, de la data înregistrării în scopuri de TVA. Documentele vechi rămân neschimbate. |
| Firma are puncte de lucru | Punctele de lucru fără contabilitate separată nu sunt companii noi. Vedeți [Lucrul cu mai multe companii](mai-multe-companii.md). |

## Articole conexe

- [Utilizatori și drepturi de acces](utilizatori.md)
- [Administrarea planului de conturi](../contabilitate/plan-de-conturi.md)
- [Configurarea jurnalelor](../contabilitate/jurnale-contabile.md)

**Proces:** PB000
