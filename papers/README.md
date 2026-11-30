# Research papers

Use the annotated list to find a paper that helps answer a question from the curriculum. Each entry gives a citation and a way to engage with the method, often by reproducing a result or testing a related question on a different sample. [Essential readings](essential-readings.md) · [Readings by curriculum phase](essential-readings.md#6-connecting-papers-to-curriculum-phases)

Start with one table or figure. Write down the sample, the comparison and the quantity it estimates. If you can obtain the inputs, try to reproduce it. If you use substitute data or change the design, record the difference so another reader can see what your exercise establishes. [Replication guidance](essential-readings.md#implementation-and-replication-strategy)

## Check a DOI

From the repository root, run the lookup on the two Hasbrouck entries in the [example bibliography](example-bibliography.csv). The command uses the `requests` package in the [course environment](../QUICKSTART.md#set-up-python) and needs internet access.

```bash
python scripts/find_dois.py --bib papers/example-bibliography.csv --out papers/dois.csv
```

Compare each candidate with the title, year and journal in the reading list. Use the publisher page to confirm the match. The example should lead to two distinct papers, one about the price impact of trades and one about price discovery across venues. Use `--bib` with your own CSV when you have a list to check. [Hasbrouck readings](essential-readings.md#22-information-content-and-price-discovery)
