// Butonul celeilalte versiuni duce la același articol, dacă articolul există acolo.
// Altfel rămâne adresa din șablon: prima pagină a versiunii, în aceeași limbă.
document.querySelectorAll(".tb-versiuni a[data-pagina]").forEach(async (buton) => {
  const articol = new URL(buton.dataset.pagina, buton.href).href;
  try {
    const raspuns = await fetch(articol, { method: "HEAD" });
    if (raspuns.ok) buton.href = articol;
  } catch {
    // Fără rețea sau fără acces: butonul duce la prima pagină.
  }
});
