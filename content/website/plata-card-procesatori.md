# Plata cu cardul: procesatori

Pașii comuni sunt în [Plata online cu cardul](plata-card.md). Aici găsiți ce diferă de la un procesator la altul: datele de acces, monedele, capturarea, rambursarea și adresele de notificare. Folosiți numai rândul procesatorului cu care aveți contract. Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Înainte de a începe

- Aveți contractul și datele de acces de test și de producție.
- Știți că datele se scriu în fila **Configurare**, la **Date autentificare**.
- Aveți un domeniu public cu HTTPS.

## 1. Comparați procesatorii

| Procesator | Date cerute (numele de pe ecran) | Monede | Capturare manuală | Rambursare din Odoo |
|---|---|---|---|---|
| BT iPay | Utilizator BT iPay, Parolă BT iPay, Mod Bt | RON, EUR, USD | Da, o singură dată | Nu |
| EuPlatesc.ro | ID Comerciant, Cheie EuPlatesc.ro | Fără limită în Odoo | Nu | Nu |
| Global Payments | App ID, App Key, Nume cont, Țara comerciantului | AUD, BGN, CAD, CHF, CZK, DKK, EUR, GBP, HUF, NOK, NZD, PLN, RON, SEK, USD | Da, integral | Totală și parțială |
| GP webpay | Număr comerciant, Procesator, Cheie privată, Parola cheii private, Certificat GP webpay | CZK, EUR, GBP, HUF, PLN, RON, USD | Da, integral | Totală și parțială |
| ING WebPay | Utilizator ING WebPay, Parolă ING WebPay | RON, EUR | Nu | Nu |
| Libra Pay | Terminal, Cheie, Nume comerciant, URL comerciant, Cod comerciant, E-mail comerciant | Fără limită în Odoo | Nu | Nu |
| NETOPIA Payments (MobilPay) | Semnătură, API Key, Cheie publică NETOPIA | Fără limită în Odoo | Nu | Nu |
| Monri (Payten) | Monri Authenticity Token, Monri Merchant Key | Fără limită în Odoo | Da, integral | Totală și parțială |
| PayU România | Cod comerciant, Cheie secretă | RON, EUR, USD | Nu | Totală și parțială |
| PlatiOnline | F_LOGIN, Site / POS, RSA Public AUTH, IV AUTH, RSA Private ITSN, IV ITSN | RON, EUR, USD | Da, integral | Totală și parțială |
| Revolut | Cheie API Revolut, Revolut Public Key, Revolut Flow | Cele din contul Revolut | Nu se poate activa | Totală și parțială |
| Viva.com | ID client și Secret client Smart Checkout, ID comerciant, Cheie API, Cod sursă | CZK, DKK, EUR, GBP, HUF, PLN, RON, SEK | Nu | Totală și parțială |
| xMoney (Twispay) | ID site, Cheie privată | CHF, EUR, GBP, ILS, RON, USD | Nu | Totală și parțială |

„Fără limită în Odoo” nu înseamnă că procesatorul acceptă orice monedă. Completați **Monede** în fila **Restricții** cu cele din contract.

Unde rambursarea din Odoo lipsește, restituiți banii din contul procesatorului. Apoi emiteți stornarea și înregistrați în Odoo plata de restituire.

## 2. Dați procesatorului adresa de notificare

Notificarea este mesajul prin care procesatorul anunță rezultatul plății, chiar dacă clientul închide pagina. Adresele folosesc domeniul magazinului dumneavoastră.

