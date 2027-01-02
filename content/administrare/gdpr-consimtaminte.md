# GDPR: consimțăminte pe site, în birou și la casă

Pentru prelucrările care se bazează pe acordul persoanei, de exemplu oferte și noutăți, trebuie să puteți dovedi cine a spus „da”, când, pentru ce scop și pe ce text. Odoo păstrează fiecare acord ca dovadă: nu se modifică și nu se șterge, se poate doar retrage.

Acordul se poate da pe site, la casă, pe ofertă sau de către un coleg din birou. Registrul, cererile persoanelor și ștergerea datelor sunt în [GDPR: registrul și cererile persoanelor](gdpr.md). Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

Pentru marketing prin e-mail sau SMS aveți nevoie de acordul prealabil expres al persoanei. Excepție fac clienții existenți, prin e-mail, pentru produse similare, dacă se pot opune gratuit la colectarea adresei și în fiecare mesaj (Legea 506/2004, art. 12). Pentru serviciile online oferite direct copiilor sub 16 ani, acordul îl dă părintele.

Consimțămintele nu sunt legate automat de aplicația de marketing prin e-mail: la retragere, scoateți persoana și din listele de trimitere.

## Înainte de a începe

- Pentru politică și setări aveți nevoie de nivelul GDPR **Administrator**. Agenții și casierii nu au nevoie de drepturi GDPR ca să înregistreze un acord din oportunitate, comandă sau casă.
- Scopurile sunt activitățile din **GDPR → Registru** cu temeiul **Consimțământ**. La început există **Comunicări de marketing**.

## 1. Publicați politica de confidențialitate

1. Deschideți **GDPR → Politici de confidențialitate → Nou(ă)**.
2. Completați titlul, **Versiune** (de exemplu „1.0 / 01.12.2026”), **Rezumatul afișat lângă casetele de consimțământ** și **Textul politicii**.
3. Apăsați **Publică**.

Politica publicată nu mai poate fi modificată. Pentru o versiune nouă, duplicați-o, modificați copia și publicați-o. Acordurile date pe versiunea veche rămân dovadă, dar apar ca **Acordat pe o politică veche**.

În **GDPR → Configurare → Setări**, completați și **URL politică de confidențialitate** cu adresa paginii. Fără el, oferta online din portal nu arată linkul spre politică.

## 2. Alegeți unde cere site-ul acordul

În **Pagină web → Configurare → Setări**, secțiunea **Consimțământ GDPR**:

- **Scopuri** ①: câte o casetă pentru fiecare. Gol înseamnă activitatea implicită a firmei.
- **Consimțământ pe toate formularele** ②, inclusiv pagina de contact.
- **Consimțământ la crearea contului** ③.
- **Consimțământ la finalizarea comenzii** ④.

![Setările consimțământului pe site](images/gdc_setari.png)

Lăsați **Consimțământ obligatoriu pe formulare** nebifat pentru marketing: ecranul avertizează că un acord forțat nu este dat liber. Casetele nu apar cât timp nu există o politică publicată. Pentru un singur formular, în editorul site-ului alegeți la **Consimțământ GDPR**: **Ca în setările site-ului**, **Se cere** sau **Nu se cere**.

## 3. Acordul de pe site

Vizitatorul bifează caseta ① și trimite formularul ②. Caseta nu este bifată dinainte; dacă rămâne nebifată, nu se înregistrează nimic și un acord mai vechi nu se retrage.

![Formularul de contact cu caseta de consimțământ](images/gdc_site.png)

Acordul se înregistrează pe contactul cu același e-mail, cu canalul **Website**, versiunea politicii, adresa IP și browserul. Dacă nu există un contact, așteaptă în **GDPR → Consimțăminte de pe site fără contact** și trece pe contact când îl creați cu acel e-mail.

:::{warning}
Adresa tastată într-un formular nu este verificată. Oricine poate bifa caseta cu adresa altcuiva. Confirmați acordul cu titularul adresei înainte de a-l folosi; Odoo nu trimite un e-mail de confirmare.
:::

Aceeași casetă apare pe pagina de creare a contului. La comandă, clientul bifează caseta ① pe pasul de adresă și apasă **Confirmă** ②. Acordul are ca sursă comanda; este separat de acceptarea termenilor și nu condiționează cumpărarea. Vedeți [Comandă online în calitate de client](../website/comanda-online-in-calitate-de-client.md).

![Pasul de adresă din magazinul online, cu consimțământul](images/gdc_checkout.png)

