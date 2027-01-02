# Generare AWB curieri: configurare

Administratorul configurează o singură dată metoda de livrare a fiecărui curier. Fluxul zilnic este descris în [Generare AWB curieri](generare-awb-curieri.md).

## Înainte de a începe

Aveți nevoie de:

- contractul și datele de acces primite de la curier;
- modulul curierului instalat;
- drepturi de administrator în Odoo și în **Inventar**.

## 1. Configurați metoda de livrare

- Deschideți **Inventar → Configurare → Livrare → Metode de livrare**.
- Creați metoda sau deschideți-o pe cea existentă.
- Selectați **Furnizor** și **Livrare produs**.

![Metoda de livrare DPD, cu furnizorul, produsul de transport, nivelul de integrare și butonul Inițializare](images/aw_01_metoda.png)
- Completați datele de acces și apăsați **Inițializare**.
- Apăsați **Preia localitățile** și **Preia locațiile de ridicare**, dacă butoanele se aplică la curierul dumneavoastră.

Parola salvată nu mai este afișată. Lăsați câmpul gol pentru a o păstra.

## 2. Alegeți când se generează AWB-ul

La **Nivel de integrare**, selectați una dintre valori:

- **Obține preț și creează livrare**: Odoo generează AWB-ul la validarea livrării;
- **Obține preț**: Odoo nu generează AWB la validare.

Generarea la validare cere și bifa **Generează etichete de expediere** pe tipul de operație al livrărilor. Bifa este pusă implicit.

## 3. Verificați mediul și coletele

- Butonul **Mediu** din partea de sus arată **Test**. Comutați pe producție numai după probe.
- În pagina **Colete**, verificați greutatea implicită și limitele coletului.

## Diferențe între curieri

Tabelul cuprinde curierii folosiți în România. Pentru curieri din alte țări există module separate.

„Preț curier” înseamnă că Odoo cere tariful de la curier. Un preț fix setat pe metodă îl poate înlocui.

| Curier | Preț pe ofertă | Anulare din Odoo | Etichetă | De știut |
|---|---|---|---|---|
| CautCurier | preț curier | da | PDF | fără livrare în locker |
| Courier Manager, Curiera, Nemo Express | preț curier | da | PDF sau ZPL; A4, A6 sau 4 x A6 | - |
| DPD | preț curier | da | PDF sau ZPL; A4, A6 sau 4 x A6 | - |
| Dragon Star | preț curier | cu condiții | PDF sau ZPL; A4 sau A6 | anulare în 30 de minute și înainte de borderou |
| FAN Courier | preț curier | da | PDF, HTML, ePOD sau ZPL; A4, A5 sau A6 | livrare în FANbox |
| GLS | preț fix sau grila de prețuri | da | PDF sau ZPL; mai multe formate | livrare în locker; valoare asigurată doar la un colet |
| Cargus | preț curier | da | PDF, ZPL sau HTML; A4 sau 10 x 14 | livrare în punct de ridicare |
| Innoship | preț curier | da | PDF, ZPL sau HTML; A4 sau A6 | un cont pentru mai mulți curieri; livrare în locker |
| Postis | preț curier | da | PDF | un cont pentru mai mulți curieri; locker cu modul separat |
| PTT Express (Memex) | preț curier | da, dacă serviciul permite | PDF | dacă asigurați coletul, Odoo ridică asigurarea cel puțin la valoarea rambursului |
| Sameday | preț curier | da | PDF sau HTML; A4 sau A6 | livrare în easybox și în Sameday Point |
| Packeta | numai preț fix | da | PDF, PNG sau ZPL | un singur colet; livrare în punct de ridicare |
| Poșta Română | numai preț fix | da | PDF | un singur colet |
| TNT | preț curier | nu | PDF, HTML sau ZPL | ștergeți AWB-ul din Odoo și anulați la TNT |
| Relay (etichetă din alt sistem) | numai preț fix | nu | fișierul atașat de dumneavoastră | nu generează AWB la curier |

Observații:

- La TNT, acțiunea **TNT: Elimină AWB (doar din Odoo)** este în meniul de acțiuni al livrării.
- La Relay, atașați eticheta și completați **Referință de urmărire** în fereastra de transport.
- La curierii care permit mai multe colete, completați **Număr de colete**.

## Curierii pe Odoo Online

FAN Courier și Sameday au variante pentru Odoo Online. Comanda nu primește preț de la curier, deci folosiți un preț fix sau reguli de preț.

- În serviciul curierului, apăsați **Cont curier** și trimiteți datele contului.
- Pe metoda de livrare, selectați **Serviciu de curierat Terrabit**.
- Pe livrare, în pagina **Informații suplimentare**, completați **Colete**, **Ramburs** și **Valoare declarată**.
- Apăsați **AWB**, apoi **Tipărește eticheta AWB** pentru o etichetă nouă.
- Pentru anulare, apăsați **Anulează AWB**.

:::{warning}
Pe Odoo Online, rambursul nu se completează singur. Completați **Ramburs** înainte de **AWB**.
:::

Varianta Sameday nu livrează în locker.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| **Inițializare** nu reușește. | Introduceți din nou parola și salvați. Apoi verificați datele la curier. |
| La PTT Express, Odoo refuză anularea. | Anulați expedierea în WebTrucker, aplicația curierului. |
| Ați copiat baza pentru teste. | Introduceți din nou parolele curierilor. |
| Curierul refuză localitatea. | Apăsați **Preia localitățile** și verificați adresa clientului. |

**Proces:** VZ008
