# Where the Deep Cuts answers come from

`python3 build.py` and then `node finish.js` write `server/deep-db.json` and add to `server/deep-frozen.json`. The game only needs those two files; everything here is for making them again.

- `lists.txt`, `lists2.txt`, `lists3.txt`: prompts and answers ranked by hand. The format is on the first line of `lists.txt`; an eleventh field names other lists whose answers count too.
- `known.txt` and `tops.txt`: famous answers, best known first, that go in front of a big list. Written by hand.
- `public/deep-data.js`: 30 ranked lists the game started with. The expedition still uses them in the page.
- [WordNet 3.1](https://wordnet.princeton.edu/), Princeton University, for thousands more names and the word list. Its licence allows free use with this notice: "WordNet 3.1 Copyright 2011 by Princeton University. All rights reserved."
- [dariusk/corpora](https://github.com/dariusk/corpora), public domain (CC0).
- [GeoNames](https://www.geonames.org/) cities, countries and capitals, CC BY 4.0.
- `dog-breeds` and `pokemon` on npm (MIT), and [wordfreq](https://github.com/rspeer/wordfreq) for how common a word is.

The big lists (`big.py`, `more.py`) use these. Facts such as names, titles and chart positions were taken from them, put in our own order and merged.

- Films: [wikipedia-movie-data](https://github.com/prust/wikipedia-movie-data) (MIT; the text is Wikipedia's, CC BY-SA). Shows, games, spells, castles, volcanoes, astronauts, names and more: [TidyTuesday](https://github.com/rfordatascience/tidytuesday), whose pages name the source of each table.
- Songs and albums: [rwd-billboard-data](https://github.com/utdata/rwd-billboard-data) (MIT).
- Books and authors: [goodbooks-10k](https://github.com/zygmuntz/goodbooks-10k) (CC BY-SA 4.0).
- NBA, baseball, last names, unisex names: [FiveThirtyEight](https://github.com/fivethirtyeight/data) (CC BY 4.0). NBA players: [nba_api](https://github.com/swar/nba_api) (MIT). NFL: [nflverse](https://github.com/nflverse/nflverse-data) (CC BY 4.0). Soccer clubs: [FootballData](https://github.com/jokecamp/FootballData) (MIT).
- Pokemon: [PokeAPI](https://github.com/PokeAPI/pokeapi) (BSD 3-Clause). Minecraft: `minecraft-data` on npm (MIT). Superheroes: `superheroes` on npm. Emoji: `unicode-emoji-json` on npm (MIT).
- Airports and airlines: [OpenFlights](https://openflights.org/data) (ODbL). Countries by continent: [countries-states-cities-database](https://github.com/dr5hn/countries-states-cities-database) (ODbL). Cities: `all-the-cities` on npm, from GeoNames (CC BY 4.0).
- Universities: [university-domains-list](https://github.com/Hipo/university-domains-list) (MIT). Companies: [s-and-p-500-companies](https://github.com/datasets/s-and-p-500-companies), from Wikipedia (CC BY-SA 4.0).
- Rhymes: the [CMU Pronouncing Dictionary](https://github.com/cmusphinx/cmudict), copyright 1993-2015 Carnegie Mellon University. Other words for a word: the [Moby Thesaurus](https://github.com/words/moby) (public domain).

`deep-db.json` therefore holds material under CC BY-SA 4.0 and ODbL; if it is ever passed on by itself, pass on these credits and terms with it.

To rebuild, put these in one folder (`DEEPDB`, by default `/tmp/db`): the npm packages `wordnet-db`, `dog-breeds` and `pokemon` unpacked, corpora in `corp`, the repositories above in `g` (the folder names are in `big.py`), and the `better-profanity` wheel in `bp` (it supplies the list of words to leave out). Then `pip install wordfreq geonamescache pycountry`.
`fine.txt` holds harmless words that list would wrongly remove.
