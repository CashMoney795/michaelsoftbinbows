# Where the Deep Cuts answers come from

`python3 build.py` writes `server/deep-db.json`. The game only needs that file; everything here is for making it again.

- `lists.txt`: the themes, prompts and hand-ranked answers. This is the file to edit. The format is on its first line.
- `public/deep-data.js`: 30 ranked lists the game started with. The expedition still uses them in the page.
- [WordNet 3.1](https://wordnet.princeton.edu/), Princeton University, for thousands more names and the word list. Its licence allows free use with this notice: "WordNet 3.1 Copyright 2011 by Princeton University. All rights reserved."
- [dariusk/corpora](https://github.com/dariusk/corpora), public domain (CC0).
- [GeoNames](https://www.geonames.org/) cities, countries and capitals, CC BY 4.0.
- `dog-breeds` and `pokemon` on npm (MIT), and [wordfreq](https://github.com/rspeer/wordfreq) for how common a word is.

To rebuild, put these in one folder (`DEEPDB`, by default `/tmp/db`): the npm packages `wordnet-db`, `dog-breeds` and `pokemon` unpacked, corpora in `corp`, and the `better-profanity` wheel in `bp` (it supplies the list of words to leave out). Then `pip install wordfreq geonamescache pycountry`.
`fine.txt` holds harmless words that list would wrongly remove.
