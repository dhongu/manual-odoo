# Aprobarea comenzilor peste limita de credit

Când Odoo blochează o comandă, vânzătorul cere aprobarea, iar aprobatorul decide.

## Înainte de a începe

- Comanda este blocată, după [Confirmarea comenzilor peste limită](03-confirmarea-comenzilor-peste-limita.md).
- Aprobatorul are dreptul **Poate aproba comenzi de vânzare peste limita de credit**.

## 1. Cereți aprobarea

- Pe oferta blocată, apăsați **Cere confirmare**.
- Verificați responsabilul. Odoo propune liderul echipei.
- Completați, dacă doriți, nota și apăsați **Programare**.

![Fereastra Solicitare confirmare, cu tipul De făcut și butonul Programare încadrat](../images/cr04_01_cerere.png)

Odoo propune primul tip de activitate definit pentru comenzi, de obicei **De făcut**. Liderul primește activitatea pe comandă.

![Activitatea planificată pentru aprobator, pe comandă](../images/cr04_02_activitate.png)

Butonul **Cere confirmare** apare numai pe **Ofertă** sau **Ofertă trimisă**. Utilizatorii cu dreptul **Modifică limite de credit** nu îl văd.

## 2. Aprobați depășirea

Aveți două variante:

- deschideți comanda blocată și apăsați **Confirmă**;
- deschideți pagina **Alte informații**, bifați **Permite vânzare peste credit?** și salvați. Apoi vânzătorul poate confirma comanda.

![Pagina Alte informații, cu bifa Permite vânzare peste credit și butonul Confirmă încadrate](../images/cr04_03_bifa.png)

Bifa este vizibilă doar aprobatorilor. La salvare, Odoo reține valoarea comenzii ca sumă aprobată.

:::{important}
Bifați după ce salvați comanda. Dacă bifați înainte de prima salvare, Odoo nu reține suma, iar aprobarea acoperă orice valoare.
:::

## 3. Aprobați din nou dacă oferta crește

Dacă oferta crește peste suma aprobată și toleranță, Odoo scoate bifa și notează asta în istoric. Aprobatorul aprobă din nou suma nouă.

## 4. Permiteți o excepție temporară pe client

- Pe fișa firmei, bifați **Permite vânzare peste credit?** în **Informație fiscală**.
- Bifați **Resetare automată** și verificați **Permite vânzare peste credit până la**.

Odoo verifică din oră în oră și scoate excepția după termen. Fără **Resetare automată**, excepția este permanentă.

## Cazuri speciale

| Situație | Ce verificați sau ce faceți |
|---|---|
| Comanda este blocată, deși limita nu e depășită. | Clientul are facturi restante. Înregistrați încasările sau cereți aprobarea. |
| Clientul a plătit, dar comanda este blocată. | Înregistrați încasarea și verificați diferența rămasă. |
| Limita pusă pe o adresă de livrare nu are efect. | Setați limita pe firmă. |
| Nu apare **Cere confirmare**. | Comanda nu este blocată, nu mai este ofertă sau aveți dreptul **Modifică limite de credit**. |
| Comanda trece fără verificare. | Verificați bifa echipei, excepțiile, termenul de plată și tranzacția de plată. |
| Un client cu limita 0 trece fără verificare. | Verificați setarea **Clienți fără limită de credit**. |
