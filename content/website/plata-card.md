# Plata online cu cardul

Clientul care plătește cu cardul în magazinul online își achită comanda pe loc. Dumneavoastră vedeți comanda confirmată și încasarea înregistrată, fără să urmăriți extrasul pentru fiecare client. Cardul se introduce pe pagina sau în fereastra procesatorului de plăți (banca sau firma cu care aveți contract).

Articolul descrie pașii comuni tuturor procesatorilor: ce pregătiți, cum configurați, ce vede clientul, cum urmăriți plata și cum restituiți banii. Particularitățile fiecăruia sunt în [Plata cu cardul: procesatori](plata-card-procesatori.md). Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

În exemplu, clientul Andrei Demo cumpără 2 scaune de birou a câte 450,00 lei fără TVA, în total **1.089,00 lei** cu TVA 21%.

## Înainte de a începe

Cereți de la bancă sau de la procesator:

- contractul pentru plăți online și monedele permise de el;
- datele de acces pentru mediul de test și, separat, pentru producție;
- modul de încasare: imediată sau în doi pași (autorizare, apoi capturare);
- cum se fac rambursările și în ce termen;
- dacă trebuie să primească de la dumneavoastră o adresă de notificare.

Mai aveți nevoie de un site accesibil din internet prin HTTPS, cu domeniul corect, ca procesatorul să poată trimite rezultatul plății. Produsele și livrarea trebuie să fie configurate. Aveți nevoie de drepturi de administrator contabil.

## 1. Deschideți furnizorul de plată

Mergeți la **Contabilitate (sau Facturare) → Configurare → Plăți online**. Din aplicația site-ului, drumul este **Pagină web → Configurare → Comerț electronic → Plăți**. Fiecare procesator are un card cu două etichete: mediul (**Testează** sau **Producție**) și vizibilitatea (**Publicat** sau **Nepublicat**). Deschideți procesatorul cu care aveți contract ①. Furnizorul **Demo** ② este doar pentru încercări, nu încasează bani.

![Lista furnizorilor de plată, cu BT iPay și Demo încadrați](images/crd_01_furnizori.png)

## 2. Completați datele de acces și jurnalul

Cât timp bifa **Producție** ① este goală, formularul poartă panglica **Mod testare** și folosește mediul de test. În fila **Configurare**, completați datele primite de la procesator. La BT iPay, ele sunt **Utilizator BT iPay** ② și **Parolă BT iPay** ③. Alegeți **Jurnal plată** ④, un jurnal de bancă: aici se înregistrează încasările. Butonul **Publicat / Nepublicat** ⑤ arată dacă furnizorul apare în magazin.

![Fila Configurare a furnizorului BT iPay, cu câmpurile de acces goale](images/crd_02_configurare.png)

Verificați în jurnalul ales, în fila **Plăți de Primit**, că metoda procesatorului are completat **Cont Plată**. Banii stau în acest cont de decontare până când apar în extrasul de bancă.

În fila **Restricții**, limitați **Monede** la cele din contract. Un câmp gol înseamnă toate monedele pe care le permite procesatorul. Tot aici puteți limita țările și suma.

Când bifați sau debifați **Producție**, Odoo publică, respectiv retrage automat furnizorul. Nu lăsați un furnizor în mod de testare publicat pe un magazin deschis publicului: oricine cunoaște un card de test ar putea confirma comenzi.

## 3. Testați, apoi treceți în producție

1. Cu datele de test, publicați furnizorul doar pe durata încercării și parcurgeți o comandă.
2. Treceți datele de producție, bifați **Producție** și verificați că starea este **Publicat**.
3. Faceți o comandă cu o sumă mică, plătită cu un card real.
4. Verificați tranzacția, încasarea și, după câteva zile, intrarea banilor în bancă.
5. Rambursați suma, din Odoo sau din contul procesatorului.

## 4. Ce vede clientul

La pasul de plată, clientul alege furnizorul ① și apasă **Pay now** ③. Textul butonului se configurează și poate apărea în engleză. Furnizorul Demo afișează și lista **Status plată** ②, cu care alegeți rezultatul simulat. La un procesator real, clientul ajunge pe pagina sau în fereastra lui, unde introduce cardul și trece de autentificarea băncii.

![Pasul de plată din magazin cu furnizorul Demo](images/crd_03_plata_magazin.png)

După plată, clientul vede numărul comenzii, suma și mesajul **Plata dvs. a fost procesată.**

![Pagina de confirmare a comenzii după plata reușită](images/crd_04_confirmare.png)

## 5. Verificați comanda și încasarea

Deschideți comanda din **Pagină web → Comerț electronic → Comenzi → Comenzi**. La o plată reușită, comanda este **Comandă de vânzare** ①. În istoric apare mesajul că plata a fost înregistrată, cu legătură spre ea ②.

![Comanda confirmată, cu legătura spre plata înregistrată](images/crd_05_comanda.png)

Dacă în baza dumneavoastră comenzile se confirmă la prima plată, o plată parțială confirmă și ea comanda. Comparați suma tranzacției cu totalul comenzii înainte de livrare.

Tranzacția se deschide din legătura din istoricul comenzii sau din butonul **Tranzacții** de pe furnizor (scoateți filtrul ca să vedeți și plățile neconfirmate). Starea ① spune ce s-a întâmplat. **Referință furnizor** ② este codul cu care găsiți plata la procesator. Fila **Contabilitate** ③ duce la încasare.

![Tranzacția de plată în starea Confirmat](images/crd_06_tranzactie.png)

