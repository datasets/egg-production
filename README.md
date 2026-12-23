The world's hens laid about 1.8 trillion eggs in 2024. That is about 218 for every person on Earth, against 88 in 1961. China produces more than a third of them. This dataset, from the UN's Food and Agriculture Organization (FAO), covers about 200 countries and territories since 1961.

Updated annually (see Upkeep). The newest year is 2024.

## What stands out

- **China makes more than five times as many eggs as the US.** It made 36 million tonnes in 2024, against 6.5 million. In 1961 it made less than half as many as the US.
- **India now makes more eggs than the US.** It passed the US in 2020 by weight, or 2019 by number. Its output has almost doubled in ten years.
- **Mexico makes 25 kg of hen eggs per person a year.** That is the most by weight of the ten largest producers, and about 470 eggs. Indonesia makes more, but lighter, eggs per person: about 516. The US makes 19 kg and India 6 kg.
- **Output has outgrown population.** There are 6.6 times as many hen eggs as in 1961, and 2.7 times as many people.

## Data

- `data/summary.csv`: one row per country, with the newest figures. Start here.
- `data/countries.csv`: one row per country and year. `eggs_tonnes` counts eggs of all birds; the `hen_eggs` columns count only hens'. `type` marks former states such as the USSR.
- `data/regions.csv`: the same for the world, the EU, continents and country groups.

## Caveats

- **Most EU countries have no recent weight.** FAO has none after 2017 for Belgium, Bulgaria, Croatia, France, Greece, Hungary, Ireland, Latvia, the Netherlands and Poland; none after 2019 for Cyprus, Czechia, Lithuania, Malta, Romania, Slovakia and Slovenia; and none for 2024 for Austria and Italy. Twelve of the 19 still have a number of eggs. Weights also stop in 2023 for Nicaragua, 2022 for Palestine and 2006 for four French overseas territories. World and EU totals fill the EU gaps, so countries add up to 4% less than the world. Rankings from `summary.csv` leave out France, Italy, the Netherlands and Poland.
- **Indonesia's figures almost triple in 2017.** They give 398 eggs per hen, more than one a day. It looks like a change in counting, but we found no note.
- **China's egg numbers rest on assumptions.** FAO has 184 eggs per hen every year since 2017, and 50 g per egg. So the 1.8 trillion is an estimate.
- **The world's number of eggs dips in 1991** because FAO has no count for the USSR that year.
- **Eggs produced are not all eaten.** Some are hatched, exported or lost.

## Source and licence

Source: FAO. 2025. [FAOSTAT: Crops and livestock products](https://www.fao.org/faostat/en/#data/QCL), and FAO. 2026. [FAOSTAT: Annual population](https://www.fao.org/faostat/en/#data/OA), which comes from the UN's World Population Prospects 2024. Accessed on 23 December 2026. Licence: CC-BY-4.0. The rows used, as downloaded, are in [`archive/`](https://github.com/datasets/egg-production/tree/main/archive).

Licence: CC BY 4.0. FAO's [database terms](https://www.fao.org/contact-us/terms/db-terms-of-use/en/) say: "Unless specified otherwise in their metadata or webpage, all datasets disseminated through FAO corporate statistical databases (see examples in Annex 1) are licensed under the Creative Commons Attribution-4.0 International licence (CC BY 4.0)". That is "as complemented by" further terms, which ask for the credit above, rule out suggesting FAO's endorsement and add: "Datasets shall not be used for or in conjunction with the promotion of a commercial enterprise and/or its product(s) or services (s)". DataHub worked out the shares and the figures per person; FAO does not endorse this copy.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/egg-production/blob/main/.github/workflows/update.yml) checks FAO's files every month. FAO last updated the egg figures on 31 December 2025. The build stops if columns, units or the list of areas change, history shrinks, or the countries fall more than 6% short of FAO's world total. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
