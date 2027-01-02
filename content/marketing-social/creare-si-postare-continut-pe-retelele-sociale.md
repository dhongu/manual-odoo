# Creare și postare conținut pe rețelele sociale

Acest articol arată cum pregătiți o postare pentru conturile sociale ale firmei și cum o publicați sau o programați.

Vedeți și [documentația standard Odoo 19](https://www.odoo.com/documentation/19.0/ro/applications/marketing/social_marketing/social_posts.html).

## Înainte de a începe

- Aplicația **Marketing social** este instalată.
- Aveți drepturi în **Marketing social**.
- Aveți acces de administrare la paginile sociale ale firmei.

## 1. Conectați conturile (o singură dată)

- Deschideți **Marketing social → Configurare → Social media**.
- Pe rețeaua dorită, apăsați **Link Cont**.
- Urmați pașii ceruți de rețeaua socială, apoi reveniți în Odoo.

Sunt disponibile Facebook, Instagram, LinkedIn, X și YouTube, în funcție de modulele instalate.

Vedeți conturile conectate în **Configurare → Conturi Sociale**.

![Rețelele sociale disponibile, cu butoanele de conectare pentru Facebook și LinkedIn](images/mso1_retele.png)

## 2. Creați postarea

- Deschideți **Marketing social → Postări**.
- Apăsați **Nou(ă)**.

![Lista postărilor, cu butonul Nou(ă)](images/mso2_postari.png)

## 3. Completați postarea

- La **Postează pe**, bifați conturile pe care publicați.
- În **Mesaj**, scrieți textul postării.
- Cu butonul **Atașare Imagine**, adăugați imagini.
- Opțional, selectați **Campanie**.
- La **Când**, alegeți **Trimite acum** sau **Programează mai târziu**.
- Pentru programare, completați **Dată planificată**.

Mesajul se poate completa numai după conectarea unui cont. Fără cont, Odoo afișează **Link Conturi Sociale înainte de a publica.**

![Formularul unei postări fără cont conectat, cu programarea și data completate](images/mso3_postare.png)

Verificați previzualizarea din dreapta, pentru fiecare rețea. Pentru texte diferite pe rețele, activați **Împarte pe rețea**.

## 4. Programați postarea

- Apăsați **Programare**.

Postarea trece în starea **Programat**. Odoo o publică la data aleasă.

![Data de publicare completată și butonul Programare](images/mso4_programare.png)

## 5. Publicați acum

- La **Când**, alegeți **Trimite acum**.
- Verificați conturile, textul și imaginile.
- Apăsați **Postează**.

:::{warning}
Postarea se publică imediat, fără o fereastră de confirmare. Verificați totul înainte.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Nu puteți scrie mesajul. | Conectați un cont sau cereți administratorului acces. |
| Data aleasă este în trecut. | Odoo nu programează postarea. Alegeți o dată viitoare. |
| Textul este prea lung pentru o rețea. | Scurtați textul sau separați textele pe rețele. |
| Vreți să modificați o postare programată. | Apăsați **Anulează**, modificați și programați din nou. |
| Vreți să publicați mai devreme o postare programată. | Apăsați **Postează Acum** pe postare. |

Pentru gruparea postărilor, vedeți [Creare campanie de marketing social](creare-campanie-de-marketing-social.md).

**Proces:** MKTS001
