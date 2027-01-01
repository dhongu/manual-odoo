# Prețuri, reduceri și promoții la casă

La casă, prețul vine de pe fișa produsului, dintr-o listă de prețuri sau dintr-o promoție. Casierul poate da și o reducere pe linie, dacă îi permiteți.

## Înainte de a începe

- Produsele sunt pregătite pentru casă (vedeți [Pregătirea produselor pentru casă](pregatire-produse.md)).
- Ați stabilit cine poate da reduceri și cât de mari.

## 1. Stabiliți ce se permite la casă

- Deschideți **Punct de vânzare → Configurare → Setări** și alegeți punctul de vânzare.
- În secțiunea **Prețuri**, bifați **Liste de prețuri flexibile** ①.
- La **Disponibil** ②, adăugați listele folosite la casă. La **Implicit**, alegeți lista obișnuită.
- Bifați **Reduceri de linie** ③ dacă permiteți reduceri date de casier.
- Bifați **Control preț** ④ dacă numai responsabilii pot schimba prețul.
- Apăsați **Salvează**.

![Secțiunea Prețuri cu listele disponibile, reducerile de linie și controlul prețului](images/pr_01_setari.png)

Cu **Control preț** activ, butonul **Preț** este blocat pentru casierii cu drepturi de bază.

**Atenție:** Odoo nu limitează procentul reducerii de linie. Dacă aveți o limită, comunicați-o casierilor și verificați zilnic reducerile. Casierii trecuți la **Drepturi minime** nu pot da reduceri.

## 2. Creați o listă de prețuri

- Deschideți **Punct de vânzare → Produse → Liste de prețuri** și apăsați **Nou(ă)**.
- Completați denumirea ①.
- Adăugați o regulă ②, de exemplu 10% reducere la toate produsele.

![Lista de prețuri Clienți fideli cu o reducere de 10% la toate produsele](images/pr_05_lista.png)

Regulile sunt explicate în [Configurare liste de preț](../vanzari/configurare-liste-de-pret.md).

## 3. Creați o promoție

- Deschideți **Punct de vânzare → Produse → Reducere și loialitate** și apăsați **Nou(ă)**.
- Completați denumirea ① și alegeți tipul programului ②.
- Verificați că este bifat **Punct de vânzare** ③.
- Adăugați condiția ④, de exemplu o valoare minimă de 100 de lei.
- Adăugați recompensa ⑤, de exemplu 5% reducere la comandă.

![Programul Reducere 5% peste 100 lei cu condiția și recompensa](images/pr_06_program.png)

Completați **Dată început** și **Dată sfârșit**, ca promoția să se oprească singură. Cardurile cadou se creează din **Punct de vânzare → Produse → Carduri cadou și portofel electronic**.

## 4. Schimbați lista de prețuri pe o comandă

- La casă, apăsați **⋮**, apoi butonul cu numele listei curente.
- Alegeți lista ①.

![Fereastra Selectați lista de prețuri, cu lista Clienți fideli](images/pr_02_lista.png)

Odoo recalculează prețurile de pe comandă. Dacă lista este trecută pe fișa clientului, ea se aplică la alegerea clientului.

## 5. Dați o reducere pe linie

- Selectați produsul de pe comandă.
- Apăsați **%** ① și introduceți procentul.
- Verificați reducerea pe linie ② și totalul.

![Comanda cu o reducere de 5% pe linia agendei](images/pr_03_reducere.png)

Pentru o reducere la toată comanda, administratorul bifează **Reduceri globale** în setări.

## 6. Verificați promoția

- Adăugați produse până la valoarea cerută de promoție.
- Verificați linia de reducere ①.

![Comanda peste 100 de lei, cu linia de reducere de 5% adăugată automat](images/pr_04_promotie.png)

Dacă promoția cere un cod, apăsați **⋮**, apoi **Introduceți codul**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Promoția nu apare la casă | Verificați **Punct de vânzare**, perioada și condiția, apoi apăsați **☰** și **Reîncarcă datele**. |
| Comanda are și garanție SGR | Garanția nu se reduce. Verificați totalul și nu dați reducere pe linia garanției (vedeți [Garanția SGR](../contabilitate/sgr.md)). |
| Clientul returnează un produs cu reducere | Faceți returul din comanda inițială. Odoo restituie prețul plătit. |
| Reducerea trebuie anulată | Selectați linia, apăsați **%** și introduceți 0. |

## Articole conexe

- [Configurare liste de preț](../vanzari/configurare-liste-de-pret.md)
- [Bon fiscal din punctul de vânzare](bon-pos.md)
- [Rapoartele punctului de vânzare](rapoarte-pos.md)

**Proces:** PS011
