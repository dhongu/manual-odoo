# Produs de tip set

Un set (kit) este un produs cu o listă de materiale de tip **Set**. Vindeți setul pe o singură linie, iar Odoo afișează componentele pe livrare. Setul nu se fabrică.

Pașii de vânzare sunt în articolul [Configurare produs de tip set](../inventar/configurare-produs-de-tip-set.md), din capitolul Inventar. Aici găsiți pașii din Producție și controlul seturilor la livrare.

## Înainte de a începe

- Aplicațiile **Producție**, **Inventar** și **Vânzări** sunt instalate.
- Componentele există ca produse și au stocul urmărit.

## 1. Creați produsul set

- Deschideți **Producție → Produse → Produse** și apăsați **Nou(ă)**.
- Completați numele și selectați **Tip produs** → **Bunuri**.
- Completați **Politică de facturare** și **Categorie produs**. Pentru urmărirea stocului, urmați articolul din Inventar.
- Salvați.

## 2. Creați lista de materiale de tip set

- Deschideți **Producție → Produse → Liste de materiale** și apăsați **Nou(ă)**. Puteți apăsa și butonul **Listă de materiale** de pe produs.
- La **Produs**, selectați setul.
- La **Tip LdM**, selectați **Set**.
- În pagina **Componente**, apăsați **Adăugă o linie** pentru fiecare componentă.
- Completați **Integrant** și **Cantitate** pentru un set.

Dacă livrarea trebuie să conțină numai seturi complete, bifați **Restricționează livrarea incompletă**. Opțiunea apare numai dacă funcția este instalată la dumneavoastră.

![Lista de materiale de tip Set, cu opțiunea Restricționează livrarea incompletă bifată](images/set_01_lista_materiale.png)

- Salvați.

## 3. Vindeți setul

- Creați comanda de vânzare cu setul și apăsați **Confirmă**.
- Apăsați butonul **Livrare**.

![Comanda de vânzare cu o linie pentru set și butonul Livrare](images/set_02_comanda.png)

Puteți confirma comanda chiar dacă nu aveți stoc pentru toate componentele. Livrarea rezervă doar ce există în stoc.

## 4. Livrați numai seturi complete

În exemplu, comanda are 2 seturi, deci 8 picioare. În depozit s-au pregătit 6.

- În coloana **Cantitate**, introduceți cantitățile pregătite.
- Apăsați **Validează**.

![Livrarea cu 6 picioare din 8 și butonul Validează](images/set_03_livrare.png)

Dacă restricția este bifată și cantitățile nu respectă proporția din listă, Odoo blochează validarea. Mesajul numește produsul, transferul și setul.

![Mesajul Operație invalidă pentru un set incomplet](images/set_04_mesaj.png)

- Apăsați **Închide**.
- Completați cantitățile pentru un singur set: 1 blat, 4 picioare și 1 set de montaj.
- Apăsați **Validează**, apoi **Creați restanță**.

![Fereastra Creați restanță, cu butonul Creați restanță](images/set_05_restanta.png)

Odoo livrează un set complet și păstrează al doilea set pe restanță. Pe comandă, coloana **Livrat** arată 1.

La validare, Odoo generează note contabile pentru componente, nu pentru set. În exemplu, fiecare componentă are categoria **Mărfuri**, iar nota este 607 = 371, la cost. Dacă o componentă este produs finit sau materie primă, nota este alta. Stabiliți conturile categoriilor cu contabilul. Venitul se înregistrează la facturare, pe set.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Folosiți setul ca integrant într-o listă de fabricație. | Comanda de producție afișează componentele setului, nu setul. |
| Aveți retur de la client pentru un set cu restricție. | Returnați componentele în aceeași proporție. |
| Setul nu are restricție. | Odoo validează și o livrare cu componente incomplete. |

**Proces:** PD015
