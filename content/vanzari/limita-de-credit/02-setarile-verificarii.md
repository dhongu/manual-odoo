# Setările verificării limitei de credit

Administratorul stabilește aici ce verifică Odoo la confirmarea unei comenzi de vânzare. Setările se fac o singură dată, înainte de utilizare.

## Înainte de a începe

- Aveți nevoie de un administrator.
- Drepturile și limitele clienților sunt descrise în articolul [Control limită de credit pentru parteneri](01-control-limita-de-credit.md).

## 1. Setați parametrii de verificare

- Deschideți **Vânzări → Configurare → Setări**, secțiunea **Limită de credit**.
- Modificați setările de mai jos, apoi apăsați **Salvează**.

![Secțiunea Limită de credit din setările de vânzări, cu toate opțiunile de verificare](../images/credit_02_settings_credit_limit.png)

| Setare | Ce face | Valoare inițială |
|---|---|---|
| **Toleranță limită de credit** | Acceptă o depășire mică, de exemplu din rotunjiri. Se aplică limitei, restanțelor și aprobărilor. | 1 |
| **Telefon contabilitate** | Păstrează numărul contabilității. Mesajul de blocare nu îl afișează. | n/a |
| **Comenzi cu termen de plată imediat** | Stabilește ce se verifică la comenzile cu plată imediată. | **Scutită de orice verificare de credit** |
| **Ore până la expirarea permisiunii de vânzare peste credit** | Stabilește durata unei excepții temporare pe client. | 24 |
| **Calculează creditul din facturi** | Calculează datoria din facturile neplătite, nu din soldul contabil. | oprit |
| **Comenzi cu o tranzacție de plată** | Stabilește ce tranzacție de plată scutește comanda de verificare. | **Orice tranzacție** |
| **Conturi suplimentare incluse în datorie** | Adaugă la datorie soldul altor conturi, de exemplu 4118,413,418. | gol |
| **Include comenzile confirmate nefacturate** | Adaugă la datorie partea nefacturată a comenzilor confirmate. | oprit |
| **Clienți fără limită de credit** | Stabilește ce se verifică la un client cu limita 0. | **Nimic** |

Pentru **Comenzi cu termen de plată imediat** aveți trei valori:

- **Scutită de orice verificare de credit**: comanda se confirmă fără verificare. Facturile cu plată imediată nu intră în restanțe.
- **Scutită doar de limită**: Odoo verifică numai restanțele.
- **Verificată ca oricare alta**: Odoo verifică limita și restanțele.

Pentru **Comenzi cu o tranzacție de plată** aveți trei valori:

- **Orice tranzacție**: scutește și o tranzacție refuzată sau anulată.
- **O plată care nu a eșuat**: scutesc tranzacțiile autorizate, finalizate sau în așteptare.
- **O plată finalizată care acoperă totalul**: scutesc doar plățile autorizate sau finalizate care acoperă comanda.

Pentru **Clienți fără limită de credit** aveți trei valori:

- **Nimic**: Odoo nu verifică clientul.
- **Doar facturile restante**: Odoo refuză comanda dacă există restanțe.
- **Tot ce e deschis**: Odoo refuză comanda dacă există facturi în ciornă sau neplătite, comenzi nefacturate sau restanțe.

Cu **Calculează creditul din facturi** pornit, notele de credit neachitate scad datoria. Încasările nealocate, soldurile inițiale înregistrate ca note contabile și notele fără factură nu intră în calcul.

Cu opțiunea oprită, datoria este soldul de încasat. Încasările și notele de credit nealocate scad soldul.

Conturile suplimentare contează doar la limită, pentru clienții cu limită. Ele nu contează la restanțe. O creanță mutată pe contul 4118 nu mai apare la restanțe.

Nu treceți conturile 411, 4111 sau 461, deoarece sunt deja în sold. Nu treceți contul 419, deoarece este o datorie a firmei.

Comenzile cu facturare la livrare, încă nelivrate, nu intră la **Include comenzile confirmate nefacturate**. După prima livrare parțială, intră toată partea nefacturată a comenzii.

:::{warning}
Alegeți una dintre variante: contul 418, pentru livrările nefacturate, sau această opțiune, pentru partea nefacturată a comenzilor. Împreună, livrările nefacturate din aceste comenzi se numără de două ori.
:::

## 2. Verificați limita standard Odoo

Limita clientului folosește câmpul standard Odoo. Opțiunea **Limită de credit pentru vânzări** este activă implicit.

- Deschideți **Contabilitate → Configurare → Setări**.
- Verificați că opțiunea **Limită de credit pentru vânzări** este bifată.
- Dacă doriți o limită pentru clienții fără limită proprie, completați **Limită de credit implicită**.

![Setările Contabilitate, cu opțiunea Limită de credit pentru vânzări](../images/credit_10_limita_contabilitate.png)

Cu o limită implicită completată, „limita 0” nu mai înseamnă „fără limită” pentru clienții fără limită proprie.
