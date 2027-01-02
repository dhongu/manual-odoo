# Retragerea clientului din contract

Consumatorul care cumpără la distanță se poate retrage din contract într-un termen legal, fără să dea un motiv. În Odoo, clientul trimite singur retragerea din pagina comenzii, iar echipa dumneavoastră urmărește returul și rambursarea.

Articolul folosește un exemplu cu două veioze și o draperie făcută la comandă, din care clientul returnează o veioză.

## Alegeți varianta

Odoo 20 are un formular standard de retragere pentru site, iar funcția noastră adaugă registrul, termenele și returul.

| | Formularul standard | Funcția de retragere |
|---|---|---|
| Unde ajunge clientul | O pagină a site-ului, creată de dumneavoastră | Butonul din pagina comenzii |
| Ce completează | Adresa de e-mail și numărul comenzii | Produsele și cantitățile |
| Termenul de retragere | Nu se verifică | Se calculează pe comandă |
| Produsele exceptate | Nu se verifică | Sunt marcate și nu se pot selecta |
| Dovada pentru client | Un e-mail cu numărul comenzii, fără produse, dată și oră în text | Un e-mail cu document PDF, cu data și ora |
| Urmărirea | Un mesaj pe comandă și, opțional, o sarcină | Registru, cu termen de rambursare |
| Returul mărfii | Se face separat | Se pregătește automat |

