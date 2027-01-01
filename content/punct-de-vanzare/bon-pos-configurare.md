# Bon fiscal din punctul de vânzare: configurare

Casa de marcat se leagă de punctul de vânzare o singură dată. Configurarea este treaba administratorului, împreună cu service-ul casei.

## Înainte de a începe

- Aflați modelul casei de marcat și programul cu care primește bonurile.
- Cereți service-ului tipurile de plată și cotele de TVA programate pe aparat.
- Aflați seria fiscală și numărul unic de identificare (NUI) al aparatului.

## 1. Configurați casa de marcat

- Deschideți **Punct de vânzare → Configurare → Setări** și alegeți punctul de vânzare.
- În secțiunea **Casa de marcat**, alegeți **Driver** ① și **Transport ECR** ②.
- Completați **Prefix fișier** ③ și **Extensie fișier** ④, după programul casei.

![Secțiunea Casa de marcat din setări, cu driverul, transportul și numele fișierului](images/bon_00_casa_de_marcat.png)

La transportul **Fișier (descărcare .prn/.inp)**, browserul descarcă fișierul bonului, iar programul casei îl preia. Casa nu trimite răspuns în Odoo. Pentru alt transport, întrebați consultantul.

## 2. Alegeți ce se trimite și ce se tipărește

- Bifați **Intrare/Ieșire numerar la ECR** ⑤ pentru a trimite la casă numerarul de deschidere și mișcările de numerar.
- Bifați **Forțează total = Preț \* Cantitate** ⑥ dacă totalul din Odoo diferă de cel de pe casă cu câțiva bani.
- Bifați **Tipărește numărul comenzii ca cod de bare** ⑦ pentru a regăsi comanda prin scanare.
- Bifați **Tipărește codul intern al produsului** ⑧ dacă depozitul eliberează marfa după cod.

## 3. Porniți evidența fiscală

- În secțiunea **Conformitate fiscală RO (AMEF)**, bifați **Fiscalizare AMEF obligatorie** ①.
- Completați **Serie aparat fiscal (AMEF)** ② și **NUI aparat fiscal (AMEF)** ③.
- Apăsați **Salvează**.

![Secțiunea Conformitate fiscală RO cu bifa de obligativitate, seria și NUI-ul aparatului](images/z_00_setari_amef.png)

Cu această bifă, casa nu se închide dacă o comandă are o eroare de fiscalizare nerezolvată.

## 4. Legați cotele de TVA de casa de marcat

- Deschideți **Contabilitate → Configurare → Taxe** și fiecare taxă de vânzare folosită la casă.
- Completați **Cod ECR** cu poziția cotei programate pe aparat, nu cu litera de pe bon.
- Folosiți o poziție separată pentru garanția SGR și alta pentru taxarea inversă.

**Atenție:** aceeași poziție poate avea altă literă pe alt model de casă. Verificați raportul de programare al fiecărui aparat.

## 5. Completați codul pe metodele de plată

- Deschideți **Punct de vânzare → Configurare → Metode de plată** și fiecare metodă.
- Completați **Cod ECR** și verificați **Tip de plată AMEF**.

Un cod greșit strică defalcarea pe plăți din raportul Z. Pașii sunt în [Configurarea punctului de vânzare și a metodelor de plată](configurare-pos.md).

## 6. Verificați cu un bon

- Închideți și redeschideți casa, ca setările noi să ajungă la ea.
- Faceți prima vânzare reală împreună cu service-ul.
- Verificați pe bon denumirea, cota de TVA, totalul și tipul plății.
- La sfârșitul zilei, comparați raportul Z cu vânzările din Odoo.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Bonul iese pe altă cotă de TVA | Verificați **Cod ECR** pe taxă și programarea casei. |
| Denumirile lungi nu încap pe bon | Bifați **Trunchiere nume lung produse** și stabiliți lungimea. |
| Codul fiscal al clientului trebuie să apară pe bon | Bifați **Tipărește codul fiscal al clientului pe bon**. Opțiunea lucrează pentru bonurile fără factură. |
| Magazinul are două case de marcat | Configurați separat fiecare punct de vânzare, cu seria și NUI-ul aparatului lui. |

## Articole conexe

- [Configurarea punctului de vânzare și a metodelor de plată](configurare-pos.md)
- [Bon fiscal din punctul de vânzare](bon-pos.md)
- [Închiderea casei și raportul Z](inchidere-casa.md)

**Proces:** PS003
