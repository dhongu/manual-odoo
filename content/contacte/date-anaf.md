# Preluarea datelor firmelor din ANAF

Pentru o firmă din România, Odoo poate lua datele din registrul ANAF după codul unic de înregistrare (CUI). Nu mai tastați denumirea și adresa, iar factura ajunge să poarte datele oficiale ale clientului.

Registrul ANAF arată și starea firmei: plătitor de TVA, TVA la încasare, contribuabil inactiv sau firmă radiată. Odoo păstrează aceste informații pe contact, le verifică periodic și vă avertizează la facturare.

## Înainte de a începe

- Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră. Pe Odoo Online există o variantă separată, cu un buton **ANAF** lângă codul fiscal; pașii de mai jos nu o descriu.
- Aveți nevoie de legătură la internet. Datele vin din serviciul public ANAF, fără credite.
- Setați **România** ca țară a firmei dumneavoastră și a contactelor românești.
- Crearea contactului și a adreselor este descrisă în [Gestionare contacte](gestionare-contacte.md).

## 1. Creați contactul după CUI

1. Deschideți **Contacte → Contacte** și apăsați **Nou(ă)**.
2. Tastați CUI-ul ① în câmpul numelui. Merge cu sau fără **RO**. În câmpul **TVA** scrieți-l cu **RO**.
3. Alegeți sugestia cu denumirea firmei ②. Dacă apare de două ori, oricare dintre cele două rânduri este bun.

![Sugestia ANAF la CUI-ul tastat în numele contactului](images/anf_sugestie.png)

Nu folosiți **Căutare la nivel mondial** pentru o firmă din România, deoarece caută în alt serviciu, care poate consuma credite.

Odoo completează și salvează contactul. Completează denumirea, adresa ① (la București, localitatea este sectorul), codul fiscal ② (cu **RO** numai la plătitorii de TVA), **NRC** ③, **Plătitor TVA** ④ și, dacă ANAF îl are, telefonul. În istoric apare nota „Datele firmei au fost preluate din ANAF”.

![Contactul completat din ANAF, cu fila Monitorizare ANAF](images/anf_completat.png)

Starea de inactiv sau radiat nu se completează în acest moment. Ea vine la prima sincronizare din fila **Monitorizare ANAF** ⑤.

:::{important}
Dacă lăsați CUI-ul în câmpul numelui și părăsiți formularul, contactul se salvează și se completează la fel. Verificați banda **Posibile duplicate**, ca să nu aveți firma de două ori.
:::

## 2. Sincronizați și citiți situația fiscală

Contactele noi din România, cu CUI, se sincronizează automat la câteva minute după creare. Pentru a face verificarea pe loc:

1. Deschideți contactul, fila **Monitorizare ANAF**, și apăsați **Sincronizează cu ANAF** ①.
2. Verificați **TVA la încasare (RTVAI)** ② și data de început.
3. Verificați **Perioade TVA** ③.

![Fila Monitorizare ANAF la un furnizor care aplică TVA la încasare](images/anf_fila.png)

În fila apar și codul CAEN, **Stare înregistrare ANAF**, **Radiat la ANAF**, **Inactiv ANAF** și **Ultima verificare ANAF**. Sincronizarea actualizează și denumirea și adresa, dar nu completează **NRC** și telefonul.

**Perioade TVA** este istoricul înregistrării în scopuri de TVA și al TVA la încasare. Odoo alege după el regimul valabil la data unei facturi. Perioadele de TVA la încasare se adună de la o sincronizare la alta, deoarece ANAF comunică numai perioada curentă. Odoo tratează **Dată sfârșit** ca prima zi în care regimul nu se mai aplică. Pentru deducerea TVA, verificați și data înscrierii anulării în registrul ANAF. Efectul asupra facturilor de la furnizori este explicat în [TVA la încasare](../contabilitate/tva-incasare.md).

Schimbările rămân în lista **Log modificări date ANAF** din aceeași filă. Lista tuturor contactelor este în **Contabilitate → Configurare → Contabilitate → Log Modificări ANAF**, filtrată la început pe **Stare neconformă** (inactivi și radiați). Unele denumiri de câmp din log apar în engleză.

## 3. Confirmați adresa preluată

Odoo nu arată diferențele înainte de a le scrie. Sincronizarea scrie direct, iar dacă schimbă adresa, marchează contactul ca neconfirmat. Banda galbenă ① începe cu textul în engleză „Address taken from ANAF, not confirmed” (adresă preluată din ANAF, neconfirmată) și enumeră problemele găsite, de exemplu „Strada nu are număr”.

1. Comparați adresa cu documentele firmei și corectați-o dacă este cazul.
2. Apăsați **Confirmă adresa** ②. Confirmarea rămâne în istoric.

![Banda de adresă neconfirmată și butonul Confirmă adresa](images/anf_confirmare.png)

Confirmarea este refuzată dacă lipsesc strada, localitatea, județul, țara sau, la București, sectorul. Contactele rămase de verificat le găsiți în **Contacte**, cu filtrul **Date ANAF de confirmat**. Banda apare numai după sincronizare, nu și după crearea din sugestie sau după butonul de la pasul 4.

## 4. Actualizați un contact existent

