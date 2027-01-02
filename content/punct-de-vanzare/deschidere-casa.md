# Deschiderea casei și mișcările de numerar

La începutul zilei, casierul numără sertarul și deschide casa cu suma găsită. Banii puși sau scoși din sertar în timpul zilei se înregistrează tot la casă, astfel încât numerarul să poată fi verificat la închidere.

## Înainte de a începe

- Punctul de vânzare este configurat (vedeți [Configurarea punctului de vânzare și a metodelor de plată](configurare-pos.md)).
- Casa din ziua precedentă este închisă, deoarece suma ei finală este propusă la deschidere.
- Casa de marcat și programul ei de pe calculator sunt pornite.

## 1. Autentificați-vă

- În **Punct de vânzare → Tablou de bord**, căutați cardul casei dumneavoastră și apăsați pe butonul lui de deschidere.
- Pe ecranul de întâmpinare, apăsați **Deschide casa**.
- Introduceți codul PIN ① pe care l-ați primit de la responsabil.

![Ecranul de autentificare cu câmpul pentru codul PIN](images/de_01_pin.png)

Numele casierului autentificat rămâne pe fiecare comandă. La schimbul de tură, apăsați pe lacătul din partea de sus, pentru ca următorul casier să intre cu PIN-ul lui.

## 2. Deschideți casa

- Numărați banii din sertar înainte de a completa suma în Odoo.
- Completați **Numerar deschidere** ① cu suma numărată. Butonul alăturat ② vă ajută să o calculați din bancnote și monede.
- Dacă suma diferă de cea propusă de Odoo, scrieți motivul la **Note deschidere** ③.
- Apăsați **Deschide casa** ④ pentru a începe vânzarea.

![Fereastra Control deschidere cu suma din sertar, nota și butonul Deschide casa](images/de_02_deschidere.png)

Odoo propune soldul rămas în casă după ultima închidere, deci o diferență arată că banii s-au mișcat între timp. Diferența se înregistrează imediat în contabilitate, ca plus sau ca lipsă de casă. De aceea, numărați banii cu grijă și anunțați contabilul.

:::{important}
Nu treceți aici banii aduși pentru rest sau duși la bancă. Deschideți casa cu suma propusă, apoi înregistrați mișcarea prin **Scoate / Pune bani**. Altfel, suma apare în contabilitate ca venit sau ca pierdere.
:::

Dacă mișcările de numerar se trimit la casa de marcat, browserul descarcă și un fișier pentru ea.

## 3. Înregistrați banii puși sau scoși

Folosiți acest pas când predați bani, completați sertarul sau faceți o plată mică din casă.

- Apăsați **☰** în partea de sus a ecranului, apoi **Scoate / Pune bani** ①.

![Meniul casei cu opțiunea Scoate / Pune bani](images/de_04_meniu.png)

- Alegeți **Depune** dacă puneți bani în sertar sau **Retrage** dacă scoateți ①.
- Introduceți suma ② și scrieți un motiv clar ③, după care contabilul să recunoască operațiunea.
- Apăsați **Confirmă** ④ pentru a înregistra mișcarea.

![Fereastra de numerar cu opțiunea Retrage, suma de 50 de lei și motivul](images/de_05_scoate.png)

Suma intră în calculul numerarului așteptat la închidere. Dacă opțiunea este pornită în setări, Odoo o trimite și la casa de marcat.

:::{important}
Nu încasați vânzări prin această fereastră, deoarece o vânzare fără comandă nu are bon fiscal.
:::

## 4. Întocmiți documentul

Înregistrarea din Odoo nu înlocuiește documentul de casă, care se întocmește separat pentru fiecare mișcare.

- Pentru banii puși în casă, întocmiți dispoziție de încasare, iar pentru banii scoși, dispoziție de plată.
- Cereți semnătura persoanei care primește sau predă banii.
- Predați documentele la contabilitate, împreună cu raportul Z al zilei.

Dacă restituiți sau încasați bani de la un client, folosiți butoanele **Dispoziție plată** și **Dispoziție de încasare** de pe ecranul de plată. Ele cer un client pe comandă, pentru ca suma să fie înregistrată pe numele lui.

Pentru dispozițiile făcute din registrul de casă, vedeți [Registrul de casă](../casierie/01-registrul-de-casa.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Deschideți casa pentru prima dată | Lăsați suma propusă, apoi puneți banii pentru rest cu **Depune** și scrieți motivul. |
| Ați greșit suma unei mișcări | Înregistrați mișcarea inversă, scrieți la motiv că este o corectură și anunțați contabilul. |
| Casa arată deschisă din ziua precedentă | Închideți întâi casa veche, cu numerarul numărat (vedeți [Închiderea casei și raportul Z](inchidere-casa.md)). |
| Ați uitat codul PIN | Cereți responsabilului să îl verifice sau să îl schimbe pe fișa angajatului. |
| Contabilul vede mișcarea pe un cont provizoriu | Contabilul trece suma pe contul potrivit, pe baza dispoziției primite. |
| Banii scoși merg la bancă | Întocmiți dispoziția și anunțați contabilul, ca depunerea să fie legată de extrasul bancar. |

## Articole conexe

- [Bon fiscal din punctul de vânzare](bon-pos.md)
- [Închiderea casei și raportul Z](inchidere-casa.md)
- [Registrul de casă](../casierie/01-registrul-de-casa.md)

**Procese:** PS005, PS009
