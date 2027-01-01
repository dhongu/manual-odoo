# Conectarea la ANAF: token SPV și certificat local

Odoo comunică cu ANAF pe două căi, iar fiecare are nevoie de o autorizare proprie. Pentru e-Factura și mesajele SPV, Odoo folosește un **token SPV**, pe care îl obțineți o singură dată cu certificatul digital și care apoi se reînnoiește automat. Pentru operațiile care cer certificatul la fiecare folosire, Odoo comunică cu aplicația **Terrabit Connect**, instalată pe calculatorul la care este conectat certificatul.

Acest articol este pentru administratorul bazei și pentru persoana care deține certificatul digital. Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Ce conexiune vă trebuie

| Operațiune | Conexiunea folosită |
|---|---|
| Trimiterea facturilor în e-Factura și primirea facturilor de la furnizori | Token SPV |
| Citirea listei de mesaje SPV | Token SPV |
| Validarea unei declarații cu programul ANAF, direct din Odoo | Terrabit Connect |
| Încărcarea unei declarații prin stația contabilului | Terrabit Connect |
| Încărcarea manuală a declarației pe portalul ANAF | Nicio conexiune din Odoo |

Multe firme au nevoie doar de token. Instalați Terrabit Connect dacă doriți să validați declarațiile fără să părăsiți Odoo.

## Înainte de a începe

- Aveți drept de administrator în Odoo, iar pentru Terrabit Connect și drept de administrator în **Contabilitate**.
- Codul fiscal al companiei este completat în **Setări → Utilizatori & Companii → Companii**.
- Certificatul digital este valabil și este înrolat în SPV pentru firma dumneavoastră.
- Certificatul este conectat la calculatorul de pe care lucrați, iar programul lui este instalat.

## 1. Obțineți tokenul SPV

Aplicația este deja înregistrată la ANAF de către Terrabit, deci nu trebuie să vă creați un cont de dezvoltator. Trebuie doar să confirmați accesul cu certificatul firmei.

- Conectați certificatul la calculator, apoi deschideți browserul.
- Deschideți **Contabilitate → Configurare → Setări** și mergeți la detaliile e-Factura.
- Apăsați **Generează token IAP** ①.

![Setările e-Factura, cu butonul Generează token IAP și opțiunea Utilizează mediu de testare](images/anaf_02_token.png)

- În pagina care se deschide, verificați firma și adresa bazei Odoo. Dacă ambele sunt corecte, confirmați și continuați la ANAF.
- Alegeți certificatul firmei și introduceți codul PIN în fereastra programului de certificat.
- Reveniți în Odoo și reîncărcați pagina de setări.

Câmpul **Token de acces** este acum completat, iar lângă el vedeți datele de expirare. Nu trebuie să copiați tokenul și nu trebuie să îl trimiteți nimănui: cine îl are poate lucra cu e-Factura în numele firmei.

Dacă baza este găzduită pe Odoo Online, butonul se numește **Generează token (Terrabit)**. Prima apăsare activează serviciul, iar a doua deschide pagina de autorizare. O autorizare reușită consumă un credit Terrabit, pe care îl verificați în **Setări → Credite Terrabit → Servicii și credite**. Reînnoirile nu consumă credite.

## 2. Treceți de pe mediul de testare pe cel real

Opțiunea **Utilizează mediu de testare** ② este bifată implicit, pentru ca primele încercări să nu ajungă la ANAF ca facturi reale. Cât timp rămâne bifată, facturile trimise nu sunt considerate depuse.

- După ce ați terminat probele, debifați **Utilizează mediu de testare** și apăsați **Salvează**.
- Trimiteți o factură reală și urmăriți răspunsul, după pașii din [e-Factura pentru clienți](../contabilitate/e-factura-clienti.md).

Pe o copie a bazei, folosită pentru teste, lăsați opțiunea bifată și nu generați un token nou. Autorizarea aparține bazei reale.

## 3. Urmăriți valabilitatea tokenului

Tokenul de acces este valabil aproximativ 90 de zile. Serverul Terrabit îl reînnoiește înainte de expirare, așa că în mod obișnuit nu aveți nimic de făcut.

