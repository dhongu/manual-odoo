# Setările verificării limitei de credit

Administratorul stabilește aici ce verifică Odoo la confirmarea unei comenzi de vânzare. Setările se fac o singură dată.

## Înainte de a începe

- Aveți nevoie de un administrator.
- Drepturile și limitele sunt în articolul [Control limită de credit](01-control-limita-de-credit.md).

## 1. Activați limita standard

- Deschideți **Contabilitate → Configurare → Setări**.
- Bifați **Limită de credit pentru vânzări**. Opțiunea este oprită implicit.
- Opțional, completați **Limită de credit implicită** pentru clienții fără limită proprie.

Cu o limită implicită completată, „limita 0” nu mai înseamnă „fără limită” pentru acei clienți.

## 2. Setați parametrii de verificare

- Deschideți **Vânzări → Configurare → Setări**, secțiunea **Limită de credit**.
- Modificați setările și apăsați **Salvează**.

![Setările limitei de credit, cu Toleranța încadrată](../images/cr02_01_setari.png)

| Setare | Ce face | Valoare inițială |
|---|---|---|
| **Toleranță limită de credit** | Acceptă o depășire mică, de exemplu din rotunjiri. | 1 |
| **Telefon contabilitate** | Păstrează numărul contabilității. | n/a |
| **Comenzi cu termen de plată imediat** | Stabilește ce se verifică la plata imediată. | **Scutită de orice verificare de credit** |
| **Ore până la expirarea permisiunii de vânzare peste credit** | Durata unei excepții temporare. | 24 |
| **Calculează creditul din facturi** | Datoria se calculează din facturile neplătite. | oprit |
| **Comenzi cu o tranzacție de plată** | Ce plată scutește comanda. | **Orice tranzacție** |
| **Conturi suplimentare incluse în datorie** | Adaugă soldul altor conturi, de exemplu 4118, 413, 418. | gol |
| **Include comenzile confirmate nefacturate** | Adaugă partea nefacturată a comenzilor. | oprit |
| **Clienți fără limită de credit** | Ce se verifică la limita 0. | **Nimic** |
| **Motiv obligatoriu la modificarea limitei de credit** | Cere un motiv la schimbarea limitei pe client. | oprit |

**Comenzi cu termen de plată imediat** are trei valori:

- **Scutită de orice verificare de credit**: comanda se confirmă fără verificare;
- **Scutită doar de limită**: Odoo verifică restanțele;
- **Verificată ca oricare alta**: Odoo verifică limita și restanțele.

**Clienți fără limită de credit** are valorile **Nimic**, **Doar facturile restante** și **Tot ce e deschis**. Ultima refuză comanda dacă există ciorne, facturi neplătite, comenzi nefacturate sau restanțe.

**Comenzi cu o tranzacție de plată** are și variante care scutesc doar plățile reușite sau pe cele care acoperă totalul.

Cu **Calculează creditul din facturi**, încasările nealocate și soldurile inițiale din note contabile nu intră în calcul.

Nu treceți la conturi suplimentare conturile 411, 4111, 461 sau 419. Primele sunt deja în sold, iar 419 este o datorie a firmei.

:::{important}
Alegeți fie contul 418, fie comenzile nefacturate. Împreună, livrările nefacturate se numără de două ori.
:::
