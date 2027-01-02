# Generare AWB curieri

AWB-ul este documentul de transport al coletului. Odoo îl cere curierului direct din comandă și din livrare, deci nu reintroduceți datele în portalul curierului.

Articolul este pentru agentul de vânzări și pentru gestionar. Configurarea și diferențele dintre curieri sunt în [Generare AWB curieri: configurare](generare-awb-curieri-configurare.md).

## Înainte de a începe

Aveți nevoie de:

- o metodă de livrare cu curier, configurată de administrator;
- dreptul de utilizator în **Vânzări** și în **Inventar**;
- greutatea completată pe produse;
- strada, localitatea și telefonul completate pe adresa de livrare.

Pe Odoo Online, curierii au un flux mai scurt, descris în articolul de configurare.

## 1. Deschideți aplicația Vânzări

Deschideți **Vânzări → Comenzi → Oferte**.

## 2. Creați oferta

- Apăsați **Nou(ă)**.
- Selectați clientul.
- Adăugați produsele și cantitățile.

## 3. Deschideți fereastra de transport

Sub liniile ofertei, apăsați **Adăugați transportul**. Se deschide fereastra **Adăugați o metodă de expediere**.

![Oferta, cu butonul Adăugați transportul](images/aw_00_oferta.png)

Butonul apare dacă oferta are cel puțin un produs care nu este serviciu și nu are deja transport.

## 4. Selectați metoda de livrare

În **Metodă de expediere**, selectați curierul. Lista arată numai metodele disponibile pentru adresa și produsele comenzii.

![Fereastra de transport, cu metoda de expediere și butoanele Obține preț și Adaugă](images/aw_02_fereastra.png)

## 5. Verificați serviciul și coletele

- Verificați **Serviciu**, pe care Odoo îl completează după curier.
- Completați **Număr de colete** și bifați **Este plic**, dacă este cazul.
- Verificați **Adresa de ridicare**, de unde pleacă coletul, și **Locație de ridicare**, dacă predați la un punct.
- Alegeți **Opțiuni de livrare**, de exemplu livrare sâmbăta, dacă curierul le oferă.
- Verificați **Sumă de încasat**, adică rambursul cerut de curier la livrare.

:::{important}
Dacă oferta nu are o plată online înregistrată, Odoo propune rambursul pe toată suma. Pentru altă valoare, bifați **Sumă de încasat stabilită manual** și completați suma.
:::

Clientul cu **Fără ramburs** bifat pe fișa firmei primește suma 0, dacă comanda nu are o plată înregistrată.

## 6. Obțineți prețul

Apăsați **Obține preț**. Odoo completează câmpul **Cost** cu prețul metodei: tariful curierului sau un preț stabilit de administrator.

## 7. Adăugați transportul

Apăsați **Adaugă**. Odoo adaugă pe ofertă o linie de transport, inclusă în total. Dacă prețul este zero, Odoo cere mai întâi o confirmare.

Dacă schimbați apoi liniile, apăsați **Actualizare cost livrare**.

## 8. Confirmați comanda

Apăsați **Confirmă**. Oferta devine comandă de vânzare, iar Odoo creează livrarea.

## 9. Deschideți livrarea

Apăsați butonul inteligent **Livrare**, din partea de sus a comenzii.

Butonul **Trimite la curier** apare după ce aplicați detaliile transportatorului.

![Livrarea, cu butonul Detalii transportator](images/aw_03_livrare.png)

## 10. Verificați detaliile transportatorului

Înainte de validare, apăsați **Detalii transportator**. Se deschide fereastra **Metodă de livrare**, completată din comandă.

Verificați:

- adresa și **Telefon**;
- **Transportator**, **Serviciu** și **Număr de colete**;
- **Data expedierii**, adică ziua în care predați coletul curierului;
- **Greutate totală**, **Valoare asigurată** și **Sumă de încasat**.

Odoo propune la **Data expedierii** data planificată a livrării sau data de azi, dacă data planificată a trecut. Data ajunge doar la curierii care o acceptă, de exemplu DPD, TNT, Dragon Star, Innoship și Memex.

