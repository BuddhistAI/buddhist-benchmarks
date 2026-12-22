# Shared Tibetan passages, for translation into 17 languages

One set of short Tibetan passages on the main Buddhist topics. `build.py` makes one draft data set per target language from it (`drafts/bo-<language>/`).

The sets stay in `drafts/`, not in `data/`, so that the public State of AI page does not count them as finished data.

**Status: draft.** An AI (Claude) chose the passages and drafted the meaning units from the Tibetan, then compared them with a published English translation. A person who reads classical Tibetan must check every item before the set becomes `v1` (rules: [AUTHORING.md](../../data/bo-fr/AUTHORING.md)). Nothing here goes on a leaderboard yet.

- `passages.json`: the Tibetan text, the edition and the meaning units.
- `languages.json`: the 17 target languages and links to published translations.
- `python3 build.py` writes the data sets. `python3 build.py --check` checks them.

## Passages

| Id | Topic | Derge | Title | Folio | Units |
| --- | --- | --- | --- | --- | --- |
| bo-shared-001 | The four noble truths | D317 | དོན་རྣམ་པར་ངེས་པ་ཞེས་བྱ་བའི་ཆོས་ཀྱི་རྣམ་གྲངས། | 174a.3-174b.2 | 15 |
| bo-shared-002 | Dependent arising | D210 | འཕགས་པ་སཱ་ལུའི་ལྗང་པ་ཞེས་བྱ་བ་ཐེག་པ་ཆེན་པོའི་མདོ། | 116a.7-116b.2 | 14 |
| bo-shared-003 | Karma | D338 | ལས་རྣམ་པར་འབྱེད་པ། | 277a.6-277a.7 | 6 |
| bo-shared-004 | Not harming living beings | D154 | འཕགས་པ་ཀླུའི་རྒྱལ་པོ་རྒྱ་མཚོས་ཞུས་པ་ཞེས་བྱ་བ་ཐེག་པ་ཆེན་པོའི་མདོ། | 199b.4-200a.1 | 13 |
| bo-shared-005 | Ethics for lay people | D37 | བསླབ་པ་ལྔའི་ཕན་ཡོན་གྱི་མདོ། | 271b.3-271b.4 | 7 |
| bo-shared-006 | The teaching in brief | D326 | ཆེད་དུ་བརྗོད་པའི་ཚོམས། | 236a.4 | 4 |
| bo-shared-007 | Mind comes first | D1 | འདུལ་བ་གཞི། | 93a.5-93a.6 | 6 |
| bo-shared-008 | Emptiness | D21 | བཅོམ་ལྡན་འདས་མ་ཤེས་རབ་ཀྱི་ཕ་རོལ་ཏུ་ཕྱིན་པའི་སྙིང་པོ། | 145a.5-145a.6 | 10 |
| bo-shared-009 | Impermanence | D16 | འཕགས་པ་ཤེས་རབ་ཀྱི་ཕ་རོལ་ཏུ་ཕྱིན་པ་རྡོ་རྗེ་གཅོད་པ་ཞེས་བྱ་བ་ཐེག་པ་ཆེན་པོའི་མདོ། | 132b.5-132b.6 | 10 |
| bo-shared-010 | Bodhicitta | D3871 | བྱང་ཆུབ་སེམས་དཔའི་སྤྱོད་པ་ལ་འཇུག་པ། | 3a.5-3a.7 | 9 |
| bo-shared-011 | Helping others | D3871 | བྱང་ཆུབ་སེམས་དཔའི་སྤྱོད་པ་ལ་འཇུག་པ། | 7a.6-7b.2 | 13 |
| bo-shared-012 | Stages of the path | D3947 | བྱང་ཆུབ་ལམ་གྱི་སྒྲོན་མ། | 238a.7-238b.3 | 9 |
| bo-shared-013 | Buddha-nature | D4024 | ཐེག་པ་ཆེན་པོ་རྒྱུད་བླ་མའི་བསྟན་བཅོས། | 56a.2-56a.3 | 4 |
| bo-shared-014 | The six perfections | D4182 | བཤེས་པའི་སྤྲིང་ཡིག | 41a.3 | 7 |
| bo-shared-015 | The eight worldly concerns | D4182 | བཤེས་པའི་སྤྲིང་ཡིག | 42a.3 | 8 |
| bo-shared-016 | Confession and rejoicing | D1095 | འཕགས་པ་བཟང་པོ་སྤྱོད་པའི་སྨོན་ལམ་གྱི་རྒྱལ་པོ། | 263a.4-263a.6 | 8 |
| bo-shared-017 | The Pure Land | D115 | འཕགས་པ་བདེ་བ་ཅན་གྱི་བཀོད་པ་ཞེས་བྱ་བ་ཐེག་པ་ཆེན་པོའི་མདོ། | 196a.4-196a.5 | 6 |