| Procesator | Ce faceți |
|---|---|
| EuPlatesc.ro, Global Payments, GP webpay, NETOPIA | Nimic: Odoo trimite adresele cu fiecare plată. |
| BT iPay | Nimic. Nu există notificare: rezultatul vine la întoarcerea clientului, iar Odoo reverifică la 15 minute plățile din ultimele 2 zile. |
| ING WebPay | Nimic. Odoo reverifică automat plățile nefinalizate; pe tranzacție puteți cere și manual starea. |
| Libra Pay | În portalul de comerciant, puneți adresa `https://<domeniul>/payment/libra_pay/ipn`. |
| Monri | Cereți Monri să seteze notificarea pe `https://<domeniul>/payment/monri/webhook`. |
| PayU România | Copiați **URL IPN** în panoul PayU, cu formatul de notificare V4. Cereți activarea API V4. |
| PlatiOnline | Copiați **URL ITSN** în contul de comerciant, cu metoda POST, pentru site-ul dumneavoastră. |
| Revolut | Cu cheia completată și site-ul public, apăsați **Generate your webhook**. |
| Viva.com | Creați în Viva.com cele două notificări cu **URL webhook** și setați la sursa de plată adresele de succes și eșec `https://<domeniul>/payment/viva/return`. |
| xMoney | Copiați **URL notificare** în setările site-ului din xMoney. |

La PlatiOnline, formularul arată astfel: bifa **Producție** ①, datele de acces, începând cu **F_LOGIN** ②, și **URL ITSN** ③, pe care îl copiați cu butonul din dreapta. Domeniul din imagine este ascuns.

![Furnizorul PlatiOnline cu datele de acces goale și adresa de notificare](images/crd_10_plationline.png)

La Libra Pay, câmpurile apar fără etichete. Completați-le în ordinea: ① **Terminal**, ② cheia, ③ numele comerciantului, ④ adresa site-ului comerciantului, ⑤ codul comerciantului, ⑥ e-mailul comerciantului.

![Furnizorul Libra Pay cu cele șase câmpuri de acces](images/crd_11_librapay.png)

Cheia Libra Pay se vede în clar pe ecran. Limitați accesul la formular la persoane de încredere.

## 3. Țineți cont de particularități

- **BT iPay.** **Mod Bt** alege încasarea într-un pas sau în doi pași. La capturare, dacă o parte din comandă este deja încasată altfel, Odoo capturează numai restul.
- **EuPlatesc.ro.** Datele de acces sunt obligatorii numai în producție.
- **Global Payments și GP webpay.** Sunt contracte diferite: verificați dacă ați primit App ID și App Key sau număr de comerciant și chei. Butonul **Test Connection** verifică datele. La Global Payments, clientul trebuie să aibă e-mail.
- **GP webpay.** Anularea unei autorizări poate fi refuzată dacă o cereți în altă zi.
- **ING WebPay.** Un furnizor folosește o singură monedă. Pentru RON și EUR, duplicați furnizorul și folosiți al doilea set de date. Plata rapidă Google Pay cere datele Google Pay primite de la ING.
- **NETOPIA.** Furnizorul poate avea **Producție** deja bifat la instalare. Debifați-l pentru test. Google Pay și Apple Pay se activează la NETOPIA.
- **PayU România.** Clientul trebuie să aibă număr de telefon.
- **PlatiOnline.** O rambursare poate fi refuzată dacă depășește suma decontată sau termenul procesatorului.
- **Revolut.** **Revolut Flow** alege fereastra peste magazin sau redirecționarea. Bifa de capturare manuală se afișează, dar Odoo refuză activarea.
- **Viva.com.** Suma minimă este de 0,30.
- **Monri.** O plată refuzată sau abandonată poate rămâne **Ciornă** dacă notificarea nu este setată.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Clientul a plătit, dar tranzacția rămâne **În așteptare** | Verificați adresa de notificare și cheia. O cheie greșită face ca răspunsul să fie respins. |
| Datele de test nu merg în producție | Sunt separate: completați datele de producție când bifați **Producție**. |
| ING raportează anulare după confirmare | Tranzacția apare la **Necesită verificare manuală**. Verificați în contul ING și corectați comanda, factura și plata. |
| Moneda comenzii nu este acceptată | Furnizorul nu apare. Alegeți alt furnizor sau altă listă de prețuri. |

## Articole conexe

- [Plata online cu cardul](plata-card.md)
- [Comandă online în calitate de client](comanda-online-in-calitate-de-client.md)
