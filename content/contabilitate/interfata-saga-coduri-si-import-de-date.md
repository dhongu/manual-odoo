# Interfața SAGA: coduri și import de date

Acest articol arată cum pregătiți legătura dintre Odoo și SAGA. Stabiliți codurile, apoi aduceți în Odoo partenerii și articolele din SAGA. Funcția apare numai dacă este instalată la dumneavoastră.

Transferul se face prin fișiere, nu în timp real. Exportul lunar este în articolul [Export date contabile către SAGA](export-date-contabile-catre-saga.md).

## Înainte de a începe

- Aveți drept de administrator în **Contabilitate**.
- Stabiliți codurile împreună cu contabilul care lucrează în SAGA.
- Dacă aveți deja o bază SAGA, importați întâi partenerii și articolele, de la pasul 6. Astfel păstrați codurile originale.

:::{important}
Dacă un partener are coduri diferite în Odoo și în SAGA, exportul poate crea dubluri în SAGA.
:::

## 1. Alegeți cum se formează codurile

- Deschideți **Contabilitate → Configurare → Setări**, secțiunea **SAGA**.
- Selectați opțiunile potrivite și apăsați **Salvează**.

![Secțiunea SAGA din setări, cu opțiunile pentru coduri și conexiunea la SAGA Web](images/sagi_01_setari.png)

| Opțiune | Efect |
|---|---|
| **Folosește codul TVA drept cod** | Codul SAGA al partenerului este codul lui fiscal. |
| **Folosește lungimea coloanei pentru codul furnizorului/clientului** | Stabilește lungimea maximă a codului în fișier. |
| **Setează cod SAGA la export** | Partenerii fără cod primesc unul la export. |
| **Aceeași secvență de cod** | Clienții și furnizorii folosesc aceeași numerotare. |

## 2. Verificați codurile partenerilor

- Deschideți partenerul din **Contacte**, pagina **Vânzări & Achiziții**.
- Completați **Cod client SAGA** ① și **Cod furnizor SAGA** ②, identice cu cele din SAGA.

![Partener cu Cod client SAGA și Cod furnizor SAGA completate](images/sagi_02_partener.png)

Codurile sunt separate pentru fiecare companie.

## 3. Completați codul pe categoriile de produse

- Deschideți **Contabilitate → Configurare → Categorii de produse** și alegeți categoria.
- În pagina **SAGA**, la **Cod standard SAGA** ①, selectați tipul, de exemplu **Mărfuri - 371**.
- Verificați **Cod SAGA** ②, pe care Odoo îl completează singur.

![Categorie de produs cu tipul Mărfuri - 371 și codul SAGA 01](images/sagi_03_categorie.png)

## 4. Completați codul de deducere pe taxe

- Deschideți **Contabilitate → Configurare → Taxe** și alegeți taxa de achiziție.
- În pagina **Opțiuni Avansate**, la **Cod SAGA deducere** ①, introduceți **N50** pentru TVA deductibilă 50% sau **I** pentru TVA nedeductibilă.

![Taxa de 21% cu deducere 50%, cu codul N50](images/sagi_04_taxa.png)

:::{note}
Codul este numai o etichetă pentru SAGA și nu schimbă calculul din Odoo. Contabilul verifică dacă și taxa din Odoo împarte suma la fel.
:::

## 5. Completați codul pe pozițiile fiscale

- Deschideți **Contabilitate → Configurare → Poziții fiscale** și alegeți poziția.
- Completați **Cod SAGA** ① după tabel.

![Poziția fiscală pentru taxare inversă, cu codul T](images/sagi_05_pozitie_fiscala.png)

| Cod | Când îl folosiți |
|---|---|
| **T** | taxare inversă |
| **A** | aviz |
| **X** | vânzări în regimul special OSS către persoane fizice din alte state UE |

Selectați **TVA la încasare** numai pe poziția fiscală pentru TVA la încasare, niciodată pe cele de taxare inversă sau OSS.

## 6. Importați datele din SAGA

- În SAGA, exportați în format DBF clienții, furnizorii și articolele.
- În Odoo, deschideți **Contabilitate → Contabilitate → SAGA → Import SAGA**.
- La **Fișier**, încărcați fișierul.
- Verificați **Tip fișier**. Pentru articole și pentru fișierele redenumite, selectați-l manual.
- Verificați opțiunile din tabelul următor și apăsați **Aplică**.

![Fereastra Import SAGA, cu fișierul de clienți, tipul fișierului și opțiunile](images/sagi_06_import.png)

| Opțiune | Efect |
|---|---|
| **Ignoră erorile** | Importul continuă peste rândurile cu probleme și le arată la final. Opțiunea este bifată de la început. |
| **Sări peste partenerii existenți** | Partenerii importați anterior rămân neschimbați. |
| **Resetează codul partenerului** | Schimbă codurile existente. Folosiți opțiunea numai împreună cu echipa de implementare. |
| **Import cu întârziere** | Rulează importul în fundal, dacă firma folosește această funcție. |

:::{important}
Odoo recunoaște un partener existent după codul SAGA sau după codul fiscal. Fără niciunul, Odoo creează un partener nou, chiar dacă numele este identic.
:::

Importați întâi partenerii, apoi facturile și notele contabile. Pentru acestea verificați și jurnalele din fereastră.

## 7. Verificați rezultatul

- Citiți mesajele din ecranul **Import finalizat**. Roșu înseamnă eroare, portocaliu avertisment, albastru informare.
- Comparați numărul de înregistrări cu cel din SAGA.
- Deschideți câțiva parteneri și verificați codurile SAGA.

![Ecranul Import finalizat, cu trei înregistrări importate](images/sagi_07_import_finalizat.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Aceeași firmă are mai multe coduri în SAGA. | Odoo păstrează un singur partener, cu primul cod. Comparați soldurile după codul fiscal și unificați codurile în SAGA. |
| Au apărut parteneri dubli după import. | Opriți importul. Completați codul fiscal în SAGA și în Odoo, apoi unificați partenerii împreună cu echipa de implementare. |
| Meniul **SAGA** nu apare. | Cereți dreptul de administrator în **Contabilitate**. |
| Vreți exportul cu cantități sau comparația de stoc. | Completați **Cod SAGA**, de 4 caractere, pe fiecare locație internă. Folosiți un cod pentru o singură locație. |
| Vreți să comparați stocul cu SAGA Web. | Cereți echipei de implementare conexiunea **API SAGA Web**. Apoi folosiți meniul **Comparație stoc**, din grupul **SAGA**. |

**Proces:** CB006