The text comes from the Esukhia e-texts of the [Derge Kangyur](https://github.com/Esukhia/derge-kangyur) and [Derge Tengyur](https://github.com/Esukhia/derge-tengyur) (Public Domain). We removed page and line numbers. Where the e-text gives an original and a corrected spelling, we use the corrected one.

There is no Vajrayana passage yet. Some of those texts are only for people who have received permission from a teacher, so a person must choose them.

## English references

Every passage has a published English translation. We compared the meaning units with it. Where the English differs from the Tibetan, the units follow the Tibetan, and the difference is listed under the questions below.

We link the translations and do not copy them. Most have a license that forbids commercial use, and the 84000 license also forbids changes. For the 84000 texts, `text_file` in `passages.json` points to the exact file we read.

| Id | Translation | Translator | License |
| --- | --- | --- | --- |
| bo-shared-001 | [Distinctly Ascertaining the Meanings](https://84000.co/translation/toh317) | Dharmachakra Translation Committee, for 84000 | CC BY-NC-ND 3.0 |
| bo-shared-002 | [The Rice Seedling](https://84000.co/translation/toh210) | Dharmasāgara Translation Group, for 84000 | CC BY-NC-ND 3.0 |
| bo-shared-003 | [The Exposition of Karma](https://84000.co/translation/toh338) | Bruno Galasek-Hul with Lama Kunga Thartse Rinpoche, for 84000 | CC BY-NC-ND 3.0 |
| bo-shared-004 | [The Questions of the Nāga King Sāgara (2)](https://84000.co/translation/toh154) | Dharmachakra Translation Committee, for 84000 | CC BY-NC-ND 3.0 |
| bo-shared-005 | [The Benefits of the Five Precepts](https://84000.co/translation/toh37) | Ānandaśrī Translation Team, for 84000 | CC BY-NC-ND 3.0 |
| bo-shared-006 | [Udānavarga quotations, 28.1](https://www.lotsawahouse.org/words-of-the-buddha/udanavarga-quotations) | Adam Pearcey | CC BY-NC 4.0 |
| bo-shared-007 | [The Chapter on Medicines](https://84000.co/translation/toh1-6) | Bhaiṣajyavastu Translation Team, for 84000 | CC BY-NC-ND 3.0 |
| bo-shared-008 | [The Heart of the Perfection of Wisdom, the Blessed Mother](https://84000.co/translation/toh21) | Dharmachakra Translation Committee, for 84000 | CC BY-NC-ND 3.0 |
| bo-shared-009 | [Diamond Cutter Sūtra quotations](https://www.lotsawahouse.org/words-of-the-buddha/diamond-cutter-quotations) | Adam Pearcey | CC BY-NC 4.0 |
| bo-shared-010 | [Bodhicaryāvatāra, 1.28-30](https://www.lotsawahouse.org/indian-masters/shantideva/bodhicharyavatara-1) | Adam Pearcey | CC BY-NC 4.0 |
| bo-shared-011 | [Bodhicaryāvatāra, 3.18-22](https://www.lotsawahouse.org/indian-masters/shantideva/bodhicharyavatara-3) | Adam Pearcey | CC BY-NC 4.0 |
| bo-shared-012 | [Lamp for the Path to Enlightenment, verses 2-5](https://www.lotsawahouse.org/indian-masters/atisha/lamp-path-enlightenment) | Patrick Dowd | CC BY-NC 4.0 |
| bo-shared-013 | [Ratnagotravibhāga 1.28, several translations on one page](https://buddhanature.tsadra.org/index.php/Verse_I.28) | E. Obermiller (1931), S. K. Hookham (1991), Karl Brunnhölzl (2014) and others | not stated |
| bo-shared-014 | [Nāgārjuna's Friendly Epistle, verse 8](https://www.tibetanbuddhistencyclopedia.com/en/wiki/N%C3%A2g%C3%A2rjuna%27s_%22Friendly_Epistle_Translated_By_Heinrich_Wenzel,_Ph.D.) | Heinrich Wenzel (1886) | Public Domain |
| bo-shared-015 | [Nāgārjuna's Friendly Epistle, verse 29](https://www.tibetanbuddhistencyclopedia.com/en/wiki/N%C3%A2g%C3%A2rjuna%27s_%22Friendly_Epistle_Translated_By_Heinrich_Wenzel,_Ph.D.) | Heinrich Wenzel (1886) | Public Domain |
| bo-shared-016 | [The Prayer of Good Conduct](https://84000.co/translation/toh1095) | Peter Alan Roberts, for 84000 | CC BY-NC-ND 3.0 |
| bo-shared-017 | [The Display of the Pure Land of Sukhāvatī](https://84000.co/translation/toh115) | Sakya Pandita Translation Group, for 84000 | CC BY-NC-ND 3.0 |

## Questions for the Tibetan reader

- **bo-shared-004, Not harming living beings:** Who guards whom? The Tibetan དེ་ལ་མི་མ་ཡིན་པ་རྣམས་ཀྱང་སྲུང་བ་དང seems to say that non-human beings guard the person. The 84000 translation says that the person guards non-human beings.
- **bo-shared-007, Mind comes first:** The image of the wheel that cuts the head is in this Tibetan text. The Pali Dhammapada has a cart wheel that follows the ox. A translation that gives the Pali image has not followed this source.
- **bo-shared-010, Bodhicitta:** The subject of the second verse is not named. The unit gives it as the mind of awakening. Should a translation that says "the one who" also count as correct?
- **bo-shared-011, Helping others:** The Lotsawa House translation adds "a lamp for those who wish for light". The Derge text of verse 19 has no lamp, so there is no unit for it. Do other editions have it?
