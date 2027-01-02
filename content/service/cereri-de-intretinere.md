# Cereri de întreținere

O cerere de întreținere anunță o defecțiune sau planifică o revizie la un utilaj al firmei. Echipa de întreținere o urmărește de la semnalare până la închidere, iar istoricul rămâne pe fișa utilajului.

Exemplul folosește o defecțiune la o mașină de frezat și revizia lunară a unui compresor.

## Înainte de a începe

- Utilajul este înregistrat în aplicația **Întreținere** (vedeți [Evidența echipamentelor](echipamente.md)).
- Utilajul are o echipă de mentenanță și un tehnician.

## 1. Semnalați o defecțiune

- Deschideți **Întreținere → Întreținere → Cerere de întreținere** și apăsați **Nou(ă)**.
- Descrieți pe scurt problema în titlu, de exemplu „Zgomot la axul principal”.
- Selectați **Echipament**. Odoo completează categoria, echipa și persoana din **Alocați**, după fișa utilajului.
- La **Tip întreținere**, păstrați **Corectiv**, deoarece utilajul are deja o problemă.
- Alegeți prioritatea cu stelele din dreapta titlului, după efectul opririi asupra producției.

![Cererea corectivă, cu utilajul, echipa, data planificată și prioritatea](images/cmi_01_cerere.png)

În fila **Note**, scrieți când a apărut problema și ce a observat operatorul. Tehnicianul poate astfel să pregătească piesele înainte de intervenție.

## 2. Planificați intervenția

- Completați în **Dată planificată** începutul și sfârșitul intervenției, astfel încât cererea să apară în calendarul echipei.
- Dacă intervenția o face alt tehnician, schimbați persoana din **Alocați**. Puteți alege mai mulți tehnicieni.
- În fila **Instrucțiuni**, adăugați pașii de lucru sau un document cu schema utilajului.

Pentru a vedea toate intervențiile, deschideți **Întreținere → Întreținere → Cerere de întreținere** și alegeți vizualizarea **Calendar** din dreapta sus.

![Calendarul de întreținere, cu intervenția planificată și cu filtrul pe tehnicieni](images/cmi_06_calendar.png)

## 3. Urmăriți și închideți lucrarea

Cererea are o etapă, în bara de sus, și o stare, în dreapta titlului. Etapa arată unde a ajuns lucrarea, iar starea arată dacă cererea este închisă.

- Când începeți intervenția, apăsați etapa **În desfășurare** ① din bara de sus.
- Scrieți constatările și piesele înlocuite în zona de mesaje a cererii.

![Cererea aflată în etapa În desfășurare, cu starea în dreapta titlului](images/cmi_04_in_lucru.png)

- După ce ați verificat utilajul, apăsați etapa **Reparat**.
- Apăsați starea ② și alegeți **Efectuat**, apoi salvați cererea.

![Cererea închisă, cu etapa Reparat, starea Efectuat și data închiderii](images/cmi_07_efectuat.png)

:::{warning}
Etapa **Reparat** nu închide singură cererea. Fără starea **Efectuat**, cererea rămâne deschisă, nu intră în calculele de fiabilitate și nu programează revizia următoare.
:::

Dacă utilajul nu mai poate fi reparat, apăsați etapa **Rebut**, apoi alegeți starea **Efectuat**. Etapa nu scoate utilajul din contabilitate. Anunțați contabilul, care înregistrează casarea după procesul-verbal întocmit de comisie și aprobat de conducere.

## 4. Programați reviziile periodice

Întreținerea preventivă se face înainte de apariția unei defecțiuni, la un interval stabilit.

- Creați o cerere nouă și selectați utilajul.
- La **Tip întreținere**, alegeți **Preventiv**.
- Completați data primei revizii în **Dată planificată**.
- Bifați **Recurent**, apoi stabiliți intervalul în **Repetă în fiecare**, de exemplu o lună.

![Cererea preventivă, cu bifa Recurent și cu repetarea lunară](images/cmi_02_recurenta.png)

Când treceți revizia în starea **Efectuat**, Odoo creează automat cererea următoare. În exemplu, revizia din 11 ianuarie a generat-o pe cea din 11 februarie.

:::{important}
Cererea următoare apare numai după închiderea celei curente. O revizie rămasă deschisă oprește toată seria, deci verificați periodic cererile depășite.
:::

## 5. Verificați fiabilitatea utilajului

- Deschideți fișa utilajului și selectați fila **Întreținere**.

Din cererile corective cu starea **Efectuat**, Odoo calculează timpul mediu dintre defecțiuni, durata medie de reparare și data estimată a următoarei defecțiuni. Comparați **Timp mediu între eșecuri** cu valoarea pe care o așteptați, ca să vedeți dacă reviziile sunt suficiente.

![Fila Întreținere a utilajului, cu timpul mediu dintre defecțiuni și cu data estimată a următoarei defecțiuni](images/cmi_05_fiabilitate.png)

După o singură defecțiune, estimarea este orientativă. Ea devine utilă după mai multe intervenții.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ați închis cererea din greșeală. | Deschideți cererea și alegeți din nou starea **În desfășurare**. La o cerere recurentă, ștergeți și cererea nouă creată. |
| Revizia periodică nu mai este necesară. | Debifați **Recurent** înainte de a închide cererea curentă. |
| Intervenția nu se mai face. | Apăsați **Anulează** pe cerere. Dacă vă răzgândiți, apăsați **Redeschidere solicitare**. |
| Reparația o face o firmă din afară. | Păstrați cererea pentru istoric, apoi faceți comanda și factura în **Achiziții**. |
| Echipamentul este la un client. | Folosiți [Reparații pentru clienți](reparatii.md) sau o sarcină de service pe teren. |

## Articole conexe

- [Evidența echipamentelor](echipamente.md)
- [Definire centre de lucru](../productie/definire-centre-de-lucru.md)

**Proces:** MT002
