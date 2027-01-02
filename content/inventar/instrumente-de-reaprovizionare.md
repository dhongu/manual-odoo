# Instrumente de reaprovizionare

Aceste funcții apar numai dacă firma le folosește. Ele completează regulile din articolul [Definire reguli de comandare](definire-reguli-de-comandare.md).

## 1. Creați reguli automat

Odoo creează o regulă pentru fiecare produs stocabil nou, cu **Min** 0, **Maxim** 0 și declanșare **Manual**. Administratorul poate schimba declanșarea implicită în **Auto**.

- Administratorul selectează **Generare reguli de reaprovizionare** pe depozit, în pagina **Configurație depozit**. Câmpul apare numai cu mai multe depozite sau cu rute în mai mulți pași.
- Pentru produsele existente, selectați-le în lista de produse.
- În **Acțiuni**, apăsați **Creează regulă**.
- Completați apoi **Min** și **Maxim** în regulile create.

Pentru cantități diferite pe mai multe locații, deschideți produsul. În **Acțiuni**, apăsați **Deschide asistentul pentru reguli**.

:::{important}
Asistentul nu verifică dacă există deja o regulă. Alegeți numai locații fără regulă.
:::

## 2. Aflați de ce Odoo propune o cantitate

- Deschideți **Inventar → Operații → Aprovizionare → Reaprovizionare**.
- Selectați un singur rând.
- În **Acțiuni**, apăsați **De ce această reaprovizionare?**.

![Dialogul De ce această reaprovizionare, cu cantitatea de comandat 22 și calculul prognozei](images/rc_07_de_ce_aceasta_reaprovizionare.png)

Dialogul arată:

- cum s-a calculat prognoza;
- de ce rezultă cantitatea, inclusiv rotunjirea la multiplu;
- termenul de livrare și orizontul;
- problemele posibile, de exemplu lipsa furnizorului.

Dialogul doar explică și nu schimbă nimic. Butonul **Deschide raportul de prognoză** arată documentele din calcul.

## 3. Urmăriți limite simple de stoc pe produs

Aceste limite sunt separate de regulile de reaprovizionare și nu creează comenzi.

- Deschideți produsul.
- În pagina **Informații generale**, completați **Minim total** și **Maxim total**.
- Salvați.

![Produsul cu Minim total 20 și Maxim total 50](images/rc_08_limite_pe_produs.png)

Limitele se compară cu stocul total al produsului, pe toate variantele.

- În lista de produse, aplicați filtrul **Sub minim**, ca să vedeți produsele sub minim.
- Selectați produsele și, în **Acțiuni**, apăsați **Generează raportul de reaprovizionare**.
- Apăsați **Generează Excel** și descărcați fișierul.

![Meniul Acțiuni al listei de produse, cu Generează raportul de reaprovizionare](images/rc_09_raport_limite.png)

Fișierul arată pentru fiecare produs cât lipsește până la minim și până la maxim. Creați comenzile manual.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Produsul nou nu are regulă. | Verificați că este urmărit în stoc și că depozitul permite regulile automate. |
| Regulile automate nu apar în **Reaprovizionare**. | Scoateți filtrul **De reaprovizionat**, deoarece regulile cu 0 nu au nimic de comandat. |
| Vreți un produs de tip kit, dar produsul are deja o regulă. | Ștergeți regula înainte de a crea lista de materiale. |
| Apare **Selectați o singură regulă de reaprovizionare ca să vedeți de ce este reaprovizionată.** | Selectați un singur rând. |
