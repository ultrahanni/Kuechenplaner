// Baut aus den Artikeln in der Adresse eine Seite, die Bring einlesen kann.
// Aufruf: /?i=700%20g%20Hähnchenbrust&i=4%20Möhren   Es wird nichts gespeichert.
const esc = s => s.replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
export default {
  async fetch(request) {
    const url = new URL(request.url);
    if (request.method !== 'GET' && request.method !== 'HEAD') return new Response('Nur GET', { status: 405 });
    const items = url.searchParams.getAll('i').map(s => s.replace(/[\u0000-\u001f\u007f]/g, ' ').trim().slice(0, 80)).filter(Boolean).slice(0, 60);
    const name = 'Einkauf aus dem Küchenplaner';
    const data = { '@context': 'https://schema.org', '@type': 'Recipe', name, url: url.href,
      image: ['https://ultrahanni.github.io/Kuechenplaner/woche-1.png'], author: { '@type': 'Person', name: 'Küchenplaner' },
      recipeYield: ['2', '2 Portionen'], recipeIngredient: items, recipeInstructions: [{ '@type': 'HowToStep', text: 'Einkaufen.' }] };
    const body = items.length
      ? `<script type="application/ld+json">${JSON.stringify(data).replace(/</g, '\\u003c')}</script></head><body><h1>${name}</h1><ul>${items.map(i => `<li>${esc(i)}</li>`).join('')}</ul>`
      : `</head><body><h1>Der Webdienst läuft</h1><p>Diese Adresse braucht der Küchenplaner.</p>`;
    return new Response(`<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>${name}</title>${body}</body></html>`,
      { headers: { 'content-type': 'text/html; charset=utf-8', 'content-security-policy': "default-src 'none'", 'x-content-type-options': 'nosniff' } });
  }
};
