# Costul pe factură și raportul de profit

După vânzare, vedeți costul pe fiecare linie de factură și profitul pe produs, client sau agent.

## Înainte de a începe

- Pentru coloana **Preț cost**, aveți nevoie de dreptul de a vedea costul.
- Pentru raport și recalculare, aveți nevoie de rolul **Administrator** pe Vânzări.

## 1. Verificați costul pe factură

- Deschideți factura clientului și citiți coloana **Preț cost**, lângă **Preț**.

![Factură client cu coloana Preț cost pe linia produsului](../images/mrj_03_factura_pret_cost.png)

Odoo completează costul singur, după documente:

| Factură | De unde vine costul |
|---|---|
| Cu livrare | din livrare, pentru marfa ieșită din stoc |
| Cu kit | din componentele livrate |
| Fără comandă sau fără livrare | din **Cost** de pe produs |
| Notă de credit cu retur | din returul mărfii |
| Stornare la același preț, fără retur | costul liniei din factură, deci profit total 0 |
| Reducere de preț, fără retur | cost 0 |

Pe facturile în valută, **Preț cost** este în moneda companiei.

În modul **Blochează vânzarea**, Odoo poate refuza o factură în ciornă cu preț sub cost. Mesajul este „Nu puteți vinde sub prețul de achiziție.”.

Verificarea apare dacă prețul facturii diferă de prețul comenzii, sau dacă factura nu are comandă. Ea compară prețul înainte de discount. Utilizatorii cu dreptul **Vânzare sub prețul de achiziție** trec.

## 2. Analizați profitul

- Deschideți **Vânzări → Raportare → Raport analiză profit**.

Raportul se deschide pe luna trecută, cu filtrul **Produse stocabile** și gruparea **Produs**. El cuprinde facturile client, notele de credit și chitanțele postate.

![Raport analiză profit: valoare vânzare, cost, profit, adaos și marjă pe produs](../images/mrj_04_raport_profit.png)

| Coloană | Ce arată |
|---|---|
| **Valoare vânzare** | vânzarea fără TVA |
| **Valoare cost** | costul mărfii |
| **Valoare profit** | vânzare minus cost |
| **Adaos (%)** | profit raportat la cost |
| **Marjă profit (%)** | profit raportat la vânzare |

Pe totaluri, Odoo calculează adaosul și marja din sume. Nu face media rândurilor.

- Pentru servicii și produse fără stoc, scoateți filtrul **Produse stocabile**.
- Grupați după agent, client, categorie, factură, jurnal sau dată.
- Exportați tabelul din butonul de descărcare.

Raportul este o analiză de gestiune, nu rezultatul contabil.

## 3. Recalculați costul

Recalculați dacă livrarea s-a validat după factură sau ați corectat costul produsului.

- Treceți raportul pe listă.
- Scoateți gruparea **Produs** și selectați liniile.
- Apăsați **Acțiuni → Actualizare preț achiziție**.

![Raportul de profit pe listă, cu acțiunea Actualizare preț achiziție](../images/mrj_13_raport_actiuni.png)

- Lăsați bifat **Preț din livrare** și apăsați **Aplică**.

![Asistentul Actualizare preț achiziție cu bifele Pentru toate liniile și Preț din livrare](../images/mrj_05_actualizare_pret_achizitie.png)

:::{warning}
Recalcularea schimbă profitul deja raportat. Notele contabile nu se modifică. Pentru perioade închise, cereți acordul conducerii.
:::

:::{warning}
**Pentru toate liniile** recalculează întreg istoricul, nu doar selecția.
:::

Fără **Preț din livrare**, Odoo ia costul curent al produsului pe facturi. Acest cost poate diferi de cel al mărfii livrate atunci. Folosiți varianta bifată.

Pe notele de credit, Odoo nu ia costul curent. O stornare la același preț preia costul din factură. O reducere de preț rămâne cu cost 0.

Odoo mai recalculează o dată pe zi liniile facturate în ultimele 7 zile. Această rulare nu scrie niciodată cost 0.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Cost greșit sau 0 în raport | Validați livrarea, apoi recalculați costul. |
| Factură fără livrare, cost corectat manual | Recalcularea zilnică și cea cu **Preț din livrare** păstrează costul. Nu debifați **Preț din livrare**. |
| „În raportul de profit se pot modifica doar liniile de factură.” | Rândurile bonurilor de casă sunt doar pentru citire. |
| Meniul **Raport analiză profit** lipsește | Cereți rolul **Administrator** pe Vânzări. |
