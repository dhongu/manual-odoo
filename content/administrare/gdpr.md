# GDPR: registrul, cererile persoanelor și ștergerea datelor

Aplicația **GDPR** ține în Odoo registrul activităților de prelucrare, cererile persoanelor vizate (cei ale căror date le prelucrați) și incidentele de securitate. O folosiți când un client cere o copie a datelor sale, o corectură sau ștergerea lor, și când trebuie să arătați cum prelucrați datele.

Aplicația ține evidența, calculează termenele și oprește unele operații nepermise. Nu face evaluarea juridică și nu trimite nimic persoanei sau autorității. Consimțămintele sunt descrise în [GDPR: consimțăminte](gdpr-consimtaminte.md). Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Înainte de a începe

- Publicați o politică de confidențialitate, ca în [GDPR: consimțăminte](gdpr-consimtaminte.md).
- Stabiliți cine răspunde la cereri și cine are voie să exporte sau să șteargă date.

## 1. Dați drepturile de acces

În **Setări → Utilizatori & Companii → Utilizatori**, deschideți utilizatorul și, la secțiunea **Servicii**, câmpul **GDPR** ① alegeți nivelul ②. Vedeți și [Utilizatori și drepturi de acces](utilizatori.md).

![Drepturile unui utilizator, cu nivelul GDPR Utilizator](images/gdp_drepturi.png)

- **Utilizator** vede aplicația, înregistrează și retrage consimțăminte, creează cereri și incidente, începe și prelungește cereri.
- **Administrator** poate în plus să țină registrul, politicile și setările, să exporte, să anonimizeze, să restricționeze, să închidă sau să respingă cereri. Un **Utilizator** nu vede butoanele acestea.

## 2. Completați setările și registrul

În **GDPR → Configurare → Setări** alegeți **Responsabil cu protecția datelor** ①, **Contact pentru protecția datelor** ② și **Autoritatea de supraveghere** ③. Toate trei se tipăresc pe registru. **Păstrare documente contabile** ④ este numărul de ani, socotiți de la 1 iulie a anului următor închiderii exercițiului în care s-a emis factura (Legea 82/1991, art. 25), în care un contact cu facturi nu poate fi șters. **Propune ștergerea contactelor inactive** este numărul de luni; 0 oprește funcția.

![Setările GDPR, cu contactele pentru registru și păstrarea documentelor](images/gdp_setari.png)

Deschideți **GDPR → Registru**. Aveți patru activități de pornire: relații cu clienții și furnizorii, facturare și contabilitate, marketing și CNP. Verificați-le și adăugați activitățile firmei. Textele de pornire (scop, categorii, destinatari, referință legală) pot fi în engleză; rescrieți-le în română, deoarece apar pe registrul tipărit.

Verificați cu juristul dacă registrul este obligatoriu pentru firmă. Din 18 ianuarie 2027, firmele cu mai puțin de 1.000 de angajați îl țin numai pentru prelucrările care pot genera un risc ridicat sau pentru activitățile principale care cer un responsabil cu protecția datelor (Regulamentul (UE) 2026/2835).

Apoi, în fila **Ștergere** ① a fiecărei activități, alegeți **La ștergere** ② și **Documente Odoo** ③. Lista de documente contează de două ori: ele apar în exportul datelor, iar la activitățile cu **Păstrează** blochează ștergerea.

![Fila Ștergere a unei activități, cu documentele Odoo legate de contact](images/gdp_registru.png)

:::{important}
La început lista este goală, deci exportul nu arată nicio comandă sau factură. Adăugați documentele folosite de firmă (de exemplu **Comandă de vânzare**, **Pistă**, **Notă contabilă**) la o activitate cu **Anonimizează**. Un document pus la o activitate cu **Păstrează** blochează ștergerea fără limită de timp. Facturile sunt verificate oricum, prin regula de păstrare.
:::

Pentru registrul tipărit, bifați activitățile în listă și apăsați **Tipăriți → Registrul activităților de prelucrare**. Citiți PDF-ul înainte să îl predați.

