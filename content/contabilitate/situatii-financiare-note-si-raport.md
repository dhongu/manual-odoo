# Situațiile financiare: notele explicative, raportul administratorilor și declarația de inactivitate

Dosarul anual nu se oprește la [bilanț și contul de profit și pierdere](situatii-financiare.md). El cuprinde și notele explicative, și raportul administratorilor. Microentitățile nu întocmesc setul complet de note, ci numai informațiile cerute lor de reglementările contabile. O firmă care nu a avut nicio activitate de la înființare depune în schimb declarația de inactivitate.

Odoo completează cifrele care reies din contabilitate, iar textele și aprecierile rămân ale dumneavoastră. Niciunul dintre aceste documente nu creează note contabile. Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

Exemplul continuă cu Compania Demo SRL, anul 2026.

## Înainte de a începe

- Anul este verificat, iar [datele de depunere](situatii-financiare.md) sunt completate.
- Pentru note aveți drepturi de contabil șef.

## 1. Calculați notele explicative

- Deschideți **Contabilitate → Contabilitate → Note Explicative** și apăsați **Nou(ă)**.
- Completați **De la** ① și **Până la** ②, apoi apăsați **Calculează automat** ③.
- În **Nota 1 — Active imobilizate**, verificați costul, amortizarea și valoarea rămasă ④.

![Notele explicative, cu perioada, butonul de calcul și autoutilitara în Nota 1](images/sf2_1.png)

Categoriile din tabel și explicația de deasupra lui apar în limba engleză. Rândul autoutilitarei este **Tangible Assets** (imobilizări corporale).

Numerotarea de la 1 la 10 este cea din Odoo. Reglementările contabile cer conținutul notelor, nu aceste numere.

Odoo calculează Nota 1, Nota 2 (provizioane), Nota 4 și Nota 5. Completați manual Notele 3, 7 și 8. Nota 6 are un text de pornire, iar Notele 9 și 10 sunt libere. Adaptați textul la politicile firmei.

**Atenție la Nota 4:** dacă veniturile și cheltuielile anului sunt deja închise prin contul 121, Nota 4 apare cu zero peste tot, pe ecran și în PDF. Câmpurile nu pot fi editate. Calculați notele înainte de orice notă de închidere a anului. Dacă închideți lunar, nu folosiți Nota 4 din Odoo și preluați cifrele din **Cod 20**.

## 2. Verificați creanțele și datoriile și tipăriți

- În **Nota 5 — Creanțe și datorii** ①, verificați coloana **Total** ② și împărțirea pe termene.
- Apăsați **Tipărește PDF** ③ și citiți documentul. După verificare, apăsați **Confirmă** ④.

![Nota 5, cu totalurile pe categorii și butoanele de tipărire și confirmare](images/sf2_2.png)

Datoriile apar cu minus (-31.000 lei și -15.387 lei), iar categoriile sunt în engleză. Minusul este doar de afișare: în dosar, prezentați datoriile cu plus. Termenele sunt calculate față de data **Până la**, iar sumele restante intră la „Sub 1 an”.

## 3. Calculați indicatorii raportului administratorilor

- Deschideți **Contabilitate → Raportare → Rapoarte de extras → Raportul administratorilor** și creați raportul pe 2026.
- Apăsați **Calculează indicatorii** ①.
- Verificați **Exercițiul curent** ② față de filele bilanțului. Coloana **Rânduri pe raport** ③ vă spune unde să căutați.

![Indicatorii raportului, cu valorile anului și rândurile de unde provin](images/sf2_3.png)

Indicatorii moștenesc rândurile din bilanț. De aceea, totalul activelor arată 266.400 lei, în loc de 268.500 lei, din cauza TVA de recuperat explicate în [articolul despre bilanț](situatii-financiare.md).

## 4. Scrieți textele și confirmați

- Completați paginile **Dezvoltare și riscuri** (① și ②), **Indicatori de performanță** și **Alte informații**. Când un subiect nu se aplică, scrieți expres, de exemplu „Entitatea nu are sucursale”.
- Apăsați **Confirmă**. Odoo refuză dacă lipsește o secțiune obligatorie.
- Apăsați **Tipărește PDF** ③ pentru exemplarul de semnat. Starea confirmată este ④.

![Raportul confirmat, cu textele despre dezvoltare și riscuri](images/sf2_4.png)

Prima secțiune primește automat cifrele principale. Adăugați analiza dumneavoastră, fiindcă cifrele singure nu sunt suficiente.

Unele baze au și butonul **Draft cu Plutus**, care propune un text prin inteligență artificială pentru secțiunile goale. Textul este doar o propunere: administratorul verifică fiecare afirmație și cifră, corectează, apasă **Texte revizuite** și abia apoi confirmă.

## 5. Declarația de inactivitate

Folosiți declarația numai dacă firma nu a avut activitate de la înființare până la sfârșitul anului. Un an fără vânzări, după ani cu activitate, nu este suficient. Administratorul o depune pe propria răspundere, în 60 de zile de la încheierea exercițiului, adică până la 1 martie 2027 pentru anul 2026.

- Deschideți **Contabilitate → Raportare → Rapoarte de extras → Declarație de inactivitate** și apăsați **Nou(ă)**.
- Completați **Sfârșitul exercițiului financiar** ① și verificați **Capital social** ② cu actul constitutiv.
- Citiți avertismentul ③. Apăsați **Linii de activitate** ④ ca să vedeți înregistrările care arată activitate.
- Dacă firma este într-adevăr inactivă, apăsați **Export XML ANAF (S1046)** ⑤, apoi **Confirmă** și **Tipărește PDF**.

![Declarația de inactivitate, cu avertismentul că există activitate](images/sf2_5.png)

Compania din exemplu are facturi și salarii, deci **nu** are voie să depună declarația. Avertismentul nu blochează exportul și nici confirmarea, iar PDF-ul conține declarația pe propria răspundere. Decizia aparține administratorului.

Validați fișierul cu DUKIntegrator și cu validatorul S1046, descărcat de pe site-ul ANAF.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Nota 4 este cu zero. | Vedeți atenționarea de la pasul 1. |
| Ați modificat o notă contabilă după calcul. | Apăsați din nou **Calculează automat**, respectiv **Calculează indicatorii**. |
| Raportul refuză confirmarea. | Completați secțiunile enumerate în mesaj. |
| Aveți un singur an de activitate. | Exercițiul precedent apare cu zero. |

## Articole conexe

- [Situațiile financiare anuale](situatii-financiare.md)
- [Registrul-inventar anual](registru-inventar.md)
- [Mijloace fixe](mijloace-fixe.md)