Lângă câmpul **TVA** apare butonul **Actualizează din ANAF** (săgeata circulară). În exemplu, contactul avea **Str. Veche Nr. 2**, cod poștal 550001. După apăsare, are **Str. Nouă Nr. 45** ① și 550178. Nota „Actualizat din ANAF” ② arată fiecare câmp, cu valoarea veche și cea nouă.

![Contactul actualizat și nota cu modificările](images/anf_actualizare.png)

Butonul rescrie denumirea, adresa, codul fiscal, **NRC** și **Plătitor TVA**, dar păstrează telefonul existent. Dacă ANAF arată firma radiată sau inactivă, nota o spune; câmpurile de stare se actualizează numai prin **Sincronizează cu ANAF**.

## 5. Păstrați o adresă ținută de mână

Dacă corectați adresa după o sincronizare, sincronizările următoare păstrează corectura cât timp ANAF comunică aceeași adresă. Dacă firma se mută, adresa nouă se scrie peste corectură și banda de confirmare reapare.

Pentru a scoate adresa complet din sincronizare, bifați **Nu actualiza adresa din ANAF** în fila **Monitorizare ANAF**.

:::{warning}
Butonul **Actualizează din ANAF** de lângă **TVA** rescrie adresa chiar și cu această bifă. La contactele cu adresă ținută de mână folosiți numai **Sincronizează cu ANAF**.
:::

## 6. Actualizați mai multe contacte

Pentru contactele cu câmpuri goale, bifați-le în listă, deschideți **Acțiuni** ① și alegeți **Îmbogățire** ②. Se completează numai câmpurile goale; datele existente rămân.

![Acțiunea Îmbogățire pe contactele selectate](images/anf_actiuni.png)

Selectați numai contacte cu cod fiscal, deoarece pentru celelalte Odoo poate folosi serviciul său cu credite.

Toate contactele românești cu CUI se reverifică zilnic prin acțiunea planificată **RO: Sincronizare date parteneri cu ANAF**, iar cele noi prin **RO: Sincronizare parteneri noi cu ANAF**. Administratorul le vede, cu modul dezvoltator activ, în **Setări → Tehnic → Automatizare → Acțiuni planificate**. Contactele firmei dumneavoastră și persoanele de contact nu se sincronizează.

## 7. Avertismente la facturare

Un partener radiat are pe fișă banda **RADIAT ANAF** ①, iar unul din registrul inactivilor banda **INACTIV ANAF**. Cele două stări sunt diferite: o firmă poate fi radiată fără să fie în registrul inactivilor. La schimbare, Odoo creează și o activitate de avertizare.

![Partener radiat la ANAF](images/anf_radiat.png)

Implicit, factura către client se poate valida și primește o notă de avertizare în istoric. Nota despre inactiv sau radiat este în engleză („INACTIVE at ANAF”, „STRUCK OFF at ANAF”). Pentru a opri validarea, bifați în **Setări**, secțiunea **Monitorizare parteneri ANAF (RO)**:

- **Blochează partenerii inactivi ANAF**;
- **Blochează partenerii radiați la ANAF**;
- **Blocare parteneri cu date ANAF neconfirmate**.

![Setările de monitorizare ANAF](images/anf_setari.png)

De exemplu, cu a doua bifă, o factură de 1.000 lei plus TVA 21% (total 1.210 lei) către firma radiată rămâne ciornă, iar mesajul „Operație invalidă” ① spune motivul.

![Validarea facturii blocată pentru un partener radiat](images/anf_blocare.png)

Avertismentele și blocajele privesc facturile către clienți, nu notele de credit și nici facturile de la furnizori. Cheltuiala și TVA pentru achizițiile de la un furnizor înscris în Registrul contribuabililor inactivi/reactivați nu se deduc, cu excepțiile din art. 11 alin. (7) din Codul fiscal. Comenzile de vânzare și de achiziție nu avertizează, deci verificați banda de pe contact înainte de a confirma o comandă. Pe facturile de la furnizori pot apărea benzi separate despre TVA la încasare sau despre un furnizor neînregistrat în scopuri de TVA.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Butonul de actualizare afișează „ANAF nu a răspuns. Încercați din nou peste puțin timp.” | Reîncercați mai târziu. Datele contactului rămân neschimbate. |
| Ați sincronizat în timp ce ANAF nu răspundea | Nu apare niciun mesaj, dar **Ultima verificare ANAF** primește totuși data zilei. Nu o considerați dovadă: dacă **Stare înregistrare ANAF** este goală, reluați sincronizarea. |
| La tastarea CUI-ului nu apare sugestia ANAF | Verificați CUI-ul și țara contactului. Dacă ANAF nu răspunde, sugestiile pot veni din serviciul cu credite al Odoo; nu le alegeți, reveniți mai târziu. |
| Lipsește fila **Monitorizare ANAF** sau butonul de sincronizare | Completați codul fiscal și țara **România** pe firmă, nu pe persoana de contact. |
| Căutați toate firmele cu probleme | În **Contacte**, folosiți filtrele **Inactiv ANAF**, **Radiat la ANAF** sau **TVA la încasare (RTVAI)**. |

## Articole conexe

- [Gestionare contacte](gestionare-contacte.md)
- [Îmbinare contacte](imbinare-contacte.md)
- [TVA la încasare](../contabilitate/tva-incasare.md)