## 3. Înregistrați o cerere

Deschideți **GDPR → Cereri ale persoanelor vizate → Nou(ă)** și completați **Persoană vizată**, **Tip**, **Canal**, **Data primirii** și, în fila **Cerere**, ce a cerut persoana. Cererea primește un număr (DSR/2027/…) și **Termen** = data primirii plus o lună. Butonul **Începe** o trece **În curs**.

Tipurile sunt: acces, rectificare, ștergere, restricționare, portabilitate, opoziție și retragerea consimțământului.

Dacă cererea este complexă, scrieți motivul în fila **Prelungire** și apăsați **Prelungește cu 2 luni**. Termenul ajunge la trei luni de la primire, o singură dată. Comunicați motivul persoanei în prima lună. Filtrul **Depășite** arată cererile deschise cu termenul trecut.

## 4. Acces și portabilitate: exportați datele

1. Verificați identitatea persoanei. Bifați **Identitate verificată** ① și scrieți în **Verificat de** cum ați verificat. Fără bifă, Odoo refuză exportul și ștergerea.
2. Apăsați **Exportă datele**. Odoo atașează un fișier JSON în câmpul **Export date** ②.
3. Verificați **Termen** ③, trimiteți răspunsul, notați-l în fila **Răspuns** și apăsați **Marchează ca finalizată** ④.

De exemplu, Ana Marin Demo cere pe 15 decembrie 2026 o copie a datelor ei, deci termenul este 15 ianuarie 2027.

![Cererea de acces, cu identitatea verificată și fișierul exportat](images/gdp_acces.png)

Deschideți fișierul înainte să îl trimiteți. Conține datele salvate pe contact (cu denumirile câmpurilor în engleză, inclusiv unele interne, cum sunt conturile contabile), activitățile din registru, consimțămintele, cererile și **numerele** documentelor din registru, nu conținutul lor. Orele sunt în UTC.

Fișierul **nu** conține mesajele și notele din istoric, atașamentele, semnătura și formularul scanat, adresele de livrare separate ale contactului și consimțămintele de pe site care nu au încă un contact. La o cerere de acces, persoana are dreptul la o copie a tuturor datelor sale și la informațiile din GDPR, art. 15 alin. (1), de exemplu scopurile, destinatarii și durata păstrării. Adunați-le separat și protejați datele altor persoane.

Portabilitatea cuprinde doar datele furnizate de persoană și prelucrate automat, pe bază de acord sau de contract (art. 20).

## 5. Rectificare, restricționare, opoziție

Pentru rectificare, corectați datele pe contact și închideți cererea. Pentru restricționare sau opoziție, butonul **Restricționează prelucrarea** bifează **Prelucrare restricționată** pe contact și închide cererea. Contactul, comanda și oportunitatea lui arată un avertisment. Odoo **nu blochează** vânzarea sau e-mailurile: respectarea restricției rămâne în sarcina colegilor.

Pentru o cerere de retragere a consimțământului, **Retrage toate consimțămintele** retrage tot și închide cererea.

## 6. Ștergere: anonimizarea contactului

Pe o cerere de **Ștergere**, cu identitatea verificată, apăsați **Anonimizează contactul**. Odoo refuză și arată motivele dacă persoana are facturi în termenul de păstrare, dacă are un cont de utilizator (inclusiv de client pe site; arhivați-l întâi), dacă contactul este o firmă sau are documente la o activitate cu **Păstrează**.

![Refuzul ștergerii pentru un client cu factură din decembrie 2026](images/gdp_refuz.png)

Pentru o factură din 10 decembrie 2026, contactul poate fi anonimizat abia după 1 iulie 2032. Refuzul privește numai datele necesare documentelor contabile (GDPR, art. 17 alin. (3) lit. b)):

1. Ștergeți manual restul datelor, de exemplu telefonul, notele și datele de marketing.
2. Folosiți **Restricționează prelucrarea** pentru ce rămâne.
3. În cel mult o lună, comunicați persoanei motivul și dreptul de a depune o plângere la autoritatea de supraveghere (ANSPDCP) sau în instanță.

