# Shared Tibetan passages, for translation into 17 languages

One set of short Tibetan passages on the main Buddhist topics. `build.py` makes one draft data set per target language from it (`drafts/bo-<language>/`).

The sets stay in `drafts/`, not in `data/`, so that the public State of AI page does not count them as finished data.

**Status: draft.** An AI (Claude) chose the passages and drafted the meaning units from the Tibetan. A person who reads classical Tibetan must check every item before the set becomes `v1` (rules: [AUTHORING.md](../../data/bo-fr/AUTHORING.md)). Nothing here goes on a leaderboard yet.

- `passages.json`: the Tibetan text, the edition and the meaning units.
- `languages.json`: the 17 target languages and links to published translations.
- `python3 build.py` writes the data sets. `python3 build.py --check` checks them.

## Passages

| Id | Topic | Derge | Title | Folio | Units |
| --- | --- | --- | --- | --- | --- |
| bo-shared-001 | The four noble truths | D31 | ཆོས་ཀྱི་འཁོར་ལོ་རབ་ཏུ་བསྐོར་བའི་མདོ། | 181a.1-181a.4 | 12 |
| bo-shared-002 | Dependent arising | D210 | འཕགས་པ་སཱ་ལུའི་ལྗང་པ་ཞེས་བྱ་བ་ཐེག་པ་ཆེན་པོའི་མདོ། | 116a.7-116b.2 | 14 |
| bo-shared-003 | Impermanence and karma | D318 | འཕགས་པ་དོན་རྒྱས་པ་ཞེས་བྱ་བའི་ཆོས་ཀྱི་རྣམ་གྲངས། | 192a.3-192a.5 | 8 |
| bo-shared-004 | Loving-kindness | D36 | བྱམས་པ་བསྒོམ་པའི་མདོ། | 270a.4-270a.6 | 12 |
| bo-shared-005 | Ethics for lay people | D43 | བཀྲ་ཤིས་ཆེན་པོའི་མདོ། | 283b.2-283b.5 | 15 |
| bo-shared-006 | The teaching in brief | D326 | ཆེད་དུ་བརྗོད་པའི་ཚོམས། | 236a.4 | 4 |
| bo-shared-007 | Mind comes first | D326 | ཆེད་དུ་བརྗོད་པའི་ཚོམས། | 243b.7-244a.2 | 7 |
| bo-shared-008 | Emptiness | D21 | བཅོམ་ལྡན་འདས་མ་ཤེས་རབ་ཀྱི་ཕ་རོལ་ཏུ་ཕྱིན་པའི་སྙིང་པོ། | 145a.5-145a.6 | 10 |
| bo-shared-009 | Impermanence | D16 | འཕགས་པ་ཤེས་རབ་ཀྱི་ཕ་རོལ་ཏུ་ཕྱིན་པ་རྡོ་རྗེ་གཅོད་པ་ཞེས་བྱ་བ་ཐེག་པ་ཆེན་པོའི་མདོ། | 132b.5-132b.6 | 10 |
| bo-shared-010 | Bodhicitta | D3871 | བྱང་ཆུབ་སེམས་དཔའི་སྤྱོད་པ་ལ་འཇུག་པ། | 3a.5-3a.7 | 9 |
| bo-shared-011 | Exchanging oneself and others | D3871 | བྱང་ཆུབ་སེམས་དཔའི་སྤྱོད་པ་ལ་འཇུག་པ། | 28b.3-28b.4 | 9 |
| bo-shared-012 | Stages of the path | D3947 | བྱང་ཆུབ་ལམ་གྱི་སྒྲོན་མ། | 238a.7-238b.3 | 9 |
| bo-shared-013 | Buddha-nature | D4024 | ཐེག་པ་ཆེན་པོ་རྒྱུད་བླ་མའི་བསྟན་བཅོས། | 56a.2-56a.3 | 4 |
| bo-shared-014 | The six perfections | D4182 | བཤེས་པའི་སྤྲིང་ཡིག | 41a.3 | 7 |
| bo-shared-015 | The eight worldly concerns | D4182 | བཤེས་པའི་སྤྲིང་ཡིག | 42a.3 | 8 |
| bo-shared-016 | Confession and rejoicing | D44 | འཕགས་པ་བཟང་པོ་སྤྱོད་པའི་སྨོན་ལམ། | 359a.5-359a.7 | 8 |
| bo-shared-017 | The Pure Land | D115 | འཕགས་པ་བདེ་བ་ཅན་གྱི་བཀོད་པ་ཞེས་བྱ་བ་ཐེག་པ་ཆེན་པོའི་མདོ། | 196a.4-196a.5 | 6 |

The text comes from the Esukhia e-texts of the [Derge Kangyur](https://github.com/Esukhia/derge-kangyur) and [Derge Tengyur](https://github.com/Esukhia/derge-tengyur) (Public Domain). We removed page and line numbers. Where the e-text gives an original and a corrected spelling, we use the corrected one.

There is no Vajrayana passage yet. Some of those texts are only for people who have received permission from a teacher, so a person must choose them.

## Questions for the Tibetan reader

- **bo-shared-001, The four noble truths:** The Tibetan has གྲོལ་བ་ལ་ཞུམ་པ་མེད་པ, literally "no shrinking from release". The Pali has "analayo", no clinging. No unit covers this phrase yet. Should one?
- **bo-shared-003, Impermanence and karma:** Is ལས་བརྟན་པར་བྱ་བ to be read as རྟེན་པར་བྱ་བ, "to be relied on"? The unit follows that reading.
- **bo-shared-004, Loving-kindness:** Who or what does ཆེས་ཆེར་བག་ཡོད་པར་བྱས་པས, "by being very careful", refer to? No unit covers it yet.
- **bo-shared-005, Ethics for lay people:** བདེན་དང་ལག་པའི་བཟོ, "truth and handicraft": the Pali has "learning and craft". No unit covers བདེན yet. Also check མཆོད་ལ་མཆོད་པའི་ལན་བྱ་བ and བདག་ཉིད་མཆོག་གི་སྨོན་ལམ་བྱ.
- **bo-shared-007, Mind comes first:** The image of the wheel that cuts the head is in this Tibetan text. The Pali Dhammapada has a cart wheel that follows the ox. A translation that gives the Pali image has not followed this source.
- **bo-shared-010, Bodhicitta:** The subject of the second verse is not named. The unit gives it as the mind of awakening. Should a translation that says "the one who" also count as correct?