## 4. Înregistrați un acord din birou

Pe contact, fila **GDPR**, apăsați **Înregistrează consimțământul**. Citiți persoanei rezumatul din caseta albastră, apoi:

1. Alegeți **Scop** ①.
2. Alegeți **Canal** ②, de exemplu **Formular pe hârtie** sau **Telefon**.
3. Atașați **Formular scanat** ③ sau cereți o **Semnătură** pe ecran. Odoo nu obligă la o dovadă, dar păstrați-o: trebuie să puteți demonstra acordul.
4. Apăsați **Înregistrează consimțământul** ④.

![Fereastra de înregistrare a consimțământului](images/gdc_asistent.png)

Pe contact, câmpul **Consimțământ GDPR** arată **Acordat**, **Acordat pe o politică veche**, **Retras** sau **Necerut**, pentru scopul implicit al firmei.

## 5. Retrageți un acord

Deschideți acordul din **GDPR → Consimțăminte** sau din contact, apăsați **Retrage** și confirmați. Retragerea nu se poate anula; dacă persoana revine, înregistrați un acord nou. Se retrag odată toate acordurile aceleiași persoane pentru același scop. Verificați **Data retragerii** ①, **Canal de retragere** ② și **Versiunea politicii** ③.

![Un consimțământ retras](images/gdc_retras.png)

**Retrage** scrie canalul **Manual**. Dacă cererea a venit prin e-mail sau telefon și canalul trebuie reținut, folosiți o cerere de retragere, ca în [registrul și cererile](gdpr.md). Vizitatorul nu are un buton de retragere pe site, dar retragerea trebuie să fie la fel de simplă ca acordarea (GDPR, art. 7 alin. (3)). Puneți o legătură de dezabonare în fiecare mesaj și o adresă sau un formular pe site, indicate și în politică.

## 6. Acordul din CRM, ofertă și casă

**Oportunitate sau pistă.** În fila **GDPR** bifați **Consimțământ marketing** ①, verificați **Scopul consimțământului** ② și salvați. Când există un client, apare **Consimțământ înregistrat** ③, cu canalul **CRM**; fără client, se înregistrează la conversie.

![Consimțământul de pe o oportunitate](images/gdc_lead.png)

**Ofertă sau comandă de vânzare.** Lângă client apare starea acordului ②, numai la persoane fizice. Dacă persoana este de acord, apăsați **Înregistrează consimțământul** ① și confirmați.

![Oferta unui client care și-a retras acordul](images/gdc_comanda.png)

**Oferta online.** Dacă trimiteți oferta, clientul poate bifa singur caseta ① și apăsa **Salvează opțiunea mea** ②. Acordul are canalul portal, adresa IP și browserul.

![Caseta de consimțământ pe oferta din portal](images/gdc_portal.png)

**Casa de marcat.** Alegeți clientul, mergeți la plată și apăsați **GDPR: cere consimțământul** ①. Apare rezumatul politicii; alegeți **Clientul este de acord** sau **Nu acum**. Acordul se salvează la validarea plății, cu vânzarea ca sursă. Până atunci, o a doua apăsare îl anulează. Butonul se oprește din **Punct de vânzare → Configurare → Setări**, **Consimțământ GDPR**.

![Ecranul de plată de la casă cu butonul de consimțământ](images/gdc_pos.png)

## 7. Găsiți persoanele fără acord

În **Contacte** aveți filtrele **GDPR: consimțământ acordat**, **GDPR: fără consimțământ** și **GDPR: restricționat**. Filtrul „fără consimțământ” arată și firmele; luați în calcul numai persoanele fizice. Oportunitățile au filtre asemănătoare, iar la comenzi există **Client fără consimțământ GDPR**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Caseta nu apare pe site. | Publicați politica și verificați setările din secțiunea **Consimțământ GDPR**. |
| Caseta nu apare la comandă. | Clientul are deja acordul, este firmă sau are prelucrarea restricționată. |
| Butonul de la casă este inactiv. | Alegeți clientul; dacă are deja acordul, nu mai este nimic de cerut. |
| Ați înregistrat greșit un acord. | Retrageți-l; nu se poate șterge. |

## Articole conexe

- [GDPR: registrul și cererile persoanelor](gdpr.md)
- [Comandă online în calitate de client](../website/comanda-online-in-calitate-de-client.md)
- [Utilizatori și drepturi de acces](utilizatori.md)
