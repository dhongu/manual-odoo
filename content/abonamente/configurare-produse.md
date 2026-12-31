# Configurare produse

Un produs de abonament se facturează repetat, după un plan recurent. Îl puteți crea din **Abonamente**.

## Înainte de a începe

- Planurile recurente există (vedeți [Configurare plan recurent](configurare-plan-recurent.md)).
- Aveți dreptul de a crea produse.

## 1. Creați produsul

- Deschideți **Abonamente → Produse → Produse**.
- Apăsați **Nou(ă)**.

- Scrieți numele produsului.
- Verificați că bifa **Abonamente** este activă.

## 2. Completați informațiile generale

- La **Tip produs**, alegeți **Bunuri**, **Serviciu** sau **Combo**.
- La **Politica de facturare**, alegeți când se facturează.
- Completați **Preț vânzare**.
- Verificați **Taxe pe vânzări**. Odoo propune taxa pentru bunuri, **21% G**. Pentru servicii cu cota standard, alegeți **21% S**.

![Tipul, politica de facturare, prețul și taxa](images/su_05_produs.png)

Cu politica **Cantități comandate**, abonamentul se facturează la începutul perioadei. Celelalte politici depind de livrare, de pontaje sau de jaloane de proiect.

În pagina **Contabilitate** a produsului verificați contul de venituri. Fără un cont ales, Odoo folosește 707, contul pentru mărfuri. Pentru servicii, alegeți 704. Pentru chirii și redevențe, contul este 706. Confirmați contul cu contabilul.

## 3. Introduceți prețurile pe planuri

- Deschideți pagina **Prețuri recurente** și apăsați **Adăugă o linie**.
- Alegeți **Plan recurent** și completați **Preț**.
- Opțional, alegeți o **Listă de prețuri**.
- Repetați pentru fiecare plan și salvați.

![Prețurile lunar și anual ale produsului, cu opțiunile de abonament](images/su_07_preturi.png)

## 4. Setați opțiunile de abonament

Tot în pagina **Prețuri recurente**, la **Opțiuni**:

- **Aceptă vânzare unică**: produsul se poate vinde și o singură dată.
- **Preț proporțional**: Odoo calculează prețul proporțional pentru perioadele incomplete. Pentru sume deja facturate, Odoo nu face singur o notă de credit.

**Proces:** AB002
