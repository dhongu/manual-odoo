# Creare echipe helpdesk

O echipă helpdesk grupează tichetele unui domeniu de asistență. Fiecare echipă are propriile etape, membri și reguli.

## Înainte de a începe

- Aplicația **Serviciu de asistenta tehnica** este instalată.
- Aveți drepturi de administrator în această aplicație.

În exemplu, creați echipa „Asistență IT”.

## 1. Creați echipa

- Deschideți **Serviciu de asistenta tehnica → Configurare → Echipe HelpDesk**.
- Apăsați **Nou(ă)**.

![Meniul Echipe HelpDesk și butonul Nou(ă)](images/hec_01_echipe.png)

- Completați **Nume**.
- Scrieți o descriere a echipei sub nume.

Dacă activați **Formular web**, clienții văd descrierea pe pagina de asistență a site-ului.

![Numele și descrierea echipei](images/hec_02_nume_descriere.png)

## 2. Stabiliți vizibilitatea și atribuirea

La **Vizibilitate**, alegeți cine vede echipa și tichetele ei:

| Opțiune | Cine are acces |
|---|---|
| **Utilizatori interni invitați (privat)** | Utilizatorii interni adăugați ca urmăritori |
| **Toți utilizatorii interni (companie)** | Toți utilizatorii interni |
| **Utilizatori portal invitați și toți utilizatorii interni (public)** | Toți utilizatorii interni; clienții din portal văd tichetele lor |

- La **Urmăritori**, adăugați persoanele care primesc notificări despre toate tichetele echipei.
- Pentru atribuire automată, bifați **Alocare automată**. Alegeți metoda și completați **Membrii echipei**.

![Vizibilitate, urmăritori, alocare automată și membri](images/hec_03_vizibilitate_atribuire.png)

Cu **Distribuie tichetele pe baza etichetelor**, apăsați **Configurează etichetele gestionate de membrii echipei** și dați fiecărui membru etichetele lui. Creați etichetele înainte. Un tichet fără etichetă potrivită poate rămâne neatribuit.

## 3. Configurați primirea prin e-mail

- În secțiunea **Canale**, bifați **Email Alias**.
- Completați **Alias** și selectați **Domeniu**.
- La **Alias Contact Security**, alegeți cine poate trimite la alias.

Dacă domeniul de alias lipsește, apăsați **Setați un domeniu de alias**. Primirea e-mailurilor cere și un server de e-mail configurat.

![Aliasul de e-mail al echipei](images/hec_04_canale.png)

## 4. Activați pontajul și politicile SLA

- **Fișe de pontaj**: echipa înregistrează timpul lucrat pe tichete.
- **Facturare timp**: facturați clientului timpul lucrat.
- **Politici SLA**: echipa urmărește termenele de rezolvare. Regulile le creați separat, în [Configurare politici SLA](configurare-politici-sla.md).

![Fișe de pontaj, facturare timp și politici SLA](images/hec_05_timp_sla.png)

În secțiunea **Performanță**, apăsați **Configurați evaluările pe etape** dacă vreți evaluări de la clienți. Odoo trimite cererea de evaluare prin e-mail, automat.

## 5. Configurați închiderea tichetelor

- **Închidere de către clienți**: clientul își poate închide singur tichetul.
- **Închidere automată**: Odoo închide tichetele fără activitate.
- La **Mută la etapa**, alegeți etapa de închidere.
- La **După**, completați numărul de zile de inactivitate.

![Închiderea de către client și închiderea automată](images/hec_06_autoservire.png)

Opțiunea **Memento de închidere automată** trimite clientului un e-mail înainte de închidere. Debifați-o dacă nu vreți acest mesaj.

## 6. Activați serviciile după vânzare

În secțiunea **După Vânzare**, bifați numai opțiunile de care aveți nevoie:

- **Returnări**: emiteți note de credit.
- **Carduri cadou** și **Cupoane**: oferiți vouchere sau reduceri.
- **Retururi** și **Înlocuiri**: primiți produsul înapoi sau trimiteți altul.
- **Reparații**: creați comenzi de reparație.
- **Munca de teren**: planificați intervenții la client.

:::{important}
La salvare, Odoo poate instala aplicații suplimentare pentru opțiunea bifată. Discutați înainte cu administratorul.
:::

![Opțiunile din secțiunea După Vânzare](images/hec_07_dupa_vanzare.png)

Salvați echipa. O echipă nouă primește etapele **Nou(ă)**, **În desfășurare**, **Rezolvat** și **Anulat**. Pentru alte etape, urmați [Configurare etape helpdesk](configurare-etape-helpdesk.md).

**Proces:** HP001
