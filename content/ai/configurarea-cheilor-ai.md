# Conectarea conturilor AI

Funcțiile AI din Odoo folosesc un cont ChatGPT sau Google Gemini, pe care îl conectați cu o cheie API. Cheia este un cod secret, generat în contul de la furnizor, prin care Odoo trimite cererile în numele companiei.

## Înainte de a începe

- Verificați că aveți drepturi de administrator, deoarece numai administratorii pot modifica setările aplicației **AI**.
- Creați un cont pentru acces prin API la OpenAI, la Google sau la ambii furnizori, apoi generați câte o cheie.
- Stabiliți în companie ce date pot fi trimise unui furnizor extern, mai ales dacă lucrați cu date personale.

:::{important}
Furnizorul facturează separat cererile făcute cu cheia dumneavoastră. Verificați tarifele și limitele de consum în contul de la furnizor, înainte de a da acces întregii echipe.
:::

## 1. Alegeți furnizorul potrivit

Tabelul arată ce cont cere fiecare funcție, cu agenții creați implicit de Odoo.

| Funcția | Contul necesar |
|---|---|
| **Întreabă AI**, din bara de sus sau din căutare | Google Gemini |
| Conversația despre o înregistrare, textele și e-mailurile | ChatGPT |
| Transcrierea vocală și rezumatul ei | ChatGPT |
| Sortarea documentelor, câmpurile AI și automatizările | ChatGPT |
| Agenții creați de dumneavoastră | contul cerut de modelul ales pe agent |

Dacă vreți toate funcțiile din acest capitol, conectați ambele conturi.

## 2. Introduceți cheile

- Deschideți **AI → Configurare → Setări** și căutați secțiunea cu furnizorii.
- Pentru OpenAI, bifați **Folosește propriul cont ChatGPT**, apoi lipiți cheia în câmpul care apare.
- Pentru Google, bifați **Folosește propriul cont Google Gemini**, apoi lipiți cheia generată în contul Google.
- Apăsați **Salvează**, pentru ca setările să devină active pentru toți utilizatorii.

![Setările aplicației AI, cu ① contul ChatGPT, ② contul Google Gemini și ③ butonul Salvează](images/che_01_setari.png)

:::{important}
Nu trimiteți cheia prin e-mail sau prin chat. Oricine o are poate face cereri care se plătesc din contul companiei.
:::

## 3. Verificați conexiunea

- Apăsați pictograma AI din bara de sus a ecranului principal și scrieți o întrebare scurtă, pentru a verifica Google Gemini.
- Deschideți o comandă sau un contact, apăsați aceeași pictogramă și cereți un rezumat, pentru a verifica ChatGPT.

Dacă primiți un răspuns în ambele conversații, cheile sunt acceptate și puteți folosi funcțiile AI.

## Cazuri speciale

| Situația | Ce faceți |
|---|---|
| Apare mesajul „Set up your google API key in the settings to use this AI feature.” | Lipsește cheia furnizorului numit în mesaj. Apăsați **Go to Settings** și introduceți cheia, dacă sunteți administrator. |
| Apare mesajul „Cheia API pare incorectă” | Copiați din nou cheia din contul furnizorului, fără spații la început sau la sfârșit. |
| Ați șters cheia din contul furnizorului | Generați o cheie nouă și înlocuiți-o în setări, deoarece cheia ștearsă nu mai este acceptată. |

![Fereastra afișată când lipsește cheia, cu butonul Go to Settings](images/che_03_lipsa.png)

## Articole conexe

- [Întrebări adresate asistentului AI](intreaba-ai.md)
- [Agenți AI proprii](agenti-ai.md)

**Proces:** AI001
