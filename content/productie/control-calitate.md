# Control de calitate

Un punct de control cere automat o verificare atunci când primiți, produceți sau livrați un produs. Operatorul înregistrează rezultatul, iar produsele neconforme primesc o alertă de calitate.

Exemplul folosește un blat de stejar de 40 mm, verificat la recepție și înainte de livrare, și o masă verificată în producție.

## Înainte de a începe

- Aplicația **Calitate** este instalată.
- Ați stabilit ce se verifică, în ce etapă și între ce limite.
- Există o echipă de calitate care primește alertele, definită în **Calitate → Configurare → Echipe Calitate**.

## 1. Creați un punct de control

- Deschideți **Calitate → Controlul calității → Puncte de Control** și apăsați **Nou(ă)**.
- Scrieți un titlu clar, deoarece operatorul îl vede la verificare.
- Selectați produsele ① sau categoriile de produse la care se aplică.
- În **Operații** ②, selectați operația care declanșează verificarea, de exemplu recepția.
- Alegeți **Tip** ③. Pentru o dimensiune, selectați **Măsurare**, apoi completați **Normă** ④ și **Toleranță**.
- În fila **Instrucțiuni**, explicați cum se face verificarea.

![Punctul de control pentru grosimea blatului, cu produsul, operația, tipul și norma](images/cal_01_punct.png)

Alegeți tipul după modul în care se constată rezultatul. Cele mai folosite sunt:

- **Trecut - Eșuat**: operatorul decide dacă produsul este conform.
- **Măsurare**: Odoo compară valoarea introdusă cu limitele stabilite.
- **Fa o fotografie**: operatorul atașează o imagine, ca dovadă a stării produsului.
- **Instrucțiuni**: operatorul confirmă că a citit și a aplicat un pas.

**Control în funcție de** stabilește câte verificări apar: una pe toată operația, una pentru fiecare produs sau una pentru fiecare cantitate înregistrată. Cu **Control Frecvență**, puteți verifica numai o parte din operații.

În fila **Mesaj în caz de eșec**, scrieți ce face operatorul cu produsul neconform, deoarece mesajul apare imediat după un rezultat negativ.

![Lista punctelor de control pentru recepție și pentru livrare](images/cal_02_lista.png)

## 2. Verificați marfa la recepție

- Deschideți recepția și apăsați **Verificări Calitate** ① înainte de a o valida.

![Recepția cu butonul Verificări Calitate](images/cal_03_receptie.png)

- Introduceți valoarea măsurată ① și apăsați **Validează** ②.
- Repetați pentru fiecare verificare afișată, iar la tipul **Trecut - Eșuat** apăsați **Pass** sau **Eșuat**.

![Fereastra de măsurare, cu valoarea introdusă și cu butonul Validează](images/cal_04_masurare.png)

Dacă valoarea este în afara limitelor, Odoo afișează intervalul acceptat. Apăsați **Măsurare Corectă** dacă ați greșit valoarea sau confirmați rezultatul, dacă măsurarea este bună.

![Mesajul de verificare eșuată, cu valoarea măsurată și cu limitele](images/cal_05_esec.png)

:::{important}
O verificare eșuată nu blochează transferul. Validați recepția numai după ce ați decis ce faceți cu marfa.
:::

Dacă un operator apasă **Validează** fără să fi făcut verificările, Odoo le deschide pe rând. După ultimul răspuns, operatorul apasă din nou **Validează**, pentru a finaliza transferul.

Un utilizator cu rolul **Administrator** în **Calitate** poate valida transferul fără verificări și fără niciun avertisment. Dați acest rol numai persoanelor care răspund de calitate.

## 3. Tratați produsele neconforme

După o verificare eșuată, pe transfer apare butonul **Alertă Calitate**.

- Apăsați **Alertă Calitate** și completați un titlu din care se înțelege problema.
- Descrieți problema și cantitatea afectată, apoi alegeți responsabilul și prioritatea.
- În fila **Acțiuni corective**, scrieți ce se face cu marfa.
- Mutați alerta prin etape pe măsură ce o tratați, până la **Rezolvat**.

