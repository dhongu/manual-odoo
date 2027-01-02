# Lucrul în Odoo dintr-un asistent AI

Claude, ChatGPT și alte aplicații AI se pot conecta la Odoo prin MCP, un standard prin care asistentul caută și modifică date la cererea dumneavoastră. Puteți întreba, de exemplu, ce oferte sunt deschise, fără să intrați în Odoo.

Asistentul vede ce vede și utilizatorul Odoo cu care este conectat. Datele din răspunsuri ajung la furnizorul aplicației AI.

## Înainte de a începe

- Stabiliți în companie ce date pot ajunge la furnizorul aplicației AI, mai ales dacă lucrați cu date personale.
- Verificați că abonamentul la aplicația AI permite conectori proprii. Într-un cont de companie, conectorul poate fi adăugat uneori numai de proprietarul contului.
- Notați adresa de conectare: adresa Odoo urmată de `/mcp`, de exemplu `https://firma-dvs.odoo.com/mcp`.

## 1. Alegeți utilizatorul

Recomandăm un utilizator separat pentru asistent. Îi puteți limita drepturile fără să schimbați accesul unui coleg, iar modificările lui se recunosc ușor.

- Cereți administratorului să creeze utilizatorul, așa cum este descris în [Utilizatori și drepturi de acces](../administrare/utilizatori.md).
- La **Rol**, alegeți **User** ①, nu **Administrator**.
- Dați drepturi numai în aplicațiile despre care veți pune întrebări.

![Utilizatorul asistentului, cu ① rolul User și drepturi numai la Vânzări](images/mcp_01_utilizator.png)

:::{important}
Un asistent conectat cu un cont de administrator poate citi și modifica aproape orice din Odoo.
:::

## 2. Conectați Claude sau ChatGPT

- Intrați în Odoo, în același browser, cu utilizatorul ales la pasul 1.
- În aplicația AI, deschideți lista de conectori și adăugați un conector propriu. În Claude, butonul se numește **Add custom connector**.
- Completați un nume, de exemplu „Odoo”, și adresa de conectare. Dacă apar câmpurile **Client ID** și **Client Secret**, lăsați-le goale.
- Apăsați **Connect**. Se deschide pagina Odoo **Acordă acces**.
- Verificați numele aplicației care cere accesul și adresa afișată sub casetă.
- Alegeți cât timp este valabil accesul ①, apoi apăsați **Permite** ②.

![Pagina Acordă acces, cu ① durata accesului și ② butonul Permite](images/mcp_02_acorda_acces.png)

Aplicația AI revine la lista de conectori, iar Odoo apare conectat. Denumirile din aplicațiile AI se schimbă des și pot fi diferite de cele de mai sus.

:::{warning}
Accesul acordat astfel permite și modificări, în limita drepturilor utilizatorului. Dacă nu ați cerut dumneavoastră conectarea, apăsați **Respinge**.
:::

## 3. Conectați o aplicație cu cheie API

Unele aplicații, de exemplu Claude Code, se pot conecta cu o cheie în locul paginii **Acordă acces**.

- Intrați în Odoo cu utilizatorul asistentului, deoarece cheia aparține celui care o creează.
- Apăsați pe poza utilizatorului, deschideți **Preferințele mele**, apoi fila **Securitate**.
- Apăsați **Create Read-only API Key** ②, dacă asistentul trebuie numai să citească. Pentru modificări, apăsați **Create API Key** ①.

![Fila Securitate, cu ① cheia obișnuită și ② cheia numai pentru citire](images/mcp_03_chei_api.png)

- Introduceți parola, apoi scrieți un nume după care să recunoașteți cheia ①.
- La **Scop**, alegeți **MCP** ②.
- Alegeți durata ③, apoi apăsați **Create Key**.

![Cheia nouă, cu ① numele, ② scopul MCP și ③ durata](images/mcp_04_cheie_noua.png)

- Copiați cheia și datele de conectare în aplicația AI, apoi apăsați **Done, I have saved it**. Cheia nu mai poate fi afișată ulterior.

![Cheia și datele de conectare: adresa serverului, numele și antetul](images/mcp_05_detalii.png)

:::{important}
În ecranul în limba română, antetul apare ca „Autorizare”. În aplicația AI, scrieți numele în engleză, `Authorization`, altfel conectarea este refuzată.
:::

Pentru Claude Code, folosiți comanda de mai jos, cu adresa și cheia dumneavoastră:

```text
claude mcp add --transport http odoo https://firma-dvs.odoo.com/mcp --header "Authorization: Bearer CHEIA"
```