Reînnoirea se poate opri, de exemplu dacă ANAF retrage autorizarea. În acest caz, în setări apare mesajul „Token expirat — este necesară re-autorizarea cu certificatul digital.”, iar butonul de generare devine din nou vizibil. Reluați pasul 1 cu certificatul conectat.

Fiecare companie din bază are tokenul ei. Dacă lucrați cu mai multe companii, selectați compania din dreapta sus și repetați pașii pentru fiecare.

## 4. Înregistrați stația cu certificatul

Terrabit Connect rulează pe calculatorul contabilului și întreabă periodic Odoo dacă are ceva de lucru. Conexiunea pleacă întotdeauna de la calculator spre Odoo, deci nu trebuie să deschideți accesul din internet către rețeaua firmei.

- Deschideți **Contabilitate → Configurare → Stație ANAF** și apăsați **Nou(ă)**.
- Scrieți un nume ușor de recunoscut, de exemplu „Calculator contabilitate”, și salvați. Odoo generează automat **Cheie API**.
- Apăsați **Descarcă config** ③ pentru a salva fișierul de configurare al stației.

![Stația cu data ultimei conectări, certificatul detectat și butoanele Ping și Descarcă config](images/anaf_01_statie.png)

Fișierul conține cheia stației. Copiați-l direct pe calculatorul contabilului și ștergeți copiile, la fel ca în cazul unei parole.

## 5. Instalați Terrabit Connect pe stație

- Instalați Terrabit Connect pe calculatorul la care este conectat certificatul. Cereți programul de instalare de la consultantul Terrabit.
- În setările aplicației, importați fișierul de configurare descărcat la pasul anterior și porniți aplicația.
- Reveniți în Odoo, pe fișa stației, și reîncărcați pagina.

Dacă legătura funcționează, **Văzut ultima dată** ① arată o oră din ultimele minute, iar **Certificat (subiect)** arată titularul certificatului. Verificați că titularul este persoana care semnează pentru firmă.

Lăsați calculatorul pornit și aplicația deschisă atunci când lucrați cu declarațiile. Dacă stația este oprită, cererile așteaptă și se execută după ce o porniți din nou.

Pentru validarea declarațiilor, pe stație mai sunt necesare Java și programul ANAF DUKIntegrator, cu pachetele declarațiilor pe care le depuneți. Pașii de lucru sunt în [Validarea și depunerea declarațiilor ANAF](../contabilitate/depunere-declaratii.md).

## 6. Urmăriți cererile trimise stației

Fiecare operațiune cerută din Odoo devine un job, pe care stația îl preia și îl execută.

- Deschideți **Contabilitate → Configurare → Joburi TC**.
- Verificați starea jobului: **În așteptare**, **Preluat**, **Finalizat** sau **Eroare**.
- La **Eroare**, deschideți jobul și citiți pagina cu eroarea înainte de a-l relua.

Nu reluați un job de încărcare la ANAF până când nu verificați în SPV că fișierul nu a ajuns deja. Altfel, puteți depune aceeași declarație de două ori.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Apare mesajul „Please set a VAT number for company …”. | Completați codul fiscal al companiei și apăsați din nou butonul. |
| Pagina de autorizare arată „Cont neasociat unei firme”. | Nu continuați. Contactați suportul Terrabit. |
| Pagina de autorizare arată altă firmă sau altă adresă. | Închideți pagina fără să confirmați și verificați compania selectată în Odoo. |
| Pe Odoo Online apare „Not enough credits”. | Cumpărați credite din **Setări → Credite Terrabit → Servicii și credite**, apoi reluați autorizarea. |
| **Văzut ultima dată** rămâne gol sau este mai vechi de o oră. | Verificați că aplicația este pornită, apoi importați din nou fișierul de configurare. |
| Cineva neautorizat a văzut cheia stației. | Apăsați **Regenerează cheia**, descărcați o configurație nouă și importați-o pe stație. Cheia veche nu mai funcționează. |
| Ați înlocuit certificatul digital. | Conectați certificatul nou la stație și verificați titularul. Dacă tokenul SPV nu se mai reînnoiește, reluați pasul 1. |

## Articole conexe

- [e-Factura pentru clienți](../contabilitate/e-factura-clienti.md)
- [Mesaje SPV](../contabilitate/mesaje-spv.md)
- [Validarea și depunerea declarațiilor ANAF](../contabilitate/depunere-declaratii.md)
