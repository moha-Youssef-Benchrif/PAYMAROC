// Découpe un morceau de code (littéral ou gabarit) en segments de texte traduisibles :
// texte entre balises, valeurs title / aria-label / placeholder / alt, ou le morceau entier s'il ne contient pas de balise.
const ATTR = /\b(title|aria-label|placeholder|alt|data-tip)="([^"]*)"/g;
function transformChunk(s, fn) {
  if (!/[<>]/.test(s) || !/</.test(s)) return fn(s, 'whole');            // pas de balise : texte seul
  let out = s.replace(ATTR, (m, a, v) => `${a}="${fn(v, 'attr')}"`);
  // texte hors balises : avant la 1re balise, entre '>' et '<', après la dernière balise
  out = out.replace(/(^|>)([^<>]+)(?=<|$)/g, (m, g, t) => g + fn(t, 'text'));
  return out;
}
module.exports = { transformChunk };
