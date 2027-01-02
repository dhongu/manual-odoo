# Bannerul de consimțământ pentru cookie-uri

Un cookie este un fișier mic pe care site-ul îl păstrează în browserul vizitatorului. Cele fără de care magazinul nu funcționează (autentificarea, coșul, alegerea despre cookie-uri) se pun fără acord. Pentru statistici și reclamă aveți nevoie de acordul vizitatorului înainte de folosirea lor, pentru că datele lui ajung și la alte firme. El trebuie să poată refuza la fel de ușor cum acceptă și să se poată răzgândi.

Din 22 noiembrie 2026, Legea 219/2026 cere ca refuzul să fie oferit direct, la același nivel cu acceptarea, fără opțiuni bifate dinainte. Tot ea cere dovada acordului și a momentului în care a fost dat. Site-urile existente au la dispoziție 120 de zile pentru conformare.

Odoo are o bară standard cu butoanele **Doar esențiale** și **Sunt de acoord** (scris așa pe ecran). Ea nu permite alegerea pe categorii și nu păstrează nicio dovadă. Bannerul descris aici o înlocuiește: oferă alegerea pe categorii, transmite alegerea către Google prin semnalele Consent Mode v2 și o consemnează într-un jurnal.

## Înainte de a începe

- Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.
- Aveți nevoie de drept de administrator pentru setări.
- Faceți lista serviciilor externe din site: statistici, pixeli de reclamă, videoclipuri, hărți, chat.
- Pregătiți textul politicii de cookie-uri și adresa de contact pentru cererile despre date.

## 1. Activați bannerul

Deschideți **Pagină web → Configurare → Setări**, blocul **Consimțământ pentru cookie-uri**.

1. Bifați **Activează consimțământul granular** ①.
2. La **Eticheta Google înainte de consimțământ** ② alegeți **De bază: încărcare după consimțământ**. Valoarea inițială, **Avansat: încărcare cu valori implicite refuzate**, contactează Google, cu adresa IP a vizitatorului, înainte de acord. Diferența se vede la pasul 5.
3. Verificați **Versiunea politicii de consimțământ** ③, în exemplu `1.0`.
4. Stabiliți **Valabilitatea consimțământului (zile)** ④, în exemplu 365.
5. Mai jos, în blocul **Urmărire și SEO**, lăsați **Bară Cookies** ⑤ nebifată. Bannerul funcționează fără ea, iar bifarea ei produce problemele din tabelul de la final.
6. Apăsați **Salvează**.

Lăsați bifată și opțiunea **Anonimizează adresele IP**. **Păstrarea jurnalului de consimțământ (zile)** arată cât se țin dovezile. GDPR nu fixează o durată pentru acord, dar se recomandă reînnoirea lui periodică.

![Setările site-ului: consimțământul granular, eticheta Google, versiunea, valabilitatea și Bară Cookies](images/ckk_01_setari.png)

## 2. Verificați ce vede vizitatorul

Deschideți site-ul într-o fereastră privată. Jos apare bannerul **Apreciem confidențialitatea ta**, cu butoanele **Refuză toate** ①, **Personalizează** ② și **Acceptă toate** ③. După o decizie, bannerul nu mai apare la următoarele pagini.

![Bannerul la prima vizită](images/ckk_02_banner.png)

**Personalizează** deschide fereastra **Preferințe pentru cookie-uri**. Categoria **Strict necesare** nu poate fi oprită. Celelalte sunt **Funcționale**, **Analiză și statistici**, **Personalizare** și **Marketing și publicitate**, toate oprite la început. În exemplu, vizitatorul pornește numai **Analiză și statistici** ① și apasă **Salvează preferințele** ②.

![Preferințele, cu numai Analiză și statistici pornită](images/ckk_03_preferinte.png)

Ca să își schimbe alegerea, vizitatorul apasă butonul rotund cu scut ① sau legătura **Setări cookie-uri** ② din subsol. La retragerea acordului, Odoo șterge și cookie-urile Google Analytics, Google Ads și Meta ale site-ului pentru scopurile refuzate. Datele deja trimise nu pot fi aduse înapoi.

![Butonul cu scut și legătura Setări cookie-uri din subsol](images/ckk_04_redeschidere.png)

Textele, descrierile și categoriile se administrează din **Pagină web → Consimțământ pentru cookie-uri → Categorii**. Meniul apare numai cu rolul de la pasul 4. La o categorie, fila **Domenii blocate** cuprinde adresele serviciilor ținute până la acord.

## 3. Completați politica de cookie-uri

Bannerul și subsolul trimit la pagina **Politica privind cookie-urile**, de la adresa `/cookie-policy`. Deschideți-o și editați-o din constructorul de site. Textul livrat este un model, nu politica firmei dumneavoastră.

1. Înlocuiți adresa `privacy@example.com` ① cu adresa dumneavoastră de contact.
2. Păstrați butonul **Gestionează preferințele pentru cookie-uri** ②.
3. Actualizați de mână numărul de la **Versiunea politicii** ③ de câte ori schimbați versiunea în setări. Pagina nu îl preia singură.
4. Adăugați lista cookie-urilor și a furnizorilor folosiți. Verificați afirmația că transferurile au loc numai după acordul pentru Marketing: în modul **Avansat**, eticheta Google se încarcă înainte de orice acord.

![Pagina politicii: contactul, butonul de preferințe și versiunea](images/ckk_05_politica.png)

## 4. Găsiți dovada acordului

