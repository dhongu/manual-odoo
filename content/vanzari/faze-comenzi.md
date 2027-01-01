# Faze ale comenzilor de vânzare

Starea standard a comenzii spune doar dacă este ofertă sau comandă confirmată. Cu ajutorul fazelor, urmăriți și pașii proprii ai firmei, de exemplu acceptarea de către client, livrarea sau facturarea.

## Înainte de a începe

- Funcția pentru fazele comenzilor este instalată în baza dumneavoastră.
- Ați stabilit cu echipa de vânzări ce faze folosiți și cine le schimbă.

Câmpul fazei și meniul de configurare pot apărea cu numele în engleză, **Phase** și **Sale Order phase**.

## 1. Creați fazele

- Deschideți **Vânzări → Configurare → Sale Order phase** și apăsați **Nou(ă)**.
- Introduceți numele fazei și alegeți o culoare, ca să o recunoașteți ușor în listă.
- Bifați evenimentul la care Odoo trece singur comanda în această fază.

![Lista fazelor, cu evenimentul bifat pentru fiecare](images/faz_01_lista.png)

Cele mai folosite bife, care leagă faza de un eveniment, sunt:

- **Trimite email**, pentru oferta trimisă clientului;
- **Confirmat**, pentru comanda confirmată;
- **Facturat**, pentru comanda facturată;
- **Canceled**, pentru comanda anulată.

O fază fără nicio bifă se schimbă numai manual. În exemplu, așa este **Acceptată de client**, pentru că numai agentul știe când a primit acceptul.

![Faza Confirmată, cu bifa evenimentului la care se aplică](images/faz_02_faza.png)

## 2. Legați faza de livrare

Faza pentru livrare se alege pe tipul de operație, deoarece depozitul poate avea mai mulți pași.

- Deschideți **Inventar → Configurare → Tipuri operații** și selectați operația de livrare.
- În **Phase** ①, selectați faza, de exemplu **Livrată**.

![Tipul de operație Comenzi de livrare, legat de faza Livrată](images/faz_03_tip.png)

După validarea livrării, comanda trece în faza aleasă.

## 3. Înregistrați acceptul clientului

Clientul poate accepta oferta prin telefon sau prin e-mail, înainte ca dumneavoastră să confirmați comanda.

- Deschideți oferta și selectați faza **Acceptată de client** ①.
- Salvați și verificați că documentul este în continuare **Ofertă** ②.

![Oferta acceptată de client, încă neconfirmată](images/faz_04_acceptata.png)

Faza nu confirmă comanda și nu rezervă marfa, ci arată colegilor că oferta este acceptată și poate fi pregătită.

## 4. Confirmați comanda

- După ce verificați prețurile, cantitățile și termenul de livrare, apăsați **Confirmă**.

Faza devine **Confirmată** ①, iar Odoo creează livrarea ②.

![Comanda confirmată, cu faza schimbată automat și cu livrarea creată](images/faz_05_confirmata.png)

Mai departe, faza se schimbă singură la livrare și la facturare.

## 5. Urmăriți comenzile după fază

- Deschideți **Vânzări → Comenzi → Oferte** și verificați coloana **Phase** din listă.

![Lista ofertelor și a comenzilor, cu faza fiecăreia](images/faz_06_lista.png)

Ofertele acceptate, dar neconfirmate, sunt primele care trebuie rezolvate.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Faza nu se schimbă la un eveniment. | Verificați că evenimentul este bifat pe o singură fază, iar pentru livrare verificați și tipul de operație. |
| Comanda are altă fază decât situația reală. | Selectați manual faza corectă și rețineți că următorul eveniment o poate schimba din nou. |
| Coloana **Phase** nu apare în listă. | Afișați coloana din pictograma aflată la capătul din dreapta al antetului. |
| Ați schimbat faza în **Confirmată**, dar livrarea nu există. | Faza nu confirmă comanda, deci apăsați butonul **Confirmă** pentru a crea livrarea. |

## Articole conexe

- [Formular de ofertă](formular-de-oferta.md)
- [Livrare integrală](comanda-de-vanzare-livrare-integrala.md)

**Proces:** VZ023