Pașii 1–7 descriu funcția de retragere. Formularul standard este la [pasul 8](#formularul-standard).

:::{important}
Formularul standard, fără modificări, nu are toate elementele cerute de lege pentru vânzarea online. Nu îl folosiți singur înainte de verificarea juristului.
:::

## Înainte de a începe

- Pentru pașii 1–7, funcția de retragere este instalată în baza dumneavoastră.
- Serverul de e-mail funcționează și compania are o adresă de e-mail, deoarece clientul trebuie să primească o confirmare.
- Comenzile au un agent de vânzări, care primește sarcinile legate de retragere.
- Ați verificat cu un jurist ce produse sunt exceptate și ce informații primește clientul înainte de cumpărare.

## 1. Verificați setările

- Deschideți **Vânzări → Configurare → Setări**, secțiunea **Retragere din contract**.
- Verificați că este activată **Funcția de retragere**.
- Păstrați **Termen de rambursare (zile)** la 14.
- La **Perioadă de retragere (zile)**, adăugați la cele 14 zile legale durata obișnuită a livrării.
- În **Execuția retragerii**, selectați **Anulează sau returnează marfa**, pentru ca Odoo să pregătească singur returul.

![Secțiunea Retragere din contract, cu valorile implicite ale termenelor și cu modul de execuție](images/rtg_01_setari.png)

Păstrați debifată opțiunea **Folosește butonul nativ Odoo**. Ea ascunde butonul din pagina comenzii, iar formularul standard nu îl înlocuiește acolo.

Cu opțiunea **Manual**, Odoo înregistrează retragerea, dar livrarea și returul rămân în grija dumneavoastră.

## 2. Marcați produsele exceptate

Unele bunuri nu se pot returna prin retragere, de exemplu cele făcute după specificațiile clientului sau cele care se deteriorează rapid.

- Deschideți fișa produsului, pagina **Vânzări**.
- În **Excepție de la retragere** ①, selectați motivul.

![Draperia făcută la comandă, exceptată de la retragere](images/rtg_02_exceptie.png)

Dacă excepția este valabilă pentru o categorie întreagă, selectați-o pe categoria de produse.

:::{warning}
Marcați numai produsele care se încadrează într-o excepție din lege. Clientul vede excepția în pagina de retragere.
:::

## 3. Verificați termenul pe comandă

După livrarea întregii comenzi, Odoo calculează **Termen de retragere** ①.

![Comanda livrată, cu termenul de retragere](images/rtg_03_comanda.png)

Odoo numără de la validarea livrării în depozit, iar termenul legal începe când clientul primește coletul. De aceea adăugați durata livrării în setări. Dacă un colet întârzie mai mult, acceptați retragerea trimisă în termenul legal.

## 4. Ce face clientul

Clientul deschide comanda din e-mail sau din contul lui și apasă **Retrage-te din acest contract aici**.

![Secțiunea Drept de retragere din pagina comenzii, cu butonul și cu termenul](images/rtg_04_portal.png)

El alege cantitatea pe care o returnează și poate adăuga un motiv, dar nu este obligat. Produsele exceptate apar în listă, fără posibilitatea de a le selecta.

![Pagina de retragere, cu o veioză selectată și cu draperia exceptată](images/rtg_05_recap.png)

După ce apasă **Confirmă retragerea**, clientul vede data și ora înregistrării. Odoo îi trimite și un e-mail cu dovada în format PDF.

![Pagina cu retragerea înregistrată](images/rtg_06_stare.png)

## 5. Verificați retragerea

- Deschideți **Vânzări → Comenzi → Retrageri**.

![Registrul retragerilor, cu termenul de rambursare și cu starea](images/rtg_07_registru.png)

- Deschideți retragerea și verificați articolele, **Termen de rambursare** și **Confirmată la**.

![Retragerea confirmată, cu butonul spre retur](images/rtg_08_fisa.png)

Dacă **Confirmată la** este gol, clientul nu a primit confirmarea. Verificați adresa și serverul de e-mail, apoi apăsați **Retrimite confirmarea**.

## 6. Recepționați marfa

Dacă marfa a fost livrată, Odoo a creat deja returul. Dacă nu plecase, Odoo anulează livrarea sau o reduce cu aceste produse.

- Pe retragere, apăsați butonul **Retururi** ①, vizibil în imaginea de mai sus.
- După ce primiți marfa, verificați-i starea și cantitatea, apoi apăsați **Validează**.

![Returul pregătit, cu veioza pe care o trimite clientul](images/rtg_09_retur.png)

## 7. Rambursați clientul

Retragerea nu creează nota de credit și nici plata, deci le faceți separat.

- Deschideți factura și apăsați **Notă credit**, apoi **Stornare**.
- Pe nota de credit în ciornă, păstrați articolele returnate și costul livrării, dacă îl restituiți.
- Apăsați **Confirmă**.

![Nota de credit pentru veioza returnată](images/rtg_10_nota_credit.png)

- Restituiți banii prin aceeași metodă cu care a plătit clientul, până la **Termen de rambursare**.
- Pe retragere, apăsați **Marchează ca rambursat**.

Puteți amâna plata până primiți marfa sau dovada că a fost trimisă, oricare vine prima. Nu puteți amâna dacă v-ați oferit să ridicați marfa.

La retragerea din toată comanda, restituiți și livrarea inițială, cel mult la costul livrării standard. La retragerea parțială, întrebați juristul.

(formularul-standard)=
## 8. Folosiți formularul standard

Formularul standard se adaugă pe o pagină a site-ului și cere aplicația de comerț electronic.

- În **Pagină web**, creați o pagină pentru retragere și deschideți editorul.
- Din **Blocuri → Contact & Formulare**, adăugați un bloc cu formular.
- Apăsați pe formular, apoi în panoul **Stil** deschideți **Formular**.
- La **Acțiune**, selectați **Solicită retragerea**.
- În **Emailurile destinatarilor**, introduceți adresele colegilor care primesc cererile.
- Schimbați titlul și textul blocului, apoi salvați și publicați pagina.

![Editorul site-ului, cu acțiunea Solicită retragerea pe formular](images/rtg_11_editor.png)

Dacă selectați și un **Proiect**, Odoo creează acolo câte o sarcină pentru fiecare cerere. Puneți un link vizibil către pagină, de exemplu în subsolul site-ului.

Clientul introduce adresa de e-mail și numărul comenzii. Dacă ele nu se potrivesc cu o comandă confirmată, Odoo afișează mesajul „Nu am găsit nicio comandă…”.

După trimitere, clientul și colegii primesc câte un e-mail, iar cererea apare ca mesaj pe comandă. Odoo nu oprește livrarea și nu creează returul, deci preluați cererea imediat:

- Întrebați clientul dacă se retrage din toată comanda sau numai pentru unele produse.
- Dacă marfa nu a plecat, opriți livrarea pentru produsele la care clientul renunță.
- Dacă marfa a plecat, faceți returul. Vedeți [Retur produse stocabile](retur-produse-stocabile.md).
- Notați pe comandă termenul de rambursare: 14 zile de la data la care clientul a trimis retragerea.
- Faceți nota de credit și plata ca la pasul 7, fără butonul **Marchează ca rambursat**.

:::{important}
E-mailul standard vorbește despre anularea comenzii și despre analizarea cererii. Retragerea este însă un drept al clientului și nu are nevoie de aprobare.
:::

Înainte de publicare, cereți juristului să verifice:

- numele clientului, care lipsește din formularul standard;
- butonul de trimitere, care trebuie să arate clar că clientul confirmă retragerea;
- e-mailul, care trebuie să conțină declarația clientului, data și ora trimiterii.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Clientul anunță retragerea prin telefon sau prin e-mail. | Retragerea este valabilă și fără formularul din Odoo. La telefon, notați data și cereți o confirmare scrisă, dar nu o impuneți. Urmați apoi pașii 6 și 7. |
| Termenul a trecut, iar butonul din portal este inactiv. | Verificați când a primit clientul coletul. Dacă este încă în termen, înregistrați retragerea manual. Dacă nu l-ați informat despre dreptul de retragere, termenul se poate prelungi cu 12 luni, deci întrebați juristul. |
| Retragerea are o sarcină cu marfă care trebuie tratată manual. | Odoo nu a găsit livrarea potrivită. Corectați stocul pentru cantitatea din sarcină. |
| Marfa se întoarce cu urme de folosire. | Nu refuzați returul. Puteți reduce suma numai pentru folosirea care depășește verificarea normală a produsului. Nu o reduceți dacă nu ați informat clientul despre dreptul de retragere. |
| Produsul este defect. | În termenul de retragere, clientul poate alege retragerea sau garanția. După termen, tratați cazul ca reclamație. Vedeți [Retururi și garanții](retururi-si-garantii-rma.md). |
| Clientul este o firmă. | Dreptul de retragere este pentru consumatori. Aplicați condițiile din contract. |

## Articole conexe

- [Retur produse stocabile](retur-produse-stocabile.md)
- [Retururi și garanții](retururi-si-garantii-rma.md)

**Proces:** VZ024
