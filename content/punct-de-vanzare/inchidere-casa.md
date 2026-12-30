# Închiderea casei și raportul Z

Casierul deschide sesiunea cu numerarul din sertar și o închide cu numerarul numărat. Apoi raportul Z de pe casa de marcat se compară cu vânzările din Odoo.

## Înainte de a începe

- Punctul de vânzare are bonul fiscal configurat (vedeți [Bon fiscal din punctul de vânzare](bon-pos.md)).
- Administratorul a bifat în setări **Autentificare cu angajați** și a trecut casierii în lista **Casier**.
- Opțiunea **Casierii închid casa** este bifată pentru casierii care închid singuri.
- **Fiscalizare AMEF obligatorie** este bifată, iar seria și NUI-ul casei sunt completate.

![Setările de autentificare cu listele de angajați și opțiunea Casierii închid casa](images/z_00_interfata_casierii.png)

![Secțiunea Conformitate fiscală RO cu seria și NUI-ul aparatului fiscal](images/z_00_setari_amef.png)

## 1. Deschideți sesiunea

- Deschideți punctul de vânzare și autentificați-vă cu numele de casier.
- În fereastra **Control deschidere**, numărați sertarul și completați **Numerar deschidere**.
- Apăsați **Deschide casa**.

![Fereastra Control deschidere cu numerarul de deschidere și butonul Deschide casa](images/z_01_deschidere.png)

Cu transportul prin fișier, browserul descarcă un fișier cu numerarul de deschidere pentru casă.

## 2. Închideți sesiunea

- Deschideți meniul punctului de vânzare și apăsați **Închide casa**.

![Meniul punctului de vânzare al casierului, cu opțiunea Închide casa](images/z_02_meniu_casier.png)

- Numărați sertarul și completați **Faptic** la **Numerar**, direct sau cu **Numărare numerar**.
- Verificați **Diferență**, scrieți explicația în **Notă închidere** și anunțați contabilul pentru orice diferență.
- Pentru numerarul introdus sau scos din casă, întocmiți dispoziție de încasare sau de plată.
- Apăsați **Închide casa**.

![Fereastra Închidere casă cu numerarul așteptat, cel numărat și diferența](images/z_03_inchidere.png)

**Sfat:** pentru plafonul de numerar din casierie, vedeți **Plafoane de numerar**.

## 3. Rezolvați blocarea închiderii

Odoo refuză închiderea dacă o comandă are starea **Eroare fiscalizare**, iar eroarea nu este justificată. Mesajul numește comenzile.

![Mesajul care refuză închiderea sesiunii din cauza unei comenzi fără bon fiscal](images/z_04_blocare.png)

- Deschideți comanda, fila **Fiscalizare AMEF**.
- Dacă bonul a ieșit din casă, completați seria și numărul și apăsați **Înregistrează bon fiscal**.
- Dacă bonul nu a ieșit, emiteți-l.
- Dacă aparatul este defect, treceți vânzarea în registrul special și dați chitanță. Abia apoi responsabilul bifează **Eroare justificată** și scrie motivul.
- Închideți din nou sesiunea.

**Atenție:** o comandă cu **Stare fiscalizare** goală nu blochează închiderea. Cu transportul prin fișier, comenzile vândute din punctul de vânzare rămân așa, chiar dacă bonul nu a ieșit. Comparați comenzile zilei cu banda casei înainte de închidere.

## 4. Emiteți raportul Z

- Emiteți raportul Z pe casa de marcat la sfârșitul fiecărei zile de lucru, după procedura aparatului.
- Închideți și sesiunea zilnic, ca să se potrivească cu raportul Z.
- Păstrați raportul Z tipărit cel puțin 5 ani, apoi treceți datele în Odoo (vedeți [Închiderea casei: raportul Z în Odoo](inchidere-casa-raport-z.md)).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Nu vedeți **Închide casa** | Verificați rolul de casier și opțiunea din setări, apoi reîncărcați pagina. |
| Diferența depășește limita permisă | Renumărați; dacă rămâne, închiderea o face un responsabil. |
| Vânzare din magazin fără punct de vânzare | Vedeți [Închiderea casei: vânzările din magazin](inchidere-casa-vanzari-magazin.md). |

## Articole conexe

- [Închiderea casei: raportul Z în Odoo](inchidere-casa-raport-z.md)
- [Închiderea casei: vânzările din magazin](inchidere-casa-vanzari-magazin.md)
- [Retururi în magazin](retururi-pos.md)
- [Monetarul și închiderea zilei](../casierie/05-monetarul-si-inchiderea-zilei.md)
