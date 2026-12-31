# potentialspace.ai

The site of Alexander Sabine. It holds the published papers, the proofs behind them and a plain explainer.

Live at https://www.potentialspace.ai

## What is here

| Folder or file | What it holds |
|---|---|
| `index.html`, `style.css`, `thread.js` | The front page |
| `papers/` | A copy of each published paper with its code and data |
| `proofs/` | Every formal result on its own page, with notes from an independent reading |
| `proofs/all-proofs.zip` | All the proofs with their check scripts in one download |
| `explainer/` | The explainer, with animated examples in a row of numbers |

## The papers

| Paper | DOI |
|---|---|
| What Belief Sharing Erases. Surplus, Wandering and the View Held from Nowhere | https://doi.org/10.5281/zenodo.25805211 |
| Within, Between and at the Edges | https://doi.org/10.5281/zenodo.25733033 |
| A Path No One Walks. Does the Eagle Know What Is in the Pit? | https://doi.org/10.5281/zenodo.25732943 |
| How the Mole Became the Eagle | https://doi.org/10.5281/zenodo.25421249 |
| The Eagle, the Mole and the Journey to B | https://doi.org/10.5281/zenodo.25388807 |

Zenodo holds the version of record for each paper. Please cite the DOI.

## How the site is made

Plain HTML, CSS and JavaScript, served by GitHub Pages from the `main` branch. There is nothing to build. The explainer page is written by `explainer/build.py`.

## Checking the results

Unpack `proofs/all-proofs.zip` and follow its README. Each check script runs with Python 3 and prints what it tested.

© 2026 Alexander Sabine
