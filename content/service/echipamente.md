# Evidența echipamentelor

Odoo ține separat echipamentele instalate la clienți și utilajele firmei dumneavoastră. Primele se află în aplicația **Serviciu**, împreună cu locațiile și contoarele lor. Utilajele proprii se află în aplicația **Întreținere**.

Exemplul folosește o imprimantă multifuncțională instalată la un client și o mașină de frezat din atelierul propriu.

## Înainte de a începe

- Aveți rolul **Manager** în aplicația **Serviciu**, necesar pentru tipuri, modele, piese și verificări. Cu rolul **Utilizator** puteți lucra pe fișele echipamentelor, pe locații, pe contoare și pe citiri.
- Clientul are contactul și adresa completate.
- Pentru fiecare contor al unui echipament există o unitate de măsură proprie, de exemplu „Pagini A/N” și „Pagini color”.

## 1. Pregătiți categoriile și tipurile

Tipul de echipament este un șablon care completează piesele, verificările și măsurătorile unui echipament nou. Îl definiți o singură dată pentru toate echipamentele de același fel.

- Deschideți **Serviciu → Configurare → Categorie echipament** și creați o categorie, de exemplu „Echipamente de imprimare”.
- Dacă urmăriți consumul, deschideți **Configurare → Categorie contor** și creați câte o categorie pentru fiecare valoare citită.
- Deschideți **Configurare → Tip echipament** și apăsați **Nou(ă)**.
- Completați **Tip** și **Categorie**, apoi adăugați în file piesele, verificările și măsurătorile obișnuite.

![Tipul de echipament, cu categoria și cu filele Contoare, Piese, Verificări și Măsurători](images/ecp_02_tip.png)

O categorie de contor poate fi **Contor**, pe care îl citiți, sau **Colector**, care adună alte contoare.

![Categoriile de contoare pentru copii alb-negru, copii color și total pagini](images/ecp_01_categorii.png)

## 2. Creați locația funcțională

Locația funcțională este locul de la client în care se află echipamentele, de exemplu un sediu sau o hală. În ecran, ea apare cu numele **Loc funcțional**.

- Deschideți **Serviciu → Date de bază → Loc funcțional** și apăsați **Nou(ă)**.
- Completați clientul, persoana de contact, adresa și **Responsabil**, adică tehnicianul care răspunde de locație.

În fila **Echipamente** vedeți apoi tot ce este instalat în acel loc.

![Locația funcțională, cu clientul, tehnicianul și lista echipamentelor](images/ecp_03_loc.png)

## 3. Înregistrați echipamentul clientului

- Deschideți **Serviciu → Date de bază → Echipament** și apăsați **Nou(ă)**.
- Selectați **Tip**, pentru ca Odoo să completeze piesele, verificările și măsurătorile din șablon.
- Completați modelul, producătorul, **Număr serial** și **Tip proprietate**.
- Selectați **Loc funcțional**. Odoo completează clientul, persoana de contact și responsabilul.
- Alegeți starea din bara de sus, de exemplu **Activ**, deoarece un echipament nou nu are nicio stare.

![Fișa echipamentului, cu detaliile tehnice, clientul, starea și contoarele](images/ecp_04_echipament.png)

Dacă schimbați ulterior tipul sau șablonul, apăsați **Preia operațiunile din șablon**. Butonul înlocuiește piesele, verificările și măsurătorile de pe fișă, împreună cu bifele deja puse.

Dacă echipamentul a trecut prin stocul dumneavoastră, completați și **Produs**, și **Număr serial produs**. Butonul **Trasabilitate** arată apoi mișcările de stoc ale seriei.

În fila **Verificări**, tehnicianul marchează fiecare punct controlat cu bifa **Este OK**.

![Fila Verificări a echipamentului, cu bifa Este OK](images/ecp_05_verificari.png)

:::{important}
**Număr de inventar** și **Tip proprietate** sunt informații. Ele nu creează un mijloc fix și nu schimbă evidența contabilă.
:::

## 4. Adăugați contoarele și citirile

- În fila **Contoare** a echipamentului, adăugați câte un rând pentru fiecare contor.
- Alegeți **Categorie** și completați **Valoare inițială** cu indexul de la punerea în funcțiune.
- La fiecare citire, deschideți contorul și apăsați **Citiri contoare**, apoi **Nou(ă)**.
- Completați data, valoarea și persoana care a citit contorul.

Odoo calculează diferența față de citirea anterioară. După o serie de citiri, apăsați **Calculează estimarea** ①, astfel încât **Valoare estimată** să urmeze consumul real.

![Contorul cu citirile lui și cu butoanele Calculează estimarea și Recalculează valorile](images/ecp_06_contor.png)

Odoo actualizează și contorul de tip **Colector** la fiecare citire. Introduceți citirile în ordinea datelor. Dacă adăugați ulterior o citire mai veche, apăsați **Recalculează valorile** ②, pentru că diferențele următoare nu se corectează singure.

## 5. Înregistrați un utilaj propriu

Utilajele din firmă se înregistrează în aplicația **Întreținere**, de unde primesc cereri de reparație și revizii.

- Deschideți **Întreținere → Configurare → Categorii echipament** și creați categoria, dacă lipsește.

![Categoria de utilaje, cu responsabilul și cu numărul de echipamente](images/men_01_categorie.png)

- Deschideți **Întreținere → Echipament → Mașini & scule** și apăsați **Nou(ă)**.
- Completați numele și **Categorie echipament** ①.
- Selectați **Echipă de mentenanță** ② și **Tehnician** ③, care apar apoi automat pe cererile utilajului.
- În **Utilizat de**, alegeți angajatul sau departamentul care folosește utilajul.

![Fișa utilajului, cu categoria, echipa de mentenanță și tehnicianul](images/men_02_echipament.png)

- În fila **Informații produs**, completați furnizorul, modelul, numărul de serie și **Data Expirării Garanției**.

![Fila Informații produs, cu furnizorul, seria, costul și garanția](images/men_02b_produs.png)

Lista echipamentelor arată câte cereri deschise are fiecare utilaj.

![Lista utilajelor, cu numărul solicitărilor deschise](images/men_03_lista.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Un tehnician nu poate modifica tipul sau modelul echipamentului. | Șabloanele se modifică numai cu rolul **Manager**. Tehnicianul poate schimba însă liniile de pe fișa echipamentului. |
| Odoo refuză al doilea contor al echipamentului. | Cele două contoare au aceeași unitate de măsură. Folosiți o categorie cu altă unitate. |
| Echipamentul se mută la alt sediu al clientului. | Schimbați **Loc funcțional** pe fișa echipamentului și verificați clientul și responsabilul. |
| Utilajul propriu este mijloc fix. | Înregistrați separat mijlocul fix în Contabilitate. Fișa din **Întreținere** nu calculează amortizarea. |

## Articole conexe

- [Cereri de întreținere](cereri-de-intretinere.md)
- [Reparații pentru clienți](reparatii.md)
- [Creare sarcini de service pe teren](../munca-de-teren/creare-sarcini-de-service-pe-teren.md)

**Procese:** EQ001, EQ004, EQ005, MT001