**Atenție: pasul următor este ireversibil.** Odoo șterge definitiv numele, e-mailul, telefonul, adresa, codul fiscal, nota, funcția și istoricul contactului și al adreselor lui, arhivează contactul și îi retrage consimțămintele. Dezarhivarea nu aduce datele înapoi. Trimiteți mai întâi exportul, dacă persoana l-a cerut, apoi confirmați cu **Ok** ①.

![Confirmarea anonimizării](images/gdp_confirm.png)

### Ce rămâne și trebuie verificat

Comenzile, livrările și facturile rămân, legate de „Contact anonimizat #…”. Anonimizarea **nu** curăță însă toate locurile. Înainte de a răspunde persoanei, verificați și curățați manual:

- **Pistele și oportunitățile** din CRM: păstrează numele de contact, e-mailul, telefonul, adresa și descrierea, iar denumirea lor poate conține numele.
- **Istoricul contactului**: rămâne o linie cu numele vechi ① (schimbarea numelui).
- **Exporturile** atașate cererilor anterioare: conțin toate datele. Ștergeți fișierele când nu mai sunt necesare.
- **Consimțămintele**, rămase ca dovadă: denumirea documentului sursă, adresa IP, semnătura, formularul scanat.
- **Conturile bancare** ale contactului, mesajele de pe comenzi și consimțămintele de pe site fără contact.
- **Comenzile de la casă, listele de e-mail și copiile de siguranță**.
- **Firmele cărora le-ați transmis datele**: anunțați-le ștergerea (GDPR, art. 19).

![Contactul anonimizat, cu linia rămasă în istoric](images/gdp_anonim.png)

## 7. Propunerile de ștergere

Dacă ați completat numărul de luni, o acțiune zilnică propune ștergerea pentru persoanele nemodificate și fără consimțământ sau cerere în acea perioadă, dacă nimic nu blochează ștergerea. Filtrați **Propusă de regula de păstrare**, apoi apăsați **Confirmă** sau **Respinge** (cu motivul în fila **Răspuns**). Nimic nu se șterge automat.

## 8. Incidente de securitate

Notificați ANSPDCP în 72 de ore de când ați aflat de incident, cu excepția cazului în care un risc pentru persoane este improbabil. La risc ridicat, informați și persoanele, fără întârziere (GDPR, art. 33 și 34).

În **GDPR → Încălcări ale securității datelor** completați titlul, **Detectată la** (momentul în care ați aflat), **Risc**, numărul de persoane afectate, natura incidentului și măsurile. Odoo calculează **Notificarea autorității până la** ① (detectare plus 72 de ore) și **Ore rămase pentru notificare** ②. După ce ați notificat autoritatea în afara Odoo, apăsați **Autoritate notificată** ③. Dacă au trecut cele 72 de ore, completați întâi **Motivele întârzierii**. La risc ridicat, bifați **Persoane vizate informate** după ce le-ați anunțat.

![Un incident deschis, cu termenul de notificare](images/gdp_incalcare.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Butonul **Exportă datele** lipsește. | Aveți nivelul **Utilizator** sau cererea nu este de acces ori portabilitate. |
| Mesaj „Verificați identitatea persoanei vizate…” | Bifați **Identitate verificată**. |
| Ștergerea este refuzată pentru un client cu cont pe site. | Arhivați întâi utilizatorul lui. |
| Cererea este nefondată. | Scrieți motivul în **Răspuns** și apăsați **Respinge**. În cel mult o lună, comunicați persoanei motivul și dreptul de a se plânge la ANSPDCP sau în instanță. |
| Contactul are consimțăminte și nu se poate șterge din listă. | Arhivați-l sau anonimizați-l printr-o cerere. |

## Articole conexe

- [GDPR: consimțăminte](gdpr-consimtaminte.md)
- [Utilizatori și drepturi de acces](utilizatori.md)
- [Gestionare contacte](../contacte/gestionare-contacte.md)
