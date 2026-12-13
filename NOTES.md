# Methods and limitations

From a local copy of [this repository](https://github.com/maxlongartist/maxlongartist), run `python3 -m unittest -v` with Python 3.10+. All fixtures are synthetic.

## Retrieval

[Source](retrieval.py) · `python3 retrieval.py`

Six incidents each have two reports. Use the second report as a query and predict its category from the closest remaining report by cosine similarity. Give the incident ID twice the weight of a symptom. Average over all tied nearest neighbors to avoid dependence on input order.

| Candidate pool | With incident ID | Without ID |
| --- | ---: | ---: |
| Exclude only the query | 100% | 81.8% |
| Exclude the entire incident | 80% | 80% |

In the first row the paired report shares an identifier, which outweighs an exact symptom match. Holding out the incident removes that shortcut. Four queries still match a symptom from another incident. The other two tie across ten reports, four of which have the correct label. That gives (4 + 2 × 0.4) / 6 = 80%.

The split should reflect the intended use. Retrieving a known case and classifying a new case are different tasks. These six cases illustrate the distinction and cannot estimate performance on real incidents.

## Permissions

[Source](permissions.py) · `python3 permissions.py` or `python3 permissions.py before.json after.json`

Compare declarations as pairs of field and value. Flattening all permission names into one set would miss the promotion of `tabs` in the example. A second change adds a content script match for subdomains of example.org.

The demo intentionally exits with status 1 for additions. Review the output before accepting a change. The comparison expects valid Manifest V3 files and covers required and optional API and host permissions plus content script matches. It compares literal strings, so a narrower pattern can still trigger review. It does not inspect script behavior, exclusions or effective privileges.

## Transfers

[Source](ledger.py) · `python3 ledger.py`

A feed repeats a 10-unit transfer and includes two competing children of the same block. One child records 8 units. The selected child records 3 and 1 units in separate logs of one transaction.

Walk parents from the supplied tip. Within each block, identify logs by transaction and log index. Reject conflicting copies. Counting by transaction alone would lose one of the selected logs.

The selected branch totals 10 + 3 + 1 = 14 units. Net changes are A −10, B +6, C +3 and D +1. Selecting the other tip gives 18 units. Both conserve tokens, so conservation alone cannot establish which branch to use.

This example assumes a trusted tip, complete ancestry and one token in integer units. It does not determine consensus or finality.