**Valoare asigurată** este valoarea declarată curierului și nu modifică factura.

Semnul **nu din produse** arată că produsele nu au greutate, deci corectați **Greutate totală**.

Dacă apare un avertisment roșu despre colet, verificați greutatea și dimensiunile.

O adresă corectată aici se salvează ca adresă de livrare, iar fișa clientului nu se modifică.

## 11. Apăsați Aplică

Apăsați **Aplică**. Odoo păstrează datele pentru curier.

![Fereastra Metodă de livrare, cu butonul Aplică](images/aw_04_detalii.png)

## 12. Generați AWB-ul

Apăsați **Validează**. Cu setările implicite, Odoo trimite livrarea la curier chiar la validare și primește AWB-ul. Dacă curierul refuză datele, livrarea rămâne nevalidată.

Dacă după validare nu există AWB, apăsați **Trimiteți la expeditor**. Dacă aveți nevoie de etichetă înainte de ambalare, apăsați **Trimite la curier** înainte de **Validează**.

Numărul AWB apare în pagina **Informații suplimentare**, câmpul **Referință de urmărire**. **Stare livrare** devine **Avizat**.

## 13. Tipăriți eticheta

Apăsați **Tipărire AWB**. Odoo descarcă eticheta, iar dumneavoastră o tipăriți și o lipiți pe colet.

## Anulați un AWB greșit

- Pe livrare, apăsați **Anulează AWB**.
- Confirmați cu **Ok**.
- Corectați datele în **Detalii transportator** și apăsați **Aplică**.
- Apăsați **Trimite la curier** sau, pe o livrare validată, **Trimiteți la expeditor**.

Unii curieri nu permit anularea din Odoo. Pentru ei, anulați expedierea în portalul curierului.

## Returul cu curier

- Pe livrarea validată, apăsați **Retur** și validați recepția de retur.
- Verificați detaliile transportatorului: la retur, clientul este expeditorul.
- Tipăriți eticheta cu **Tipărește eticheta de retur**, dacă butonul apare.

## Mai multe comenzi deodată

- Deschideți **Vânzări → Comenzi → Comenzi**, în vizualizarea listă.
- Selectați comenzile confirmate.
- În meniul **⚙ Acțiuni**, apăsați **Trimite la curier**.
- În fereastră, apăsați **Trimite la curier**.
- La final, apăsați **Tipărire AWB-uri**.

Pentru etichetele mai multor livrări deja trimise, selectați-le în **Inventar → Operații → Transferuri → Livrări**. Apoi alegeți **Tipărire AWB-uri**, din meniul **Tipăriți**.

Pentru validarea mai multor livrări odată, apăsați **Validare Livrări** în lista de comenzi.

## Urmăriți coletul

Pe livrare, pagina **Istoric** arată stările primite de la curier. Apăsați **Reîmprospătează** pentru cele mai noi.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Mesajul spune că rezultatul este incert. | Verificați în portalul curierului dacă AWB-ul există. Nu retrimiteți înainte de verificare. |
| Apare mesajul „Data expedierii nu poate fi în trecut.” | Alegeți ziua de azi sau o zi viitoare, apoi apăsați **Aplică**. |
| Livrarea este **Amânată**. | Apăsați **Eliberează** pe comandă, apoi trimiteți la curier. |
| Butonul **AWB** de pe comandă nu face nimic. | Lucrați din livrarea dorită: aplicați detaliile transportatorului și trimiteți la curier. |
| Curierul dorit nu apare în listă. | Verificați adresa și greutatea. Metodele cu serviciu de sâmbătă apar numai vinerea. |
| Metoda de livrare creează automat factura. | Odoo creează și confirmă factura la validarea livrării. Verificați înainte clientul, cantitățile, prețurile și taxele. O factură transmisă clientului sau în e-Factura se corectează prin factură de corecție. |
| Vreți prețurile mai multor curieri. | În **Detalii transportator**, apăsați **Compară prețurile**, dacă butonul apare. |

**Proces:** VZ008
