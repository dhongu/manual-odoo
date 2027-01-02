# Validarea și depunerea declarațiilor ANAF

Odoo păstrează pentru fiecare declarație o fișă de depunere: fișierul trimis, rezultatul validării, indexul primit de la ANAF și recipisa. Astfel, la un control sau la o rectificare, găsiți într-un singur loc ce s-a depus, când și de către cine.

Pașii sunt aceiași pentru toate declarațiile care au butonul **Creează depunere ANAF**, de exemplu [D300](decontul-de-tva-d300-generare-verificare-si-depunere.md), [D100](declaratia-100.md) sau [D406](saft.md). Exemplul de mai jos folosește D100. Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Înainte de a începe

- Declarația este verificată, iar perioada este corectă.
- Aveți certificatul digital înrolat în SPV pentru firmă.
- Pentru validarea din Odoo, stația contabilului este conectată, după pașii din [Conectarea la ANAF](../administrare/conectare-anaf.md).
- Pe stație sunt instalate Java și DUKIntegrator, cu pachetele actualizate ale declarațiilor. Calea către ele este completată în Terrabit Connect.

## 1. Stabiliți regulile de depunere

Setările se fac o singură dată pe companie și stabilesc ce propune Odoo la fiecare depunere nouă.

- Deschideți **Contabilitate → Configurare → Setări**, la secțiunea **Depunere electronică declarație ANAF**.
- Alegeți **Metodă depunere implicită** ①.
- Dacă doriți ca nicio declarație să nu fie înregistrată ca depusă fără validare, bifați **Necesită validare DUK înainte de depunere** ②.
- Apăsați **Salvează**.

![Setările de depunere, cu metoda implicită și validarea obligatorie](images/dep_00_setari.png)

| Metodă | Ce înseamnă |
|---|---|
| **Manual (SPV / e-guvernare)** | Semnați și încărcați fișierul pe portalul ANAF, iar în Odoo înregistrați rezultatul. |
| **Terrabit Agent (SPV upload)** | Odoo trimite fișierul către stația contabilului, care îl încarcă cu certificatul conectat. |
| **certSIGN Cloud (API)** | Nu este activată încă. Nu o selectați. |

:::{important}
Validarea obligatorie se aplică tuturor declarațiilor companiei, dar Odoo poate valida numai D100, D101, D112, D300, D390, D394, D406 și D700. Dacă depuneți și D205 sau D207 prin această fișă, lăsați opțiunea nebifată.
:::

## 2. Creați depunerea

- Deschideți raportul declarației și selectați perioada.
- Apăsați **Creează depunere ANAF**. Odoo generează fișierul și deschide depunerea în starea **Ciornă**.
- Verificați **Tip declarație** ① și perioada.
- Verificați **Fișier depunere** ②. Îl puteți descărca pentru a-l compara cu raportul.

![Depunerea D100 în starea Ciornă, cu fișierul atașat și butoanele Validare DUK și Depune](images/dep_01_depunere.png)

**Amprentă fișier (SHA-256)** identifică exact fișierul atașat. Dacă două fișiere au aceeași amprentă, conținutul lor este identic.

Pentru un fișier pregătit în alt program, deschideți **Contabilitate → Raportare → Declarații ANAF → Depuneri electronice**, apăsați **Nou(ă)**, completați tipul și perioada, apoi atașați fișierul.

## 3. Validați fișierul

Validarea rulează programul oficial ANAF pe stația contabilului, deci găsește aceleași erori pe care le-ar semnala ANAF la structură și la calcule. Ea nu verifică dacă sumele corespund documentelor dumneavoastră.

- Apăsați **Validare DUK** ③. Insigna din dreapta devine **În așteptarea validării**.
- Așteptați câteva minute, apoi reîncărcați pagina.

| Rezultat | Ce faceți |
|---|---|
| **Valid** | Continuați cu depunerea. Fișierul PDF generat de validator se află în **PDF DUK**. |
| **Invalid** | Citiți **Erori DUK**, corectați datele în contabilitate, regenerați fișierul și validați din nou. |
| **Eroare** | Validarea nu a putut rula. Verificați stația, Java și DUKIntegrator. |

Rezultatul aparține fișierului validat. Dacă înlocuiți fișierul, Odoo păstrează pe ecran rezultatul vechi, așa că apăsați din nou **Validare DUK** înainte de a continua.

## 4. Depuneți declarația

La metoda manuală, Odoo nu trimite nimic către ANAF. Dumneavoastră încărcați declarația pe portal, iar butonul **Depune** înregistrează acest lucru.

