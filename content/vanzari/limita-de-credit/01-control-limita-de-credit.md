# Control limită de credit pentru parteneri

Odoo blochează confirmarea unei comenzi dacă datoria clientului și valoarea comenzii depășesc limita de credit. Blochează comanda și dacă clientul are facturi restante.

Verificarea are loc la apăsarea butonului **Confirmă** și nu generează note contabile.

Continuați cu [Setările verificării](02-setarile-verificarii.md) și [Confirmarea comenzilor peste limită](03-confirmarea-comenzilor-peste-limita.md).

## Înainte de a începe

- Pentru drepturi și setări aveți nevoie de un administrator.
- Pentru limita unui client aveți nevoie de dreptul **Modifică limite de credit**.

## 1. Acordați drepturile

- Activați modul dezvoltator.
- Deschideți **Setări → Utilizatori & Companii → Grupuri** și deschideți grupul.
- În pagina **Utilizatori**, adăugați persoanele.

![Grupul Modifică limite de credit, cu pagina Utilizatori încadrată](../images/cr01_01_grup.png)

| Grup | Cui îl acordați | Ce permite |
|---|---|---|
| **Modifică limite de credit** | de regulă contabilului | modifică limita, zilele de grație și excepția, blochează clientul la credit |
| **Poate aproba comenzi de vânzare peste limita de credit** | de regulă managerului de vânzări | confirmă comenzile blocate |

:::{warning}
Primul drept nu permite confirmarea unei comenzi blocate. Dacă aceeași persoană aprobă comenzi, acordați ambele drepturi.
:::

:::{important}
Pentru un aprobator, Odoo nu verifică limita și restanțele. Verifică numai blocarea la credit. Acordați dreptul doar persoanelor care decid asupra creditului.
:::

## 2. Configurați echipa de vânzări

- Deschideți **Vânzări → Configurare → Echipe de vânzări** și echipa.
- Selectați **Lider de echipă**. Liderul primește cererile de aprobare.
- Pentru o echipă fără risc de credit, de exemplu cu plată la livrare, bifați **Ignoră limita de credit**.

![Echipa de vânzări, cu Lider de echipă și Ignoră limita de credit încadrate](../images/cr01_02_echipa.png)

Liderul are nevoie de dreptul de aprobare. Fără lider, cererea rămâne la cel care o trimite.

## 3. Setați limita și excepțiile pe client

Limita se pune pe **firma** clientului, nu pe o adresă de livrare sau pe o persoană de contact.

- Deschideți fișa firmei, pagina **Vânzări & Achiziții**, secțiunea **Informație fiscală**.
- Completați **Limită de credit**, cu TVA. Opțional, completați **Motivul modificării limitei**.
- Completați **Zile de grație**: numărul de zile după scadență în care suma nu este restantă.
- Bifați **Permite vânzare peste credit?** numai pentru o excepție de la limită și restanțe.

![Fișa clientului, cu limita de credit, zilele de grație și bifa încadrate](../images/cr01_04_client.png)

**Exemplu:** o factură are scadența pe 31 octombrie. Cu 10 zile de grație, ea este restantă din 11 noiembrie.

## 4. Schimbați limita sau blocați clientul

- Deschideți pagina **Control credit** a firmei.
- Pentru o limită nouă, apăsați **Schimbă limita de credit** și completați motivul.
- Pentru a opri vânzarea, apăsați **Blochează la credit** și completați motivul.

![Pagina Control credit, cu butoanele de blocare și de schimbare a limitei și istoricul](../images/cr01_03_control.png)

Odoo păstrează aici istoricul limitei. Istoricul general este la **Vânzări → Configurare → Istoric limită de credit**.

Blocarea oprește confirmarea indiferent de limită și se aplică **și aprobatorilor**. Trec doar comenzile cu excepția aprobată pe comandă sau plătite integral.