Jurnalul se vede numai cu rolul **Manager de consimțământ pentru cookie-uri**, ales în fișa utilizatorului, câmpul **Pagină web**. Câmpul primește un singur rol, deci cine primește acest rol nu mai poate fi ales acolo și ca editor de site. Unui administrator lista nu îi oferă rolul; cereți consultantului să îl adauge din fișa grupului.

Deschideți **Pagină web → Consimțământ pentru cookie-uri → Jurnale de audit**. Fiecare decizie este un rând cu data, identificatorul vizitatorului, **Acțiune**, **Sursa**, site-ul și versiunea. Rândurile nu se pot modifica. În exemplu, rândul încadrat ① este **Salvare personalizată** din **Fereastră de preferințe**.

![Jurnalul de consimțământ](images/ckk_06_jurnal.png)

Rândul deschis arată categoriile, semnalele Google, adresa IP (anonimizată, dacă opțiunea este bifată), browserul, pagina și o sumă de control. Pentru o cerere a unei persoane, cereți-i valoarea cookie-ului `consent_mode_uuid` din browserul ei.

- **Vezi istoricul vizitatorului** ① arată toate deciziile lui.
- **Șterge istoricul vizitatorului** ② le șterge definitiv, după confirmare. Pierdeți și dovada acordului, pe care trebuie să o puteți prezenta. Nu ștergeți istoricul cât timp folosiți acordul.
- Fișierul CSV cu istoricul se descarcă de la adresa `/consent/export/` urmată de identificator, cât sunteți autentificat cu acest rol.

![O înregistrare din jurnal, cu butoanele de istoric și ștergere](images/ckk_07_inregistrare.png)

## 5. Verificați din browser că statisticile așteaptă acordul

Într-o fereastră privată nouă, deschideți instrumentele pentru dezvoltatori (de obicei tasta F12) și reîncărcați pagina, fără să alegeți nimic în banner.

1. În fila **Console**, scrieți `dataLayer`. Trebuie să vedeți `consent_mode_default`, cu `analytics_storage`, `ad_storage`, `ad_user_data` și `ad_personalization` pe `denied`.
2. În fila **Network**, căutați `google`. În modul **De bază** nu trebuie să apară `googletagmanager.com`. În modul **Avansat** apare: eticheta se încarcă cu semnalele refuzate și este gândită să trimită pinguri fără cookie-uri.
3. În fila **Application** (în Firefox, **Storage**), la cookie-uri, nu trebuie să existe cookie-uri care încep cu `_ga`, `_gcl` sau `_fbp`.
4. Acceptați numai **Analiză și statistici**. În `dataLayer` apare `consent_mode_update`, cu `analytics_storage` pe `granted` și semnalele de reclamă pe `denied`.
5. Reîncărcați pagina. Bannerul nu mai apare, iar alegerea se păstrează.

Recomandăm modul **De bază**. În modul **Avansat**, pingurile pot cere și ele acordul vizitatorului, chiar fără cookie-uri.

Fonturile site-ului pot fi încărcate tot de la Google (`fonts.googleapis.com`), iar bannerul nu le controlează: adresa IP ajunge la Google înainte de acord. Găzduiți fonturile pe site.

## 6. Verificați scripturile adăugate de mână

Nu presupuneți că bannerul blochează orice cod pus de dumneavoastră în site.

| Cod adăugat în site | Ce se întâmplă înainte de acord |
|---|---|
| Fragment obișnuit de pixel care încarcă un script de la o adresă din **Domenii blocate** | Scriptul este ținut. Pornește după acordul pentru categoria respectivă, de la pagina următoare. |
| Etichetă `<script src>` sau cadru către Facebook, TikTok, YouTube și alte servicii din lista standard Odoo | Este ținut până la acceptarea tuturor categoriilor. |
| Serviciu a cărui adresă nu este în nicio listă | **Nu este blocat.** Adăugați domeniul la categoria potrivită înainte de a publica codul. |
| Imagine de urmărire (`<img>`) sau cod care scrie direct un cookie | **Nu este blocat**, nici dacă adresa este în listă. Nu îl publicați până nu găsiți o variantă care așteaptă acordul. |

După orice adăugare, repetați verificarea de la pasul 5 și căutați în **Network** adresa serviciului nou.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ați schimbat politica. | Schimbați versiunea, de exemplu în `1.1`, și textul paginii. Bannerul apare din nou tuturor. |
| A trecut perioada de valabilitate. | Bannerul apare din nou. Cu valoarea 0, alegerea nu expiră în setări, dar cookie-ul tot dispare după un an. |
| Aveți mai multe site-uri. | Activarea, versiunea, valabilitatea, păstrarea și anonimizarea sunt comune. Modul etichetei Google, identificatorul Google și **Bară Cookies** se aleg pe site. O categorie se poate limita la anumite **Site-uri web**. Verificați politica pe fiecare site. |
| Ați bifat **Bară Cookies**. | Apare în subsol legătura **Actualizează preferințele pentru cookie-uri**, care nu deschide nimic. Scripturile puse direct în codul site-ului pot rămâne blocate și după acceptare, iar un pixel poate cere acceptarea tuturor categoriilor. Debifați opțiunea. |
| Păstrarea jurnalului. | Rândurile vechi se șterg zilnic, dar nu mai devreme de expirarea acordului pe care îl dovedesc. |

## Articole conexe

- [Comandă online în calitate de client](comanda-online-in-calitate-de-client.md)
- [Creare și gestionare website](creare-si-gestionare-website.md)
