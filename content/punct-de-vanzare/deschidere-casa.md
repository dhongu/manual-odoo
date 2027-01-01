# Deschiderea casei și mișcările de numerar

La începutul zilei, casierul numără sertarul și deschide casa. Banii puși sau scoși din sertar în timpul zilei se înregistrează tot la casă.

## Înainte de a începe

- Punctul de vânzare este configurat (vedeți [Configurarea punctului de vânzare și a metodelor de plată](configurare-pos.md)).
- Casa din ziua precedentă este închisă.
- Casa de marcat și programul ei sunt pornite.

## 1. Autentificați-vă

- În **Punct de vânzare → Tablou de bord**, apăsați pe butonul de deschidere a casei dumneavoastră.
- Introduceți codul PIN ①.

![Ecranul de autentificare cu câmpul pentru codul PIN](images/de_01_pin.png)

Numele casierului rămâne pe fiecare comandă. La schimbul de tură, apăsați pe lacătul din partea de sus, ca următorul casier să intre cu PIN-ul lui.

## 2. Deschideți casa

- Numărați banii din sertar.
- Completați **Numerar deschidere** ①. Butonul alăturat ② calculează suma din bancnote și monede.
- Dacă suma diferă de cea propusă, scrieți motivul la **Note deschidere** ③.
- Apăsați **Deschide casa** ④.

![Fereastra Control deschidere cu suma din sertar, nota și butonul Deschide casa](images/de_02_deschidere.png)

Odoo propune suma numărată la ultima închidere. Dacă mișcările de numerar se trimit la casa de marcat, browserul descarcă și un fișier pentru ea.

## 3. Înregistrați banii puși sau scoși

Folosiți acest pas pentru predarea banilor, completarea sertarului sau o plată mică făcută din casă.

- Apăsați **☰**, apoi **Scoate / Pune bani** ①.

![Meniul casei cu opțiunea Scoate / Pune bani](images/de_04_meniu.png)

- Alegeți **Depune** sau **Retrage** ①.
- Introduceți suma ② și scrieți motivul ③.
- Apăsați **Confirmă** ④.

![Fereastra de numerar cu opțiunea Retrage, suma de 50 de lei și motivul](images/de_05_scoate.png)

Suma intră în calculul numerarului așteptat la închidere. Dacă opțiunea este pornită, Odoo o trimite și la casa de marcat.

**Atenție:** nu încasați vânzări prin această fereastră. O vânzare fără comandă nu are bon fiscal.

## 4. Întocmiți documentul

- Pentru banii puși în casă, întocmiți dispoziție de încasare. Pentru banii scoși, întocmiți dispoziție de plată.
- Cereți semnătura persoanei care primește sau predă banii.
- Predați documentele la contabilitate, împreună cu raportul Z.

Dacă restituiți sau încasați bani de la un client, folosiți butoanele **Dispoziție plată** și **Dispoziție de încasare** de pe ecranul de plată. Ele cer un client pe comandă.

Pentru dispozițiile făcute din registrul de casă, vedeți [Registrul de casă](../casierie/01-registrul-de-casa.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ați greșit suma unei mișcări | Înregistrați mișcarea inversă, cu motivul corecturii. Anunțați contabilul. |
| Casa arată deschisă din ziua precedentă | Închideți întâi casa veche, cu numerarul numărat (vedeți [Închiderea casei și raportul Z](inchidere-casa.md)). |
| Ați uitat codul PIN | Responsabilul îl verifică sau îl schimbă pe fișa angajatului. |
| Contabilul vede mișcarea pe un cont provizoriu | Contabilul trece suma pe contul potrivit, după dispoziție. |
| Banii scoși merg la bancă | Întocmiți dispoziția și anunțați contabilul, ca depunerea să fie legată de extrasul bancar. |

## Articole conexe

- [Bon fiscal din punctul de vânzare](bon-pos.md)
- [Închiderea casei și raportul Z](inchidere-casa.md)
- [Registrul de casă](../casierie/01-registrul-de-casa.md)

**Procese:** PS005, PS009
