// Serve one of the three contribution cards at random, so the profile shows a different one on each visit.
// The cards themselves are redrawn daily in this repo by .github/scripts/contrib.py; this only picks one.
const DESIGNS = ["skyline", "orbit", "vitals"];
const RAW = "https://raw.githubusercontent.com/NAMAN-VERMA-02/NAMAN-VERMA-02/main/assets";

module.exports = async (req, res) => {
  const theme = req.query.theme === "light" ? "light" : "dark";
  const design = DESIGNS.includes(req.query.design) ? req.query.design : DESIGNS[Math.floor(Math.random() * DESIGNS.length)];
  const r = await fetch(`${RAW}/contrib-${design}-${theme}.svg`);
  if (!r.ok) return res.status(502).send(`could not load ${design}-${theme}: ${r.status}`);
  // no-store makes GitHub's image proxy fetch a fresh pick on every page load
  res.setHeader("Content-Type", "image/svg+xml; charset=utf-8");
  res.setHeader("Cache-Control", "max-age=0, no-cache, no-store, must-revalidate");
  res.send(await r.text());
};
