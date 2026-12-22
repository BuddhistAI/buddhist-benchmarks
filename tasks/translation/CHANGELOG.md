# Changelog: translation

## Drafts bo-* 0.2.0 (2026-12-22)

- `harness/draft_test.py` runs a small test of the drafts with a cost limit. The workflow `translation-draft-test.yml` runs it when a person adds the label `run-translation-test` to a pull request.
- Published English translations are now the reference for the meaning units (149 units). Each item links its translation.
- Items 001, 003, 004, 005, 007 and 011 use new passages, and item 016 uses Toh 1095, because we found no usable English translation from the Tibetan for the old ones.

## Drafts bo-* 0.1.0 (2026-12-22)

- 17 draft data sets, Tibetan into 17 languages, built from the same 17 passages (`shared/bo/`), in `drafts/`. The AI-drafted meaning units wait for a Tibetan reader. The scorer has not changed.

## Scorer 0.1.0, judge 0.1.0 (2026-11-18)

- First scorer: meaning-unit coverage, judged by `claude-opus-5-5`, plus colophon measures and a count of unlicensed connectives. Method from Drupchen's papers (CC BY 4.0).
- `data/bo-fr/example/`: one synthetic format example. No real data set yet.
