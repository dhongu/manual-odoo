# Control limită de credit pentru parteneri

Odoo blochează confirmarea unei comenzi de vânzare dacă datoria clientului și valoarea comenzii depășesc limita de credit. Odoo blochează comanda și dacă clientul are facturi restante.

Verificarea are loc la apăsarea butonului **Confirmă**. Verificarea nu generează note contabile.

Acest articol descrie drepturile, echipele și limita clientului. Continuați cu [Setările verificării limitei de credit](02-setarile-verificarii.md) și [Confirmarea comenzilor peste limita de credit](03-confirmarea-comenzilor-peste-limita.md).

## Înainte de a începe

- Pentru drepturi și setări, aveți nevoie de un administrator.
- Pentru limita unui client, aveți nevoie de dreptul **Modifică limite de credit**.
- Același utilizator are nevoie și de drepturi de facturare, altfel nu vede câmpurile de pe fișa clientului.

## 1. Acordați drepturile

- Activați modul dezvoltator.
- Deschideți **Setări → Utilizatori & Companii → Grupuri**.
- Deschideți grupul și adăugați utilizatorii în pagina **Utilizatori**.

![Grupul de drepturi, cu pagina Utilizatori](../images/credit_14_grup_utilizatori.png)

| Grup | Cui îl acordați | Ce permite |
|---|---|---|
| **Modifică limite de credit** | de regulă contabilului | modifică limita, zilele de grație și excepția de pe client |
| **Poate aproba comenzi de vânzare peste limita de credit** | de regulă managerului de vânzări | confirmă comenzile blocate |

:::{warning}
Dreptul **Modifică limite de credit** nu permite confirmarea unei comenzi blocate. Dacă aceeași persoană aprobă comenzi, acordați ambele drepturi.
:::

:::{important}
Odoo nu verifică nicio comandă confirmată de un utilizator cu dreptul de aprobare. Acordați acest drept doar persoanelor care decid asupra creditului.
:::

## 2. Configurați echipele de vânzări

- Deschideți **Vânzări → Configurare → Echipe** și deschideți echipa.
- Selectați **Lider de echipă**. Liderul primește cererile de aprobare.
- Pentru o echipă fără risc de credit, de exemplu cu plată la livrare, bifați **Ignoră limita de credit**.

![Fișa echipei de vânzări cu Lider de echipă și bifa Ignoră limita de credit](../images/credit_03_sale_team_ignore.png)

Liderul are nevoie de dreptul **Poate aproba comenzi de vânzare peste limita de credit**. Fără lider, cererea rămâne la utilizatorul care o trimite.

## 3. Setați limita pe client

Limita se pune pe **firma** clientului, nu pe o adresă de livrare sau pe o persoană de contact.

- Deschideți **Contacte** și deschideți fișa firmei.
- Deschideți pagina **Facturare**, secțiunea **Limite de credit**.
- Bifați **Limită partener** și completați suma, cu TVA. Salvați.

![Pagina Facturare a clientului, cu Total de încasat și Limită partener](../images/credit_01_partner_credit_limit.png)

Dacă **Limită partener** nu poate fi modificată, nu aveți dreptul **Modifică limite de credit**.

Fără bifă, clientul primește limita implicită a companiei. Suma **Total de încasat** arată soldul de încasat. Conturile suplimentare și comenzile nefacturate nu sunt incluse.

## 4. Setați zilele de grație și excepția permanentă

- Deschideți pagina **Vânzări & Achiziții**, secțiunea **Informație fiscală**.
- Completați **Zile de grație**: numărul de zile după scadență în care suma nu este restantă.
- Bifați **Permite vânzare peste credit?** numai pentru o excepție de la limită și restanțe. Salvați.

![Secțiunea Informație fiscală cu Permite vânzare peste credit și Zile de grație](../images/credit_01b_partner_over_credit.png)

**Exemplu:** o factură are scadența pe 31 octombrie.

- Cu **Zile de grație** 0, factura este restantă din 1 noiembrie.
- Cu **Zile de grație** 10, factura este restantă din 11 noiembrie.

La duplicarea unui client, Odoo nu copiază excepția și zilele de grație. Excepția cu termen este descrisă în articolul [Derogarea temporară de la limita de credit](05-derogarea-temporara.md).
