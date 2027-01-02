# Lucrul în Odoo dintr-un asistent AI

Claude, ChatGPT și alte aplicații AI se pot conecta la Odoo prin MCP, un standard prin care asistentul caută și modifică date la cererea dumneavoastră. Puteți întreba, de exemplu, ce oferte sunt deschise, fără să intrați în Odoo.

În Odoo 19, conectarea se face prin extensia Terrabit **Server MCP**. Asistentul vede numai ce permit drepturile utilizatorului cu care este conectat și politica stabilită de administrator. Datele din răspunsuri ajung la furnizorul aplicației AI.

## Înainte de a începe

- Cereți administratorului să pregătească accesul, așa cum este descris în [Controlul accesului pentru asistentul AI](control-acces-mcp.md).
- Stabiliți în companie ce date pot ajunge la furnizorul aplicației AI, mai ales dacă lucrați cu date personale.
- Verificați că abonamentul la aplicația AI permite conectori proprii. Într-un cont de companie, conectorul poate fi adăugat uneori numai de proprietarul contului.
- Notați adresa de conectare: adresa Odoo urmată de `/mcp`, de exemplu `https://firma-dvs.odoo.com/mcp`.

## 1. Alegeți utilizatorul

Recomandăm un utilizator separat pentru asistent. Îi puteți limita drepturile fără să schimbați accesul unui coleg, iar modificările lui se recunosc ușor.

- Cereți administratorului să creeze utilizatorul, așa cum este descris în [Utilizatori și drepturi de acces](../administrare/utilizatori.md).
- La **Rol**, alegeți **Operator** ①, nu **Administrator**.
- Dați drepturi numai în aplicațiile despre care veți pune întrebări, de exemplu în **Vânzări** ②.

![Utilizatorul asistentului, cu ① rolul Operator și ② dreptul la Vânzări](images/mcp_01_utilizator.png)

## 2. Conectați Claude sau ChatGPT

- Intrați în Odoo, în același browser, cu utilizatorul ales la pasul 1.
- În aplicația AI, deschideți lista de conectori și adăugați un conector propriu. În Claude, butonul se numește **Add custom connector**.
- Completați un nume, de exemplu „Odoo”, și adresa de conectare. Dacă apar câmpurile pentru identificatorul și secretul clientului, lăsați-le goale.
- Porniți conectarea. Se deschide pagina Odoo **Conectare aplicație AI**.
- Verificați numele aplicației, utilizatorul Odoo și adresa la care reveniți după aprobare.
- Apăsați **Doar citire** ②, dacă asistentul trebuie numai să caute date. Pentru modificări, apăsați **Permitere** ①.

![Pagina Conectare aplicație AI, cu ① butonul Permitere și ② butonul Doar citire](images/mcp_02_conectare.png)

Aplicația AI revine la lista de conectori, iar Odoo apare conectat. Denumirile din aplicațiile AI se schimbă des și pot fi diferite de cele de mai sus.

Butonul **Doar citire** apare numai dacă aplicația cere și modificarea datelor, iar administratorul a permis-o. Altfel, **Permitere** acordă numai citirea.

:::{warning}
Dacă nu ați cerut dumneavoastră conectarea, apăsați **Respingere**.
:::

## 3. Conectați o aplicație cu cheie API

Unele aplicații, de exemplu Claude Code, se pot conecta cu o cheie în locul paginii **Conectare aplicație AI**.

- Intrați în Odoo cu utilizatorul asistentului, deoarece cheia aparține celui care o creează.
- Deschideți **Server MCP → Accesul meu → Generare cheie API** ①.

![Meniul Accesul meu, cu ① Generare cheie API](images/mcp_03_meniu.png)

- La **Descriere** ①, scrieți un nume după care să recunoașteți cheia.
- Alegeți durata ②, între o săptămână și un an.
- Bifați **Doar citire** ③, dacă asistentul nu trebuie să modifice date.
- Copiați adresa de la **URL endpoint**, apoi apăsați **Generare cheie**.

![Cheia nouă, cu ① descrierea, ② durata și ③ opțiunea Doar citire](images/mcp_04_cheie_noua.png)

- Dacă Odoo cere parola, introduceți-o și apăsați **Confirmare parolă**.
- Copiați cheia în aplicația AI, apoi apăsați **Terminat!**. Cheia nu mai poate fi afișată ulterior.

![Cheia generată, afișată o singură dată](images/mcp_05_cheie_gata.png)

Cheia funcționează numai pentru asistentul AI, în limita politicii. În aplicația AI, antetul de conectare se numește `Authorization` și conține cuvântul `Bearer`, urmat de cheie.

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

Modificarea este posibilă numai dacă administratorul a permis-o. Odoo nu mai cere o confirmare: modificarea se face imediat, în numele utilizatorului conectat.

:::{warning}
Aplicațiile AI oferă și opțiunea de a aproba automat toate acțiunile. Nu o activați pentru creare și modificare.
:::

## 6. Opriți accesul

Pentru o aplicație conectată prin pagina **Conectare aplicație AI**:

- Deschideți **Server MCP → Accesul meu → Conexiuni OAuth**.
- În dreptul aplicației, apăsați **Revocare** ①, apoi confirmați.

![Conexiunea aplicației Claude, cu ① butonul Revocare](images/mcp_06_revocare.png)

Pentru o aplicație conectată cu cheie:

- Apăsați pe poza utilizatorului, deschideți **Preferințele mele**, apoi fila **Securitate**.
- La **Chei API**, apăsați **Șterge** ① în dreptul cheii.

![Fila Securitate, cu ① butonul Șterge din dreptul cheii](images/mcp_07_sterge_cheie.png)

Accesul se oprește imediat. Dacă administratorul dezactivează utilizatorul, se opresc toate conexiunile lui.

## Cazuri speciale

| Situația | Ce faceți |
|---|---|
| Meniul **Server MCP** lipsește | Cereți administratorului rolul **Server MCP** pentru utilizator. |
| Aplicația AI nu se poate înregistra sau adresa ei este refuzată | Administratorul trebuie să permită conectarea aplicațiilor web, în setările **OAuth**. |
| Aplicația afișează eroarea 401 | Cheia este greșită, ștearsă sau expirată. Creați o cheie nouă sau conectați din nou aplicația. |
| Aplicația afișează eroarea 403 | Utilizatorul nu are rolul necesar sau adresa de pe care se conectează aplicația nu este permisă. Anunțați administratorul. |
| „Utilizatorul dumneavoastră nu are atribuită o politică MCP.” | Cereți administratorului să atribuie o politică utilizatorului. |
| Asistentul răspunde că un model nu este disponibil | Politica nu include acele date. Cereți administratorului accesul. |
| „Serverul este în modul doar citire.” | Modificările sunt oprite pentru toți utilizatorii. Administratorul le poate permite. |
| „Această conexiune a fost aprobată doar pentru citire.” | Creați o cheie fără **Doar citire** sau conectați din nou aplicația cu **Permitere**. |
| Asistentul primește „\*\*\*” în locul unei valori | Câmpul este mascat intenționat de administrator. |
| Aveți mai multe companii și datele par incomplete | Precizați în întrebare compania pentru care doriți răspunsul. |
| Asistentul răspunde fără date din Odoo | Activați conectorul în conversația curentă și repetați întrebarea. |

## Articole conexe

- [Controlul accesului pentru asistentul AI](control-acces-mcp.md)
- [Întrebări adresate asistentului AI](intreaba-ai.md)
- [Utilizatori și drepturi de acces](../administrare/utilizatori.md)