![Alerta de calitate pentru blatul cu grosimea sub limită](images/cal_07_alerta.png)

Înainte de validarea recepției, alegeți ce faceți cu marfa neconformă:

- Dacă refuzați o parte din marfă, reduceți cantitatea primită. Pentru rest, creați o comandă restantă numai dacă furnizorul trimite înlocuirea.
- Dacă păstrați marfa până la o decizie, primiți-o într-o locație separată, ca să nu fie vândută sau consumată.
- Dacă marfa este deja în stoc, faceți un [retur la furnizor](../achizitii/retur-de-produse-stocabile.md).

Dacă factura cuprinde și marfa refuzată, cereți furnizorului să o corecteze.

## 4. Verificați produsele în producție

Pentru o verificare în timpul fabricației, legați punctul de control de tipul de operație **Producție** și de operația din lista de materiale.

- Deschideți comanda de producție și apăsați **Atelier**, unde lucrează operatorul.
- La prima folosire, apăsați **Activați centrele de lucru** și bifați centrele urmărite.
- Selectați centrul de lucru din partea de sus. Pe cardul operației, găsiți verificarea sub numele produsului.
- Apăsați bifa dacă rezultatul este bun sau semnul X dacă produsul este neconform, iar pentru instrucțiuni apăsați **i**.

![Cardul operației din atelier, cu verificarea Muchii și finisaj](images/cal_10_atelier.png)

Operația nu se poate închide fără rezultatul verificării. Dacă apăsați **Produce** direct pe comandă, Odoo cere mai întâi verificarea din atelier.

## 5. Verificați marfa înainte de livrare

Creați un punct de control separat pentru operația de livrare, de exemplu pentru ambalaj și etichetă. Pentru o singură verificare pe colet, alegeți **Operație** în **Control în funcție de**.

- Pe livrarea pregătită, apăsați **Verificări Calitate** înainte de plecarea mărfii.
- Controlați ambalajul, eticheta și cantitatea, apoi apăsați **Pass** sau **Eșuat**.
- Validați livrarea numai dacă rezultatul este bun, altfel creați o alertă de calitate.

![Verificarea ambalajului și a etichetei înainte de livrare](images/cal_11_livrare.png)

## 6. Urmăriți rezultatele

- Deschideți **Calitate → Controlul calității → Verificări Calitate** pentru lista completă a verificărilor.
- Deschideți **Calitate → Raportare → Analiză Verificare Calitate** pentru rezultatele pe produse și perioade.
- Deschideți **Calitate → Raportare → Analiza alertelor de calitate** pentru problemele repetate.

![Lista verificărilor, cu rezultatele Trecut și Eșuat](images/cal_08_verificari.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Transferul s-a finalizat fără verificări. | L-a validat un utilizator cu rolul **Administrator** în **Calitate**. Verificați marfa și creați alerta, dacă este cazul. |
| Verificarea nu apare pe transfer. | Controlați produsul și operația din punctul de control, apoi data creării lui. Un punct creat după confirmarea transferului se aplică numai transferurilor următoare. |
| „Trebuie să finalizați verificările de calitate folosind Shop Floor…” | Deschideți **Atelier** și completați verificarea, apoi închideți comanda de producție. |
| Ați validat din greșeală marfa neconformă. | Creați alerta din transferul efectuat, apoi mutați marfa într-o locație separată sau returnați-o. |
| Produsele neconforme nu se pot folosi. | Înregistrați-le ca **Rebut** și informați contabilul, apoi păstrați constatarea și dovada distrugerii, necesare pentru impozit și TVA. |

## Articole conexe

- [Gestionare comenzi de lucru](gestionare-comenzi-de-lucru.md)
- [Gestionare operații producție](gestionare-operatii-productie.md)
- [Retur de produse stocabile](../achizitii/retur-de-produse-stocabile.md)

**Procese:** QC000, QC001, QC002, QC003