- Semnați declarația și încărcați-o pe portalul ANAF, în afara Odoo.
- Copiați indexul primit în **ID solicitare ANAF**.
- Apăsați **Depune** ④.

Depunerea trece în starea **Depusă**, iar Odoo completează **Depus de** și **Dată/oră depunere**. Ora este cea la care ați apăsat butonul. Pentru respectarea termenului contează data din recipisă, deci încărcați declarația pe portal înainte de termen. Declarația trebuie și validată: dacă ANAF o invalidează pentru erori de completare, data inițială se păstrează numai dacă depuneți una validă până la sfârșitul lunii în care cade termenul.

La metoda **Terrabit Agent (SPV upload)**, apăsați **Depune** numai dacă doriți ca declarația să plece efectiv. Stația o încarcă la ANAF, iar Odoo completează indexul după ce primește răspunsul.

## 5. Atașați recipisa

Starea **Depusă** nu înseamnă că ANAF a acceptat declarația. Dovada este recipisa, pe care o primiți în SPV.

- Descărcați recipisa din SPV și citiți-o până la capăt, pentru a vedea dacă semnalează erori.
- Atașați-o în **Recipisă ANAF** ②, pe aceeași fișă cu indexul ①.
- Dacă recipisa nu are erori, apăsați **Marchează acceptată** ③.

![Depunerea cu indexul ANAF, recipisa atașată și butonul Marchează acceptată](images/dep_02_recipisa.png)

Butonul apare numai după ce ați atașat recipisa. Odoo nu citește conținutul ei, deci responsabilitatea verificării rămâne a dumneavoastră.

## 6. Urmăriți toate depunerile

- Deschideți **Contabilitate → Raportare → Declarații ANAF → Depuneri electronice**.
- Urmăriți coloana **Status**, care reunește validarea și depunerea: **XML generat**, **Validat DUK**, **DUK invalid**, **Trimis la ANAF**, **Validat ANAF** sau **Respins ANAF**.

Înainte de termen, căutați declarațiile rămase în **XML generat** sau **DUK invalid**. După termen, căutați-le pe cele rămase în **Trimis la ANAF**, pentru care nu ați atașat încă recipisa.

## 7. Corectați o declarație acceptată

O depunere acceptată nu se mai poate readuce în ciornă, deoarece este dovada a ceea ce a primit ANAF.

- Corectați întâi înregistrările din contabilitate.
- Deschideți depunerea acceptată și apăsați **Creează rectificativă** ①.
- Pe depunerea nouă, înlocuiți fișierul. Odoo copiază fișierul vechi, care conține încă greșeala.
- Reluați pașii 3–5 cu fișierul corectat.

![Depunerea acceptată, cu butonul Creează rectificativă](images/dep_03_acceptata.png)

Depunerea nouă este marcată **Rectificativă** și păstrează legătura cu cea inițială. Modul de rectificare diferă de la o declarație la alta. De exemplu, o sumă greșită din D100 se corectează prin formularul 710, descris în [Declarația 100 și rectificarea ei](declaratia-100.md). Regulile pentru D205 și D207 sunt în [Impozitul reținut la sursă](impozit-la-sursa.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Apare mesajul „Validarea DUK este obligatorie înainte de depunere…”. | Validați fișierul. Dacă declarația nu se poate valida din Odoo, cereți administratorului să schimbe setarea. |
| Apare mesajul „Nu este înregistrat niciun agent ANAF activ…”. | Înregistrați stația sau validați fișierul direct în DUKIntegrator. |
| Apare mesajul „Pentru depunerea manuală introduceți ID-ul solicitării ANAF…”. | Completați indexul primit de la portal, apoi apăsați din nou **Depune**. |
| Validarea rămâne în așteptare mai mult de câteva minute. | Verificați că stația este pornită și că **Văzut ultima dată** este recent. |
| Validatorul semnalează o structură necunoscută sau un termen care nu corespunde legii. | Actualizați pachetul declarației în DUKIntegrator și repetați validarea. Dacă eroarea persistă, întrebați contabilul. |
| ANAF a respins declarația. | Corectați cauza, apăsați **Resetează la ciornă**, atașați fișierul nou și reluați validarea. |

## Articole conexe

- [Conectarea la ANAF: token SPV și certificat local](../administrare/conectare-anaf.md)
- [Declarația 100 și rectificarea ei](declaratia-100.md)
- [Mesaje SPV](mesaje-spv.md)
