# It Aged Well

The code and data behind [itagedwell.com](https://itagedwell.com): dated predictions from investors and writers, scored.

- `predictions.csv`: each prediction with its exact words, date, link to the original, score, reason and sources
- `ideas.csv`, `ideas_answers.csv`, `IDEAS.md`: the questions on the Ideas page
- `people.csv`, `sources.csv`: who is included and where their predictions came from
- `RULES.md`: how scoring works
- `sketches/`: the page template and build scripts
- `web/`: the hosting setup and the form

AI finds the evidence and scores against it. The linked sources decide. If a score looks wrong, email itagedwell@gmail.com with a link to your evidence.

Photos are not included. To build, add them to `photos/` with the names in `people.csv`, then run `make_sketch_2.py`, `make_share_file.py` and `make_site.py` from `sketches/`.

Quotes belong to the people who wrote them. The fonts are under the Open Font License (see `fonts/`).
