# Câmpuri completate de AI

Un câmp AI este un câmp a cărui valoare este generată de asistent după instrucțiunile dumneavoastră. Îl puteți folosi, de exemplu, pentru descrierea comercială a unui produs sau pentru clasificarea unei solicitări.

## Înainte de a începe

- Verificați că aplicația **Studio** este instalată și că aveți drepturi de administrator.
- Alimentați soldul serviciului, așa cum este descris în [Soldul și consumul Odoo AI](configurarea-cheilor-ai.md).
- Stabiliți din ce câmpuri existente poate deduce asistentul valoarea și completați-le pe câteva înregistrări.

## 1. Adăugați câmpul în formular

- Deschideți o înregistrare de tipul dorit, de exemplu un produs, apoi apăsați pictograma **Studio** din bara de sus.
- Din secțiunea **Câmpuri noi**, trageți în formular tipul de câmp potrivit, de exemplu **Text multilin** pentru o descriere.
- La **Eticheta** ①, scrieți un nume din care utilizatorii să înțeleagă rolul câmpului.
- Bifați **Completează automat** ②, apoi apăsați **Setează promptul** ③.

![Studio deschis pe formularul produsului, cu ① eticheta, ② bifa Completează automat și ③ linkul Setează promptul](images/cmp_01_studio.png)

## 2. Scrieți instrucțiunile

- Scrieți ce trebuie să genereze asistentul, cu lungimea și tonul dorite.
- Tastați „/” în locul în care vreți o valoare din înregistrare, selectați **Selector Câmp**, apoi alegeți câmpul și inserați-l.

![Instrucțiunile câmpului, cu ① textul care conține câmpul Nume și ② butonul Salvează](images/cmp_02_prompt.png)

- Apăsați **Salvează**, apoi **Închide**, pentru a ieși din **Studio**.

Asistentul folosește câmpurile inserate în prompt, deci introduceți toate datele de care depinde răspunsul.

## 3. Generați valoarea

- Deschideți înregistrarea și apăsați pictograma AI de lângă câmp, pentru a calcula valoarea.

![Produsul cu descrierea generată, cu ① pictograma AI de lângă câmp](images/cmp_03_valoare.png)

- Citiți textul, corectați-l dacă este nevoie, apoi salvați înregistrarea.

Pentru câmpurile de tip text, text pe mai multe linii și HTML, Odoo completează și automat valoarea, în fundal. Completarea automată cuprinde înregistrările noi și aproximativ ultimele 50 de înregistrări existente.

La celelalte tipuri de câmpuri și la înregistrările mai vechi, valoarea se calculează numai când apăsați pictograma.

:::{note}
Fiecare valoare generată consumă din soldul serviciului. Dacă se adaugă zilnic multe înregistrări, urmăriți costul în **AI → Usage**.
:::

## Cazuri speciale

| Situația | Ce faceți |
|---|---|
| Textul generat este prea general | Inserați în prompt mai multe câmpuri, de exemplu categoria și descrierea produsului. |
| S-au schimbat datele din care a fost generat textul | Apăsați din nou pictograma AI, pentru a recalcula valoarea. |
| Vreți să modificați instrucțiunile | Redeschideți **Studio**, selectați câmpul și apăsați **Editează promptul**. |
| Câmpul trebuie să fie numai pentru citire | Un câmp completat de AI nu poate fi bifat **Numai citire**. Folosiți un câmp obișnuit. |

## Articole conexe

- [AI în tichetele de asistență](ai-in-helpdesk.md)
- [Scrierea textelor cu AI](scriere-texte-cu-ai.md)

**Proces:** AI008
