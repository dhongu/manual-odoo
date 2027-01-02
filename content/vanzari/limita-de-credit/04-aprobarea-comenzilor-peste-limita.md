# Aprobarea comenzilor peste limita de credit

Când Odoo blochează o comandă, vânzătorul cere aprobarea, iar aprobatorul decide.

## Înainte de a începe

- Comanda este blocată. Vedeți articolul [Confirmarea comenzilor peste limita de credit](03-confirmarea-comenzilor-peste-limita.md).
- Aprobatorul are dreptul **Poate aproba comenzi de vânzare peste limita de credit**.

## 1. Cereți aprobarea

**Cine face pasul:** vânzătorul.

- Pe oferta blocată, apăsați **Cere confirmare**.
- În fereastra **Solicitare confirmare**, verificați responsabilul. Odoo propune liderul echipei de vânzări.
- Completați, dacă doriți, sumarul sau nota. Apoi apăsați **Programare**.

![Fereastra Solicitare confirmare, deschisă din oferta blocată](../images/credit_12_solicitare_confirmare.png)

Liderul primește o activitate pe comandă.

Odoo propune primul tip de activitate definit pentru comenzile de vânzare. Dacă nu există, propune **To-Do**. Un tip cu responsabil implicit înlocuiește liderul propus.

Butonul **Cere confirmare** apare doar pe **Ofertă** sau **Ofertă trimisă**. Utilizatorii cu dreptul **Modifică limite de credit** nu îl văd.

## 2. Aprobați depășirea

**Cine face pasul:** aprobatorul.

Aveți două variante:

- Deschideți comanda blocată și apăsați **Confirmă**. Comanda se confirmă fără mesaj.
- Deschideți pagina **Alte informații**, bifați **Permite vânzare peste credit?** și salvați. Apoi vânzătorul poate confirma comanda.

![Comanda confirmată de aprobator](../images/credit_13_confirmare_aprobator.png)

![Pagina Alte informații a ofertei, cu bifa Permite vânzare peste credit](../images/credit_06_sale_order_allow_overcredit.png)

Bifa este vizibilă doar pentru aprobatori. La salvare, Odoo reține valoarea comenzii ca sumă aprobată.

:::{important}
Dacă bifați în timpul creării, înainte de prima salvare, Odoo nu reține o sumă. Aprobarea acoperă atunci orice valoare.
:::

La fel se întâmplă la comenzile noi pe care aprobatorul le importă cu bifa pusă. La duplicare, Odoo nu copiază bifa.

Numai aprobatorul poate pune bifa, inclusiv prin import. Dacă alt utilizator importă o comandă cu bifa pusă, Odoo refuză importul:

**„Doar membrii grupului „Poate aproba comenzi de vânzare peste limita de credit” pot seta „Permite vânzare peste credit?” sau suma aprobată pe o comandă.”**

Excepție: comanda este deja aprobată. Odoo acceptă importul, iar suma aprobată rămâne neschimbată.

## 3. Aprobați din nou dacă oferta crește

Dacă oferta crește peste suma aprobată și toleranță, Odoo scoate bifa. Creșterea poate veni din linii, lista de prețuri, poziția fiscală sau monedă.

Odoo scrie în istoricul comenzii:

**„Bifa „Permite vânzare peste credit?” a fost scoasă. Aprobarea acoperea [suma aprobată], comanda are acum [valoarea nouă].”**

![Istoricul ofertei cu mesajul despre scoaterea aprobării](../images/credit_07_sale_order_approval_dropped.png)

La următoarea confirmare, Odoo blochează comanda. Aprobatorul aprobă din nou suma nouă.

## 4. Comenzile cu plată imediată

O comandă cu termenul **Plată imediată** poate trece fără verificare, după setarea administratorului. De aceea, Odoo protejează termenul după confirmare.

Pe o comandă confirmată, numai aprobatorul poate schimba termenul imediat în alt termen. Ceilalți utilizatori primesc fereastra **Eroare acces**:

**„Doar membrii grupului „Poate aproba comenzi de vânzare peste limita de credit” pot schimba termenul de plată al unei comenzi confirmate din imediat în altul: comanda a fost confirmată fără verificarea creditului.”**

![Mesajul Eroare acces la schimbarea termenului de plată imediat pe o comandă confirmată](../images/credit_08_immediate_term_change_blocked.png)

Odoo recunoaște termenul imediat standard, chiar dacă l-ați redenumit.

Celelalte schimbări de termen sunt permise. Protecția nu se aplică dacă setarea este **Verificată ca oricare alta**.

## Cazuri speciale

| Situație | Ce verificați sau ce faceți |
|---|---|
| Comanda este blocată, deși limita nu e depășită. | Clientul are facturi restante. Înregistrați încasările lipsă sau cereți aprobarea. |
| Clientul a plătit, dar comanda este blocată. | Înregistrați încasarea. Verificați dacă diferența rămasă depășește toleranța. |
| Limita pusă pe o adresă de livrare nu are efect. | Setați limita pe firmă. |
| Nu apare butonul **Cere confirmare**. | Comanda nu este blocată sau nu mai este ofertă, sau aveți dreptul **Modifică limite de credit**. |
| Bifa **Permite vânzare peste credit?** nu apare pe comandă. | Nu aveți dreptul de aprobare. Folosiți **Cere confirmare**. |
| Comanda trece fără verificare. | Verificați bifa echipei, excepția clientului sau a comenzii, termenul de plată și tranzacția de plată. |
| Un client cu limita 0 trece fără verificare. | Verificați setarea **Clienți fără limită de credit**. |
| „Nu se poate confirma comanda. Clientul are comenzi confirmate nefacturate: …” | Facturați livrările efectuate și încasați facturile, sau cereți aprobarea. |
| „Nu se poate confirma comanda. Clientul are facturi ciorne sau neplătite: …” | Confirmați ciornele corecte, ștergeți-le pe cele greșite și încasați facturile, sau cereți aprobarea. |
