# Configurare politici SLA

O politică SLA stabilește în câte ore de lucru trebuie să ajungă un tichet într-o etapă. Odoo aplică politica tichetelor care corespund criteriilor.

## Înainte de a începe

- Echipa are bifată opțiunea **Politici SLA** (vedeți [Creare echipe helpdesk](creare-echipe-helpdesk.md)).
- Etapa țintă există pentru echipă.
- Programul de lucru al echipei este corect, deoarece termenul se calculează din el.

## 1. Creați politica

- Deschideți **Serviciu de asistență tehnică → Configurare → Politici SLA**.
- Apăsați **Nou(ă)**.

![Meniul Politici SLA și butonul Nou(ă)](images/sla_01_meniu.png)

- Completați numele politicii.
- Adăugați o descriere scurtă.

![Numele și descrierea politicii](images/sla_02_nume_descriere.png)

## 2. Definiți criteriile

- La **HelpDesk Echipă**, alegeți echipa. Câmpul este obligatoriu.
- La **Prioritate**, alegeți numărul de stele.
- Opțional, completați **Etichete** și **Clienți**.

![Criteriile politicii: echipă, prioritate, etichete și clienți](images/sla_04_criterii.png)

Prioritatea tichetului trebuie să fie exact cea din politică. O politică fără stele se aplică numai tichetelor fără stele. La **Etichete**, este suficientă una dintre cele alese.

## 3. Stabiliți ținta

- La **Atingere Stadiu**, alegeți etapa la care trebuie să ajungă tichetul.
- La **În**, completați numărul de **Ore de lucru**.
- La **Excludere Etape**, alegeți etapele al căror timp nu se numără.

În exemplu, ținta este **Rezolvat** în 8 ore de lucru. Timpul petrecut în „Așteaptă piese” nu se numără.

![Ținta politicii: etapa, orele și etapele excluse](images/sla_03_tinta.png)

Salvați politica.

## 4. Verificați pe un tichet nou

Creați un tichet pentru echipă, cu prioritatea din criterii. Sub titlu apar politica aplicată și termenul.

![Tichet urgent cu politica SLA și termenul](images/sla_05_tichet_cu_sla.png)

Eticheta politicii își schimbă culoarea:

| Culoare | Înseamnă |
|---|---|
| Gri | Termenul este în curs |
| Verde | Tichetul a atins etapa la timp |
| Roșu | Termenul este depășit |

Pentru analiză, deschideți **Raportare → Stare Analiză SLA**.

**Proces:** HP003
