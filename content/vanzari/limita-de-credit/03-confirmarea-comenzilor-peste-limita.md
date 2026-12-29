# Confirmarea comenzilor peste limita de credit

Vânzătorul confirmă oferta. Dacă Odoo blochează comanda, aprobatorul decide dacă o permite.

## Înainte de a începe

- Administratorul a configurat verificarea. Vedeți articolul [Control limită de credit pentru parteneri](01-control-limita-de-credit.md).
- Clientul are o limită de credit sau facturi care intră în verificare.

## 1. Creați oferta

**Cine face pasul:** vânzătorul.

- Deschideți **Vânzări → Comenzi → Oferte** și apăsați **Nou(ă)**.
- Selectați clientul.
- Verificați **Termene plată**. Termenul vine de pe fișa clientului și influențează verificarea.
- Adăugați produsele și salvați oferta.

Dacă **Termene plată** este gol, textul gri este doar o sugestie. Odoo verifică normal comanda.

## 2. Urmăriți avertismentele

Înainte de confirmare, pe ofertă pot apărea avertismente. Avertismentele sunt orientative.

| Avertisment | Ce înseamnă |
|---|---|
| „[client] a atins limita de credit de: [suma]” | Avertismentul standard Odoo. Include comenzile confirmate nefacturate și nu ține cont de toleranță. |
| „Există facturi restante: [documente]” | Clientul are sume scadente peste zilele de grație. Apare doar dacă avertismentul standard lipsește. |
| „Exista un sold de [suma] la acest client. Cea mai veche factura este din [data]” | Clientul are un sold, iar soldul și comanda depășesc limita. |

Soldul afișat este cu TVA și include facturile de avans neîncasate. Un client fără sold nu primește avertismentul „Exista un sold de”, chiar dacă oferta singură depășește limita.

![Oferta, cu avertismentul despre soldul clientului](../images/credit_11_avertisment_sold.png)

Acest avertisment nu ține cont de toleranță, de conturile suplimentare sau de calculul din facturi. Semnul sigur că oferta este blocată este butonul **Cere confirmare**, pentru utilizatorii fără dreptul **Modifică limite de credit**.

Avertismentele folosesc datele **firmei**, și pentru comenzile făcute pe un contact al firmei. Verificarea completă are loc doar la **Confirmă**.

## 3. Confirmați comanda

- Apăsați **Confirmă**.

Dacă verificarea trece, oferta devine **Comandă de vânzare**. Dacă nu trece, Odoo afișează fereastra **Operație invalidă** și nu începe livrarea.

Dacă datoria și comanda depășesc limita cu mai mult decât toleranța, mesajul este:

**„Limita credit atinsă. De încasat: [datorie] Comanda curentă: [valoare] Limita credit: [limita]”**

![Mesajul Limita credit atinsă la confirmarea unei oferte, sub avertismentul standard Odoo](../images/credit_04_sale_order_blocked.png)

**Exemplu:** limita este 500 lei, datoria este 320 lei și toleranța este 1.

- O comandă de 181 lei se confirmă, deoarece depășirea este de 1 leu.
- O comandă de 181,50 lei este blocată, deoarece depășirea este de 1,50 lei.

Dacă clientul are facturi restante, comanda este blocată și sub limită:

**„Există facturi restante: [documente]”**

![Mesajul Există facturi restante la confirmarea unei oferte](../images/credit_05_sale_order_overdue_blocked.png)

Odoo calculează restanța pe fiecare scadență, deci o rată întârziată blochează comanda. Lista poate conține și solduri inițiale sau note contabile.

Încasările și notele de credit nealocate scad restanța. Dacă diferența este cel mult egală cu toleranța, comanda trece.

Dacă comanda este blocată, continuați cu articolul [Aprobarea comenzilor peste limita de credit](04-aprobarea-comenzilor-peste-limita.md).