Păstrați cheia ca pe o parolă. Nu o trimiteți pe e-mail și nu o scrieți într-o conversație.

## 4. Puneți primele întrebări

- Deschideți o conversație nouă și verificați că Odoo este activat în lista de conectori a conversației.
- Întrebați: „Cu ce utilizator ești conectat în Odoo?” Răspunsul trebuie să conțină numele ales la pasul 1.
- Continuați cu o întrebare al cărei răspuns îl puteți verifica.

| Ce vreți să aflați | Ce scrieți |
|---|---|
| Ofertele deschise | „Ce oferte sunt neconfirmate și ce valoare au?” |
| Situația vânzărilor | „Câte comenzi de vânzare avem în fiecare stare?” |
| Cei mai buni clienți | „Primii cinci clienți după valoarea comenzilor confirmate luna trecută.” |
| O anumită comandă | „Ce produse are comanda S00001 și pentru ce client este?” |

- Deschideți aceeași listă în Odoo și comparați cifrele.

Răspunsurile sunt mai bune dacă precizați perioada și cereți întâi totalurile, apoi detaliile. Când o cifră pare greșită, cereți câteva numere de documente și verificați-le în Odoo.

:::{important}
Asistentul poate interpreta greșit o întrebare. Nu luați o decizie pe baza unei cifre pe care nu ați verificat-o.
:::

## 5. Cereți o modificare

- Descrieți exact ce trebuie schimbat, de exemplu: „Pe oferta S00001, scrie referința clientului PO-118.”
- Citiți ce urmează să facă asistentul și aprobați acțiunea în aplicația AI.
- Deschideți înregistrarea în Odoo și verificați modificarea.

Odoo nu mai cere o confirmare: modificarea se face imediat, în numele utilizatorului conectat.

:::{warning}
Aplicațiile AI oferă și opțiunea de a aproba automat toate acțiunile. Nu o activați pentru creare și modificare.
:::

## 6. Opriți accesul

- Intrați în Odoo cu utilizatorul asistentului și deschideți **Preferințele mele → Securitate**.
- La **Chei API**, apăsați **Șterge** ① în dreptul conexiunii.

![Conexiunile active la Chei API, cu ① butonul Șterge](images/mcp_06_stergere.png)

Lista conține atât cheile create manual, cât și aplicațiile conectate prin **Acordă acces**. Accesul se oprește imediat. Dacă administratorul dezactivează utilizatorul, se opresc toate conexiunile lui.

## Cazuri speciale

| Situația | Ce faceți |
|---|---|
| Aplicația afișează eroarea 401 | Cheia este greșită, ștearsă sau expirată. Verificați numele antetului, apoi creați o cheie nouă sau conectați din nou aplicația. |
| Accesul a expirat | Reluați conectarea. Durata maximă depinde de drepturile utilizatorului. |
| Asistentul răspunde că un model nu există sau nu este accesibil | Utilizatorul nu are drepturi în acea aplicație. Cereți administratorului dreptul necesar. |
| Asistentul nu găsește datele unei alte companii | Căutarea folosește compania implicită a utilizatorului. Schimbați compania implicită sau folosiți un utilizator din cealaltă companie. |
| Modificarea este refuzată cu un mesaj despre „read-only” | Cheia este numai pentru citire. Creați o cheie obișnuită, dacă asistentul trebuie să modifice date. |
| Asistentul răspunde fără date din Odoo | Activați conectorul în conversația curentă și repetați întrebarea. |

### Aplicația AI nu este acceptată

Odoo acceptă la început ChatGPT, Claude, Claude Code și Grok. Pentru altă aplicație, administratorul deschide **Setări → Configurări generale** și caută **OAuth MCP**.

- Adăugați în listă adresa indicată de furnizorul aplicației ①.
- Dacă furnizorul nu oferă o astfel de adresă, bifați **Permite înregistrarea dinamică a clienților (DCR)** ②.

![Setările OAuth MCP, cu ① aplicațiile acceptate și ② înregistrarea dinamică](images/mcp_07_setari.png)

:::{important}
Cu a doua opțiune, orice aplicație poate cere accesul. Utilizatorul îl aprobă în continuare în pagina **Acordă acces**.
:::

## Articole conexe

- [Controlul accesului pentru asistentul AI](control-acces-mcp.md)
- [Întrebări adresate asistentului AI](intreaba-ai.md)
- [Utilizatori și drepturi de acces](../administrare/utilizatori.md)
