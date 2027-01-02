# Soldul și consumul Odoo AI

Funcțiile AI trimit cererile prin serviciul Odoo AI și le plătesc dintr-un sold alimentat în avans. Nu mai aveți nevoie de un cont propriu la ChatGPT sau la Google Gemini și nici de o cheie API.

## Înainte de a începe

- Verificați că aveți drepturi de administrator, deoarece numai administratorii pot deschide setările generale și raportul de consum.
- Stabiliți în companie ce date pot fi trimise unui serviciu extern, mai ales dacă lucrați cu date personale.
- Dacă ați folosit Odoo 19 cu o cheie proprie, alimentați soldul înainte de a da acces echipei. Cheia veche nu mai este folosită.

## 1. Alimentați soldul

- Deschideți **Setări → Configurări generale** și căutați secțiunea **Integrări**.
- La **Odoo AI**, apăsați **Manage Service & Top Up Balance**, pentru a deschide pagina serviciului.
- Urmați pașii din pagina Odoo, pentru a adăuga o sumă în sold.

![Secțiunea Integrări din setări, cu ① linkul către pagina serviciului Odoo AI](images/che_01_setari.png)

Linkurile serviciului sunt afișate în engleză. **Learn about Privacy** deschide informațiile despre confidențialitate, iar **Read our Documentation** deschide documentația Odoo.

## 2. Verificați că serviciul răspunde

- Apăsați pictograma AI din bara de sus și scrieți o întrebare scurtă, apoi apăsați **Enter**.

Dacă primiți un răspuns, toate funcțiile din acest capitol pot folosi serviciul.

## 3. Urmăriți consumul

- Deschideți **AI → Usage** ①, pentru a vedea costul în euro.
- Verificați filtrele ②, deoarece raportul arată inițial numai ultimele 30 de zile și costurile de cel puțin 0,01 euro.
- Apăsați vizualizarea de tip listă ③, pentru a vedea agentul, utilizatorul și costul fiecărei utilizări.

![Raportul de consum, cu ① meniul Usage, ② filtrele inițiale și ③ vizualizarea de tip listă](images/che_02_consum.png)

Consumul crește odată cu lungimea conversațiilor și cu numărul de documente prelucrate. Câmpurile AI, sortarea documentelor și automatizările consumă din sold și când nu lucrează nimeni în Odoo.

:::{note}
Verificați consumul zilnic în prima săptămână după ce activați o funcție care rulează automat.
:::

## Cazuri speciale

| Situația | Ce faceți |
|---|---|
| Apare mesajul „Insufficient balance to use Odoo AI.” | Soldul s-a terminat. Apăsați **Cumpără** în mesaj sau alimentați soldul din setări. |
| Apare mesajul „Odoo AI este momentan inaccesibil. Încercați din nou mai târziu.” | Serviciul nu răspunde. Verificați conexiunea serverului la internet și încercați din nou peste câteva minute. |
| Raportul de consum este gol | Scoateți filtrele din bara de căutare. Costurile foarte mici sunt ascunse de filtrul inițial. |
| Un coleg nu vede pictograma AI | Pictograma apare numai pentru utilizatorii interni obișnuiți. Verificați tipul utilizatorului în setări. |

![Mesajul afișat când soldul este insuficient, cu acțiunea Cumpără](images/che_03_lipsa.png)

## Articole conexe

- [Întrebări adresate asistentului AI](intreaba-ai.md)
- [Agenți AI proprii](agenti-ai.md)

**Proces:** AI001
