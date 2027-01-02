# Configurare produs de tip set

Un set (kit) este un produs format din componente pe care le livrați neasamblate. Pe oferta și pe comanda de vânzare apare o singură linie, cu setul. Pe livrare, Odoo afișează fiecare componentă.

Setul nu se fabrică: nu aveți nevoie de o comandă de producție.

## Înainte de a începe

- Aplicațiile **Inventar**, **Vânzări** și **Producție** sunt instalate.
- Componentele există ca produse și au stocul urmărit.
- Aveți dreptul de a crea produse și liste de materiale.

În exemplu, „Set birou Demo” conține un blat, 4 picioare metalice și un set de șuruburi.

## 1. Creați produsul set

- Deschideți **Inventar → Produse → Produse**.
- Apăsați **Nou(ă)**.

![Lista de produse din aplicația Inventar, cu butonul Nou(ă)](images/set_01_produse.png)

- Completați numele setului.
- La **Tip produs**, selectați **Bunuri**.
- Debifați **Urmărește stocul**. La un produs nou, bifa este activă.
- Completați **Preț vânzare** și salvați.

Odoo nu calculează prețul setului din prețurile componentelor. Completați prețul pe produs sau modificați-l direct pe ofertă.

Alegeți **Politică de facturare** după regula firmei. Cu **Cantități livrate**, facturați după livrare.

![Fișa produsului Set birou Demo, cu butonul Listă de materiale](images/set_02_produs_set.png)

## 2. Creați lista de materiale de tip set

- Pe fișa produsului, apăsați **Listă de materiale**.
- Apăsați **Nou(ă)**.
- La **Tip LdM**, selectați **Set**.
- În pagina **Componente**, apăsați **Adăugă o linie** pentru fiecare componentă.
- În coloana **Integrant**, selectați componenta. În coloana **Cantitate**, introduceți cantitatea pentru un set.
- Salvați.

![Lista de materiale de tip Set, cu trei componente și cantitățile lor](images/set_03_lista_materiale.png)

:::{warning}
Un produs cu regulă de reaprovizionare nu poate primi o listă de materiale de tip set. Reaprovizionați componentele, nu setul. Dacă firma creează reguli automat, ștergeți întâi regula setului.
:::

## 3. Vindeți setul

- Creați o ofertă în **Vânzări** și adăugați setul pe o linie.
- Apăsați **Confirmă**.

Comanda are o singură linie, cu setul.

![Comanda de vânzare cu o singură linie pentru setul de birou](images/set_04_comanda.png)

- Apăsați butonul **Livrare**.

Livrarea conține componentele, cu cantitățile înmulțite cu numărul de seturi. Sub fiecare componentă apare numele setului.

![Livrarea cu cele trei componente ale setului, toate disponibile](images/set_05_livrare.png)

- Apăsați **Validează**.

Odoo scade din stoc componentele. Pe comandă, coloana **Livrat** arată numărul de seturi livrate.

![Comanda după livrare, cu 2 seturi livrate](images/set_06_livrat.png)

Odoo calculează cantitatea **Livrat** din componenta cu cel mai mic raport livrat față de necesar.

## 4. Găsiți listele de materiale

- Deschideți **Producție → Produse → Liste de materiale**.

Lista arată toate listele de materiale, cu **Tip LdM** pe fiecare rând.

![Lista de liste de materiale, cu setul de birou de tip Set](images/set_07_liste_materiale.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Stocul componentelor nu ajunge pentru toate seturile. | Puteți confirma comanda. Livrarea rezervă doar ce este în stoc. Reaprovizionați componentele. |
| Setul arată un stoc, deși nu are stoc propriu. | Odoo calculează stocul setului din stocul componentelor. |
| La salvarea listei apare un mesaj care începe cu „Nu puteți crea o listă de materiale de tip kit”. | Produsul are o regulă de reaprovizionare. Ștergeți regula sau alegeți alt produs. |

**Proces:** ST014