| Starea tranzacției | Ce înseamnă |
|---|---|
| Ciornă | Clientul a pornit plata, dar nu există încă un răspuns. |
| În așteptare | Procesatorul sau banca nu a dat rezultatul final. Comanda este **Ofertă trimisă**. |
| Autorizat | Suma este blocată pe card, dar neîncasată. Comanda este confirmată. |
| Confirmat | Plata este făcută și se creează încasarea. |
| Anulat(ă) | Plata a fost abandonată, refuzată sau autorizarea a fost anulată. |
| Eroare | Plata a eșuat sau răspunsul nu corespunde. Comanda nu se confirmă. |

La o plată confirmată, Odoo creează o încasare în starea **Plătit**. În exemplu, nota este 512102 (încasări în curs de decontare) = 4111 cu 1.089,00 lei. Conturile pot diferi după configurarea jurnalului. Suma ajunge în contul bancar la reconcilierea extrasului (vedeți [Importul extraselor bancare](../contabilitate/importul-extraselor-bancare.md)). Potriviți încasările la valoarea brută. Comisionul reținut se înregistrează pe 627, după factura sau raportul procesatorului; regimul de TVA se ia tot din acel document.

Plata primită înainte de livrare este avans, iar TVA devine exigibilă la încasare. Emiteți factura cel târziu în ziua de 15 a lunii următoare. Dacă livrați și facturați în aceeași lună, ajunge factura finală. Dacă livrați în altă lună, emiteți [factura de avans](../vanzari/comanda-de-vanzare-cu-factura-de-avans.md). Trimiteți factura în RO e-Factura și pentru persoane fizice, în 5 zile lucrătoare de la emitere.

Factura nu se emite singură, decât dacă bifați **Facturare automată** în **Pagină web → Configurare → Setări**. Cu această bifă, comanda plătită integral primește direct factura finală, chiar dacă nu este livrată. Altfel, o creați de pe comandă. Vedeți [Încasarea comenzilor de vânzare](../vanzari/incasarea-comenzilor.md).

## 6. Capturați suma autorizată

Cu **Captați Valoarea Manual** bifat în fila **Configurare** (numai la procesatorii care permit), plata rămâne **Autorizat**. Pe comandă apar **Captați Tranzacție** ① și **Tranzacție nulă** ②.

![Comanda cu butoanele de capturare și de anulare a autorizării](images/crd_07_capturare.png)

- **Captați Tranzacție** deschide fereastra **Capturare**. Verificați **Valoare de Capturat** și apăsați **Capturare**. Încasarea se creează abia acum, pe o tranzacție nouă cu prefixul **P-**.
- **Tranzacție nulă** eliberează suma de pe card. Folosiți-o dacă nu livrați.

Autorizarea expiră după termenul băncii, deci capturați la livrare, nu peste săptămâni. Starea se poate actualiza cu o mică întârziere.

## 7. Rambursați plata

Deschideți încasarea și apăsați **Retur**. În fereastra **Rambursare**, completați **Valoare de rambursare** ① și apăsați **Retur** ②. În exemplu, clientul returnează un scaun, deci 544,50 lei. Butonul există numai la procesatorii care permit rambursarea din Odoo.

![Fereastra de rambursare cu suma de 544,50 lei](images/crd_08_rambursare.png)

Odoo creează tranzacția **R-** cu sumă negativă ②. Când ajunge **Confirmat** ①, se înregistrează plata de restituire: 4111 = 512102 cu 544,50 lei. Mai puteți rambursa cel mult restul de 544,50 lei.

![Tranzacția de rambursare în starea Confirmat](images/crd_09_retur.png)

Rambursarea nu schimbă comanda și nu emite factură de stornare. Dacă ați facturat, emiteți stornarea din factură și reconciliați-o cu plata de restituire. Dacă marfa a fost livrată, dar nefacturată, emiteți întâi factura. Dacă ați restituit un avans nefacturat, stabiliți cu contabilul cum se declară TVA.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Clientul plătește cu cardul la sediu sau la livrarea cu mașina firmei | Emiteți bon fiscal. Pentru comenzile plătite online și expediate, confirmați cu contabilul că vi se aplică excepția pentru vânzarea prin corespondență. |
| Firma aplică TVA la încasare | Odoo folosește data plății. Comparați-o cu data din extras; dacă sunt în luni diferite, corectați data plății înainte de decontul de TVA. |
| Tranzacția rămâne **În așteptare** | Verificați plata în contul procesatorului. Nu livrați până nu este **Confirmat**. |
| Plata apare cu **Eroare** | Comanda nu este confirmată și clientul poate reîncerca. Citiți motivul pe tranzacție. |
| Clientul a închis fereastra procesatorului | Banii pot fi totuși luați. Verificați în contul procesatorului înainte de a contacta clientul sau de a anula comanda. |
| Suma sau moneda din răspuns diferă de tranzacție | Tranzacția trece în **Eroare** la procesatorii care trimit aceste date. Verificați suma încasată și nu confirmați manual fără ea. |
| Totalul comenzii s-a modificat după plată | Comparați totalul cu suma tranzacției. Încasați diferența separat sau rambursați surplusul. |
| Notificarea nu ajunge | Verificați domeniul, HTTPS și adresa de notificare din contul procesatorului. Vedeți articolul despre procesatori. |
| Furnizorul nu apare în magazin | Verificați că este **Publicat** și că moneda, țara și suma trec de restricții. |

## Articole conexe

- [Plata cu cardul: procesatori](plata-card-procesatori.md)
- [Comandă online în calitate de client](comanda-online-in-calitate-de-client.md)
- [Comandă de vânzare cu factură de avans](../vanzari/comanda-de-vanzare-cu-factura-de-avans.md)
- [Facturi de avans cu TVA](../contabilitate/facturi-de-avans-cu-tva-clienti-419-si-furnizori-4091.md)
