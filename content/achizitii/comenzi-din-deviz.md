# Comenzi către furnizori din deviz

La lucrările pe bază de deviz, componentele se cumpără de la mai mulți furnizori, iar cantitățile finale se știu abia după măsurători. Odoo creează cererile de ofertă din devizul acceptat, iar dumneavoastră le confirmați când aveți măsurile exacte.

Articolul folosește un exemplu cu o lucrare de tâmplărie: profile de la un furnizor, geamuri de la altul și uși de la al treilea.

## Înainte de a începe

- Ruta **Reaprovizionare la comandă (MTO)** este activă. Vedeți [Aprovizionare la comandă (MTO)](aprovizionare-la-comanda-mto.md).
- Fiecare componentă cumpărată separat este un produs, cu bifa **Achiziții** și cu ruta MTO.
- Devizul este introdus ca ofertă de vânzare, cu câte o linie pentru fiecare componentă.

## 1. Stabiliți furnizorul fiecărei componente

Odoo împarte cererile după furnizorul de pe fișa produsului, unde se află și prețul de achiziție. Dacă o componentă vine de la alt furnizor decât restul lucrării, ea trebuie să fie un produs separat.

- Deschideți fișa produsului, pagina **Achiziții**.
- Adăugați furnizorul, prețul și termenul de livrare ①.

![Fișa produsului Geam ușă glisantă, cu furnizorul lui](images/dvz_01_furnizor.png)

În exemplu, geamul ușii glisante se cumpără de la furnizorul ușii, nu de la cel al geamurilor obișnuite. De aceea are un produs și un furnizor propriu.

## 2. Confirmați devizul

- Verificați liniile ofertei împreună cu clientul, apoi apăsați **Confirmă**.

![Devizul cu patru componente, înainte de confirmare](images/dvz_02_oferta.png)

Odoo creează câte o cerere de ofertă pentru fiecare furnizor și grupează în ea toate componentele lui.

- Apăsați butonul inteligent **Achiziții** pentru a vedea cererile.

![Cele trei cereri de ofertă create din deviz, câte una pentru fiecare furnizor](images/dvz_03_cereri.png)

## 3. Comandați componentele sigure

Unele componente nu depind de măsurători, deci le puteți comanda imediat.

- Deschideți cererea furnizorului și verificați cantitățile, prețurile și data de sosire.
- Apăsați **Trimiteți CdO** dacă așteptați o confirmare de preț, apoi apăsați **Confirmă comanda**.

## 4. Păstrați în ciornă ce depinde de măsurători

Cererea pentru geamuri rămâne în starea **CdO** până când echipa măsoară pe șantier. Cât timp este în această stare, puteți schimba orice linie.

![Cererea pentru geamuri, păstrată în ciornă cu cantitățile din deviz](images/dvz_04_sticla.png)

:::{important}
Dacă furnizorul are deja o cerere în ciornă, Odoo poate adăuga în ea și componentele altei comenzi de vânzare. Verificați butonul **Vânzare** de pe cerere înainte de a o confirma.
:::

## 5. Corectați cererea după măsurători

- Deschideți cererea și actualizați **Cantitate** ① pe liniile care s-au schimbat.
- Dacă dimensiunile diferă, treceți-le în descrierea liniei, ca furnizorul să le vadă pe comandă.
- Apăsați **Confirmă comanda** ②.

![Cererea pentru geamuri, cu cantitatea corectată de la 6 la 7 bucăți](images/dvz_05_final.png)

Modificarea cererii nu schimbă comanda de vânzare. Dacă clientul plătește diferența, actualizați și comanda lui.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| O componentă nu apare pe nicio cerere. | Verificați pe fișa produsului ruta MTO, bifa **Achiziții** și furnizorul. |
| La confirmarea devizului apare mesajul „Nu a fost găsită nicio regulă care să se reumple”. | O componentă nu are furnizor. Vedeți [Produse fără furnizor](produse-fara-furnizor.md). |
| Componenta s-a comandat de la furnizorul greșit. | Cât timp cererea este în ciornă, ștergeți linia și adăugați produsul pe cererea furnizorului corect. Corectați și fișa produsului. |
| Același geam se cumpără de la furnizori diferiți, după tipul de tâmplărie. | Creați câte un produs pentru fiecare caz, fiecare cu furnizorul lui. |
| Clientul renunță la o componentă după confirmare. | Modificați comanda de vânzare și cererea de ofertă. Odoo nu reduce singur o comandă deja trimisă furnizorului. |

## Articole conexe

- [Aprovizionare la comandă (MTO)](aprovizionare-la-comanda-mto.md)
- [Cerere de ofertă comparativă](cerere-de-oferta-comparativa-oferte-alternative.md)

**Procese:** AC011, AC012
