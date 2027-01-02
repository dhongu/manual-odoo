# Depunerea și plata declarației 112

După validare, generați fișierul, depuneți declarația la ANAF și pregătiți plățile. Odoo nu depune singur declarația.

## Înainte de a începe

- Declarația este verificată și validată. Vedeți [Declarația 112](declaratia-112.md).
- Aveți un certificat digital calificat.

## 1. Generați fișierul

- Apăsați **Generează XML**.
- Verificați **Nume fișier XML**.
- Apăsați **Descarcă XML**.

:::{warning}
După **Descarcă XML**, declarația nu se mai poate modifica. Dacă depuneți PDF-ul, apăsați **Descarcă XML** numai după ce ANAF a acceptat declarația.
:::

Pentru formularul PDF al ANAF, apăsați **Descarcă PDF (Soft A)**. Butonul apare pentru declarațiile din 2026 și din anii următori.

![Declarația validată, cu butoanele de generare și descărcare și numele fișierului încadrate](images/d112_08_validata.png)

Declarația trece în starea **Exportat**. Această stare arată că fișierul este descărcat, nu că ANAF a primit declarația.

![Declarația în starea Exportat](images/d112_09_exportata.png)

## 2. Depuneți declarația la ANAF

- Deschideți PDF-ul în Adobe Reader.
- Apăsați **1.ACTUALIZEAZA ANGAJATOR**, apoi **2.VALIDARE**.
- Dacă validarea are erori, corectați datele în Odoo și descărcați din nou PDF-ul.
- Comparați angajații și totalul de plată cu declarația din Odoo.
- Semnați formularul cu certificatul calificat și depuneți-l pe portalul ANAF.
- Descărcați recipisa și verificați că nu are erori. O declarație cu erori fatale nu este preluată.

Odoo nu primește recipisa, deci puteți atașa fișierul la declarație.

## 3. Pregătiți plățile

Înainte de prima plată, completați în setările ANAF **D112 — Cont Trezorerie** și **D112 — Cont CAM Trezorerie**. Completați și conturile **D112** pentru CAS, CASS, contribuția pentru muncă și impozit.

- Pe declarația inițială, apăsați **Pregătește plăți**.
- Deschideți **Plăți** și verificați suma, contul și data fiecărei plăți.
- Confirmați plățile.

Odoo creează câte o plată în ciornă pentru fiecare obligație. Banca primește ordinul de plată separat.

Termenul de plată din decembrie este 21 decembrie sau ultima zi lucrătoare dinainte.

## Cazuri speciale

| Mesaj sau situație | Ce faceți |
|---|---|
| XML-ul generat nu este valid conform schemei ANAF | Citiți rândul de sub mesaj. Acesta numește câmpul cu problemă. |
| Mesajul numește atributul `D_23` | Completați codul de diagnostic, ca mai jos. |
| Compania '…' nu are … | Completați în setări sau pe firmă data numită în mesaj. |
| Setați contul Trezoreriei… | Completați contul în setările ANAF. |
| Declarația exportată nu poate fi resetată. Creați o rectificativă. | Cereți ajutorul contabilului. Rectificativa din Odoo nu este încă descrisă în manual. |

### Completați codul de diagnostic în declarație

Folosiți acești pași dacă fluturașul este validat și certificatul nu are cod.

- Deschideți pagina **Concedii medicale**.
- Din butonul de coloane, afișați **Cod diagnostic (D_23)**.
- Completați codul de pe certificat, salvați și apăsați din nou **Generează XML**.
