# השמרן: translation log

What we learn from each translation, so the next one is better. The daily run reads this before translating
and adds an entry after each essay (see `pipeline/TRANSLATION.md`). This repo is public: no names of private
people, no secrets.

Settled terms move to `pipeline/glossary.json`; mark the entry `→ glossary` when they do.

## How to write an entry
```
### YYYY-MM-DD · <slug>
- Term: <English> → <Hebrew>. Why: <reason>. [→ glossary]
- Title: chose ״...״ over ״...״, ״...״. Why: ...
- Caught in pass 2/3: <what pass 1 got wrong> → <fix>.
- Hard call: <idiom / reference / irony> → <how it was handled>.
- Correction (Hadar, date): "<verbatim>". Rule: <what to do from now on>.
- Open question: <anything Hadar should settle>.
```

## Terms under watch (not yet in the glossary)
| English | Hebrew used | Where | Status |
|---|---|---|---|
| MAGA | MAGA (Latin script, as in Hebrew press) | Smith, 2026-10-21 | used once |
| ICE (US immigration agency) | ICE | Smith, 2026-10-21 | used once; consider a first-use gloss: רשות ההגירה והמכס |
| American Moment (organization) | אמריקן מומנט in the subtitle, American Moment in the body | Smith, 2026-10-21 | inconsistent: settle one form (proposed: Hebrew transliteration, Latin in parentheses the first time) |
| remigration | remigration (Latin) | Murray, 2026-10-20 | used once; Hebrew form needed (proposed: ״רה־הגירה״) |
| Robert's Rules of Order | Robert's Rules of Order (Latin) | Greer, 2023-03-30 | used once; proposed: ״כללי הנוהל של רוברט״ (Robert's Rules of Order) |
| last hurrah | שירת הברבור | McCarthy, 2026-10-27 | used once |
| cohabitation (president vs government of rival camps) | ״קוהביטציה״, glossed once as הדו־קיום הכפוי | Parish, 2026-10-25 | used once |
| confessional state | המדינה בעלת הדת הממוסדת (confessional state) | Hankins, 2026-10-20 | used once; first try ״מדינה דתית־ממוסדת״ was awkward in the plural |
| grooming gangs (UK) | כנופיות ה״גרומינג״ | Hankins, 2026-10-20 | used once; ״טיפוח״ is a calque (cultivation, beauty care) |
| statute / statutory law | חיקוק / המשפט החקוק | Johnson, 2022-04-21 | used once; ״חוק חקוק״ is a pleonasm; avoid the biblical ״חוקים״ when the contrast is with Torah |
| stated (law) vs unstated | מפורש / לא נאמר במפורש | Johnson, 2022-04-21 | used once; ״כתוב״ echoes תורה שבכתב |
| deny / block citizenship vs revoke | למנוע / לחסום אזרחות vs לשלול אזרחות | Roberts, 2026-11-01 | used once; ״לשלול״ means taking away citizenship already held |

## Entries

### 2026-10-30 · setup
- Log started. Process now has three passes: pass 1 translate, pass 2 review (2a fidelity against the English,
  2b Hebrew-only read for glossary consistency and grammar), pass 3 title (at least 3 candidates, choose, log).
- Glossary moved from TRANSLATION.md to `pipeline/glossary.json` with `avoid` variants that `qc.py` rejects.
- Seeded "Terms under watch" from the three posts translated so far.

### 2026-10-30 · תכלת corpus
- Hadar: no human step anywhere; the system stays fully automated.
- Added `pipeline/azure/` (style guide STYLE.md, index of 100 Azure/תכלת parallel essays) and
  `pipeline/azure_corpus.py` (fetch and search the pairs at run time). 33 corpus terms → glossary.
- Open question: תכלת's web text uses plain " quotes; we keep ״ ״ (same convention, proper glyph).

### 2026-10-30 · style measured against תכלת
- Our first translations vs תכלת, per 10,000 words: אך 1 vs 15, אולם 1 vs 8, אפוא 1 vs 6, ברם/הרי/ואמנם/על כן ~0 vs
  2–3; ״של״ 17% more. Lesson: our Hebrew leaned on ואולם alone and on ״של״. qc.py now checks this.
- Caught in murray-france: ״ואיזה אזהרות היו״ → ״ואילו אזהרות היו!״ (איזה is singular; plural takes אילו).
- Hard call, same essay: "pour encourager les autres" can take a Hebrew echo, ״כדי שאחרים יראו וייראו״, the
  everyday idiom that echoes ״וכל העם ישמעו ויראו״ (Deut. 17:13, checked with lookup.py source), instead of
  staying in French.

### 2026-10-30 · new tools
- `pipeline/azure/TITLES.md`: seven title moves from the 100 תכלת pairs, for pass 3.
- `pipeline/lookup.py name`: Hebrew Wikipedia spellings (ג׳ון לוק, כתבי הפדרליסט, הריטג׳ פאונדיישן). A "-" means no
  Hebrew article: transliterate, give the English in parentheses the first time, and log it.
- `pipeline/lookup.py source`: original Hebrew of a verse or passage from Sefaria, without cantillation or niqqud.

### 2026-10-30 · השילוח and American politics
- Hadar: השילוח is a secondary guide only, mainly for political terms that did not exist in תכלת's day. תכלת stays
  primary for voice. Classic-quotations bank not wanted (we rarely quote classics).
- Added 100 השילוח essays (2017–2026, 34 on the US; private project folder) and `pipeline/hashiloach_corpus.py`.
- Added `pipeline/US-POLITICS.md`: ~80 American institutions, offices, procedures and slang, each with one Hebrew
  form and one standard first-use explanation. 14 of them → glossary.
- Settled from השילוח: פוליטיקת הזהויות (14 uses, over פוליטיקת זהויות 2); ״דיפ סטייט״ glossed as מדינת צללים /
  המדינה העמוקה; הפנטגון over Wikipedia's מחומש (press usage wins).
- Open question: pro-life → ״תנועת החיים (פרו־לייף)״ proposed; Hadar may prefer another form.

### 2026-10-30 · process from research (ISO 17100, LLM-translation studies)
- New steps: translation brief; section-by-section pass 1 with a names-and-terms memory (`prepare.py`);
  independent reviewer and blind back-translator as fresh subagents (`REVIEWER.md`); fidelity check of
  paragraphs and numbers against the English in `qc.py` (`fidelity_waivers` for numbers rendered as words).
- Why: self-review misses most of a model's own errors; whole-document translation silently skips sentences;
  error scoring catches accuracy better than style, so the תכלת style measures stay.

### 2026-10-30 · audit: the new workflow run on the 7 published posts
Mohler, Rubio, Roberts, Galston, Pinkoski, Renn, Darwall, checked against today's extraction of the English by
qc.py and by fresh reviewer and back-translator subagents (REVIEWER.md). 11 major and 84 minor findings.
- Style: all 7 fail the תכלת connectives check (2.6 to 3.5 per 1,000 words, or one connective used throughout);
  Pinkoski and Renn also have too much ״של״.
- Fidelity: nothing was dropped and every number was kept. Two posts have the wrong meaning in places:
  - Pinkoski P23, ״העולם חב לאמריקה את תביעתה להגמוניה״ for "America owes the world her assertion of global
    hegemony" (reversed).
  - Rubio, the paragraph ״כבר יש סימנים לכך.״ has no source; and the byline puts the speech on the Pnyx (גבעת
    הפניקס), which the source does not say.
- Word errors caught: ״הצטדקות בשם היטלר״ for apologism (→ סנגוריה), ״אוהדתו״ for sympathy (→ אהדתו),
  ״התבצרות לאומית״ for national self-assertion (→ תביעת העוצמה הלאומית), ״הליברל לדוגמה״ for token liberal
  (→ הליברל התורן), ״אלגיה להילבילי״ for Hillbilly Elegy. → glossary [Corrected 2026-10-30: ״אמריקה השנייה״ is only the Hebrew Wikipedia article title; no Hebrew edition was found, so the literal title with the English in parentheses stands.]
- Byline: ״מאת ר׳ אלברט מוהלר״ made a Baptist leader a rabbi. Rule: never write an English initial R. as ר׳; drop
  the initial or spell it out.
- Names: several spellings differed from Hebrew Wikipedia (קת׳י הוקול, אית׳קה, קאי פאי for Chi Phi,
  למברט וילסון, אריק פוגלין). Rule: every name goes through `lookup.py name`.
- Title: ״אמריקה ואפס הפליטות: כמעט״ failed the blind back-translation ("almost" read as falling short, not
  as a narrow escape). Better: ״אפס פליטות נטו: אמריקה ניצלה בעור שיניה״.
- Allusion lost: Pinkoski's "the greatest story ever told" is a film title about Jesus, not a phrase; say so or
  echo it.
- Source cleaning: today's extraction of WORLD and UnHerd pages included hundreds of reader comments, and the WSJ
  PDF included reprint boilerplate. `prepare.essay()` now cuts the page at the end of the essay.

### 2026-10-30 · השילוח pairs and the Dicta grammar layer
- The terminology bank gained 5 English–Hebrew pairs from השילוח: Levin "Taking the Long Way" and Scruton "The
  Good of Government" (First Things, 2014), "Transgender Conformity" (First Things, 2016), Continetti "The Trump
  Revolution" (Free Beacon, 2016), Haivry and Hazony "What Is Conservatism?" (American Affairs, 2017). About 20
  more השילוח translations exist, but their Mosaic and Commentary originals are behind paywalls, so they were left out.
- From the השילוח translator's notes: Burke's "little platoons" is ״המחלקות הקטנות״ (gloss it on first use);
  "government" in general is ממשל or ממשלה, and "administration" is one president's ממשל. → glossary
- `grammar.py` (DictaBERT) now lists agreement clashes for the reviewer, as an optional extra layer. It found the
  planted errors ״הממשלה החליטו״ and ״שלוש ספרים״ and none in the Murray post. It does not yet catch every
  adjective error (״החלטה חשוב״ was missed), so the reviewer's own grammar read stays.

### 2026-10-30 · Kohelet bank (fourth guide, legal and policy terms)
- 72 English–Hebrew pairs from the Kohelet Policy Forum, verified before adding: 71 linked as translations by the
  site itself, 1 matched by author and numbers; 32 more candidates were rejected (summaries, abridged versions,
  mismatched lengths or numbers). Most were written in Hebrew first, so they settle term pairs, not style.
- Misgav (210 pairs) and JISS (509 pairs) added to the fourth guide, searched with `policy_corpus.py`. JISS pairs
  are linked as translations by the site; Misgav pairs were matched by date, author and numbers, and their
  openings read side by side (37 of 247 rejected). Example of what it settles: "campaign between the wars" =
  המערכה בין המלחמות (מב״ם).

### 2026-10-30 · תכלת bank grown from 100 to 224 pairs
- Crawled every article page on both sites (467 Azure, 514 תכלת with text) and matched them by issue, length,
  shared numbers, shared names and known author pairs. The matcher found all 100 existing pairs with no
  conflicts; 124 new pairs were kept after reading both openings side by side (wrong matches and letters
  printed under one heading in one magazine only were dropped). About 200 more תכלת essays exist only as PDFs.
- The new pairs include many shorter pieces (reviews, columns, 1,000–3,000 words). With them, the rule "at least
  one different connective per 150 words, up to 10" failed real תכלת prose 17% of the time. It is now one per
  200 words, up to 8 (the 5th percentile of the 224); 200 of 224 תכלת essays pass the whole style check.

### 2026-10-30 · INSS added to the fourth guide (1,201 pairs)
- INSS has no public API for publications, but its English and Hebrew sitemaps share 1,474 slugs. Both versions
  of each were downloaded and checked (length, paragraph structure, shared numbers and their order); 1,201 kept.
  Mostly security research, written in Hebrew first. Example: "Campaign between Wars" = המערכה בין המלחמות (מב״ם),
  the same as Misgav and JISS.

### 2026-10-30 · retranslation of the 8 earlier posts, and what it taught
The 8 posts translated 5–21 Oct (Mohler, Rubio, Roberts, Galston, Pinkoski, Renn, Darwall, Smith) were retranslated
from scratch with the current workflow and compared blind (the judging editor did not know which was which).
The new version won all 8 (4 by a large margin, 4 clearly), and 186 of 227 paragraph-level differences favoured
it. All 8 new versions pass qc; all 8 old ones fail it. Argument connectives went from 2.6–6.6 to 6.2–14.5 per
1,000 words. About a dozen wins came from answers already in this log; without them the new version still wins
every essay, and Smith (never audited) improved as much as any.
- Where the old version was still better: construct forms and Hebrew words over ״של״ and loanwords
  (״קמפוסי העילית״, ״אסון״), the maqaf in compound names. → TRANSLATION.md
- Still going wrong in new drafts: הסכם for treaty where the argument turns on it (Darwall); אולי for "might well"
  and for a concessive "may"; an added אפוא or ואמנם; יום הזיכרון for 11 November (both old and new first drafts);
  ״בשלום״ for "win the peace"; a rape allegation stated as fact in a tweet hook; paraphrase in quotation marks.
  → TRANSLATION.md rules, glossary
- Process gaps: the reviewer graded everything minor (0 majors in 92 findings) because "major" was undefined; 5
  of 8 back-translations were stale after the titles and quotes changed; two fixes introduced new errors.
  → REVIEWER.md (severity, argument-critical terms, fix check, rerun), qc.py (stale back-translation fails,
  titles over 8 words warn)
- Correction: ״אמריקה השנייה״ is not a Hebrew edition of Hillbilly Elegy (only the Wikipedia article title). The
  glossary entry was removed; glossary entries now record their evidence.
- Open question for Hadar: when Hebrew Wikipedia and common press usage differ on a name (למברט/למבר, הנערים/הבנים
  הגאים, ארון/אהרון), which wins? US-POLITICS.md already says the press form wins for American terms.
Full report: reports/retranslation-evaluation-2026-10-30.md in the project folder.
- Hadar settled both open questions (2026-10-30): when Hebrew Wikipedia and the press spell a name differently,
  Hebrew Wikipedia wins; when the essay's page has no author bio, the post has none, and no one goes looking for
  one elsewhere. → TRANSLATION.md

## 2026-10-30 · In-depth writing guide (STYLE.md rewritten)
Hadar asked for an in-depth style guide covering every aspect of writing, drawn from the 224 תכלת pairs and from
what translation guides for AI should contain. STYLE.md is now a 20-section guide measured on the 224 Hebrew
essays (54,070 sentences). New findings that correct the old guide:
- תכלת's sentences average 22 words (median 19), not 16, and vary widely: about 11% are 8 words or fewer and 7.5%
  are 40 or more. Hebrew sentences are a quarter shorter than the English ones of the same essays (21 against 28).
- Our eight retranslations drift from תכלת in six measurable ways: ״ואולם״ five times too often and no ״אבל״;
  ״כי״ almost never; present-tense ״אינו/אין״ too rare; ״ביותר״ and ״עצמו״ twice as often; sentences too even.
  qc now warns on each.
- תכלת writes ״ספרו״, never ״הספר שלו״; ״בידי״ for a person agent more than ״על ידי״; ״אף ש״ over ״למרות ש״;
  ״כדי ל״ over ״על מנת ל״; ״אמריקני״ (1,431) over ״אמריקאי״ (5) → glossary; ״תכנית״ and ״מרס״.
- Calques that qc now fails: בסופו של יום, לשחק תפקיד, לעשות שכל / עושה שכל, לעשות הבדל, על בסיס יומי.
  Jargon loanwords that it warns on: נרטיב, אג׳נדה, קונספט, דיסקורס, פרובלמטי, פרקטי.

### 2026-10-31 · 2026-10-27-mccarthy-brazil-and-venezuela-face-a-tough-road-back-to-sanity
- Term: lawfare → ״לוחמה משפטית״ (in quotation marks on first use). Why: the established Hebrew press form. → glossary
- Term: legitimate opposition → ״אופוזיציה לגיטימית״; the essay's argument turns on it, kept the same throughout. → glossary
- Term: leftist (noun) → ״איש השמאל״ / ״אנשי השמאל״, and "leftist incumbent" → ״הנשיא המכהן מן השמאל״. Why:
  ״שמאלן״ is slangy and pejorative in Hebrew, which the author's neutral usage is not. → glossary (avoid ״שמאלן״)
- Term: token protest → ״מחאה סמלית״, not ״מחאה לשם מחאה״ (which adds a sneer that isn't there).
- Title: chose ״ברזיל וונצואלה: מבחן האופוזיציה הלגיטימית״ over ״...הדרך הקשה חזרה לשפיות״ (a literal calque of the
  English headline), ״שירת הברבור של לולה״, ״השמאל הלטיני ויריביו״. Why: it names the essay's actual test. The reviewer agreed.
- Caught in pass 2 (major): P15 "Charging Machado would be a convenient way" was rendered as a past fact (״הייתה״),
  which states an allegation as having happened → conditional ״אם תואשם... תהיה זו״. Watch the tense of English
  "would" in hypotheticals.
- Caught in pass 2 (major): "go down in history" became ״להיזכר בהיסטוריה״ (= to recall history) → ״להיכנס לדברי הימים״.
- Caught in the fix check: ״אילו״ with future-tense verbs is ungrammatical (אילו takes past: אילו הואשמה... הייתה); a
  reviewer-suggested gloss (״העומדת בראש התביעה שלה״) added words not in the English, so it was dropped.
- Hard call: "last hurrah" → ״שירת הברבור״ (Hebrew has no exact equivalent; the swan song keeps the sense of a final act).

### 2026-11-01 · 2026-10-25-parish-poland-divided-how-politics-became-a-struggle-between-two-nations
- Term: polarisation → ״קיטוב״; affective → ״רגשי״. opponent vs enemy → ״יריב״ / ״אויב״, and "distinction" → ״ההבחנה״
  every time (the closing argument turns on it; pass 1 mixed ״ההבדל״ and ״ההבחנה״).
- Term: capture (institutions) → ״להשתלט על״ on both sides of the mirror claim; pass 1 split it into ״להשתלט״ / ״נשבו״,
  which broke the symmetry the argument rests on.
- Names (Hebrew Wikipedia): המצע האזרחי (Civic Platform, masculine: ״המצע... נעשה״), רפאל צ׳אסקובסקי, טבח קאטין, בית המשפט
  החוקתי (Constitutional Tribunal), שיחות ״השולחן העגול״.
- Title: chose ״פולין מול פולין: הפוליטיקה כמאבק בין שתי אומות״ over the literal ״פולין המפולגת...״, ״בין יריב לאויב: הפילוג
  הפולני״, ״שתי היסטוריות של פולין״. Why: the antithesis is the essay's thesis in two words.
- Caught in pass 2 (major): "This suggests that" → ״מכאן ש״ made a hedged inference a firm conclusion (→ ״הדבר מרמז ש״);
  "hardened into" → ״התקשו״ reads as "had difficulty" (→ ״התקבעו״). Pass 1 also dropped "appeared to", "helps explain",
  "precisely", "comfortably": hedges and intensifiers keep being lost.
- Hard call: "constitutional DEFCON 1" → ״כוננות חוקתית עליונה״.
- Style: ״אפוא״ ran 9 times in 2,800 words; varied with לפיכך / על כן / מכאן ש. Sentence spread warning left (measured voice).

### 2026-11-01 · 2026-10-20-hankins-a-muslim-answer-to-muslim-immigration
- Term: free exercise / public exercise (of religion) → ״חופש קיום הדת״ (in running text) and ׳קיום חופשי׳ / ׳קיום פומבי׳ (the paired distinction). Pass 1 used
  ״חופש הפולחן״ for the First Amendment right, so the essay's final distinction lost its anchor (major). Keep
  ״חופש הפולחן״ only for "freedom of worship". → glossary
- Term: confessional state → ״המדינה בעלת הדת הממוסדת (confessional state)״; establishment (of religion) → ״כינון דת״.
- Term: "at the state level" (US) → ״ברמת מדינות הברית״; ״ברמת המדינה״ reads as nationwide and blurs state vs federal (major).
- Caught in pass 2 (major): "the British Commonwealth" as a source for the Founders is Cromwell's republic → ״חבר העמים של
  אנגליה״, not ״הקהילייה הבריטית״ (an anachronism). Check "Commonwealth" by period every time.
- Caught in pass 2 (major): in a hard-hitting essay pass 1 sharpened claims: "intimidation" → ״הטלת אימה״ (→ ״הפחדת״),
  "disruptive" → ״הרסני״ (→ ״מטלטל״), "construe as" → ״כאילו״ (implies pretense; → ״כך ש״). Keep the author's exact strength.
- Title: chose ״הלקח המלזי: תשובה מוסלמית להגירה מוסלמית״ (topic: angle, keeping the original's parallel) over the bare
  literal title, ״מה שכשר לאסלאם״ (opaque alone) and a 10-word option.
- Hard call: "sauce for the Islamic goose ... Christian gander" → ״מה שכשר לאסלאם יוכשר, בהתאמות, גם לנצרות״; Arnold's
  "ignorant armies clash by night" woven in without quotation marks (unattributed in the English too).
- QC fail, fixed once: 4.0 argument connectives per 1,000 (min 5). Pass 1 rendered "nevertheless", "yet", "but here as
  elsewhere" as ״בכל זאת״ / ״ואף על פי כן״ / ״אבל״, which do not count and are flatter than תכלת's ״עם זאת״, ״אולם״, ״אך״.
  Reach for the listed connectives where the English has the joint.

## 2026-11-01 · Israel Hayom bank (fourth guide)
19 Israel Hayom columns written in Hebrew, each with the paper's own English translation (Eyal Zisser 15, Dror
Eydar 3, Amnon Lord 1; Aug–Oct 2026), added as `policy_corpus.py --bank israelhayom`. They show how current
Israeli political and security Hebrew is rendered in English (Iran, Hezbollah, the Gulf, the elections). 10
candidates were left out: Amit Segal's English columns are condensed rewrites, not translations, and three long
Eydar essays were restructured in English. Newspaper Hebrew: vocabulary only, never register.

### 2026-11-02 · 2026-10-20-paul-lgbtq-is-far-from-dead
- Term: LGB vs LGBTQ → ״הומואים, לסביות או ביסקסואלים״ / ״הזהות ההומוסקסואלית והביסקסואלית״ for LGB survey figures;
  ״להט״ב״ only where the English has LGBTQ. Pass 1 used ״להט״ב״ for both, which put trans and queer people into data
  that measures only sexual orientation.
- Term: non-heterosexual(ity) → ״לא־הטרוסקסואלי״ / ״אי־הטרוסקסואליות״; social contagion → ״הדבקה חברתית״; plateau →
  ״התייצבות״; genderfluid → ״זרימה מגדרית״ (ג׳נדר־פלואיד; ״גמישות מגדרית״ is gender nonconformity); prep school → ״פנימייה פרטית המכינה לקולג׳״.
- Title: chose ״מוקדם להספיד את הזהות הלהט״בית״ over the calque ״הלהט״ב רחוק ממוות״, ״נולדו כך? הזהות המינית כגל חברתי״,
  ״הגל הלהט״בי עוד לא נסוג״. Why: a Hebrew idiom that says what "far from dead" says.
- Caught in pass 2 (major): "political as well as social" → ״פוליטיות לא פחות משהן חברתיות״ ranked the two and sharpened
  the claim (→ ״חברתיות וגם פוליטיות״); it was also tweet quote 1.
- Caught in pass 2 (major): the subtitle stated the decline as a fact for all young Americans; the essay limits it to high
  schoolers and young men and says young women are at a record. A Hebrew subtitle needs the same fidelity check as the body.
- Style: age ranges and statistics in digits (בני 18–24), not words; ״לשיא של כל הזמנים״ and ״עושה קאמבק״ are calques/slang.
- Skipped this run: Catholic Herald (Vance on immigration), registration wall after three paragraphs → paywalled.

### 2026-11-03 · 2026-09-01-mccarthy-iceland-puts-the-freeze-on-brussels-ever-closer-union
- Term: ever closer union → ״איחוד הדוק מתמיד״; single market → ״השוק האחיד״; EEA → ״האזור הכלכלי האירופי״ (Hebrew
  Wikipedia); accession / enlargement → ״הצטרפות״ / ״התרחבות״; absorption → ״היבלעות״; accountable → ״נותן דין וחשבון״
  (kept the same in P7, P19, P21); Project Fear → ״פרויקט הפחד״, glossed once ״המוכר מימי הברקזיט״.
- Title: chose ״איסלנד מקפיאה את ״האיחוד ההדוק מתמיד״ של בריסל״ (keeps the freeze pun) over ״הכתף הקרה של איסלנד״,
  ״איסלנד אומרת לא לבריסל״, ״אירופה של אומות: הלקח מרייקיאוויק״.
- Caught in pass 2 (major): "the sovereignty and regulatory costs" → ״מחירי הריבונות״ reads as the cost of having
  sovereignty, the opposite of the point (the cost to sovereignty) → ״המחיר בריבונות ובנטל הרגולטורי״. It was also a
  tweet quote; the blind back-translation exposed it. Watch noun + ״מחיר״ constructions.
- Hard call: Washington Times print had a sidebar table spliced into P8; rebuilt the sentence from the two halves.
- Skipped this run: Mohler, "Islam vs. America" (Daily Wire via NatCon PDF): the PDF is a browser print whose sticky
  header hides one line on page 4, so a sentence is lost; the Daily Wire page is behind a login. Marked failed.
- Resolved 6 Nov (Hadar): Heritage Foundation = ״קרן הריטג׳״, as in US-POLITICS.md, not Wikipedia's ״הריטג׳ פאונדיישן״.
  The Wikipedia-spelling rule is for people's names, not established Hebrew names of institutions. Iceland bio fixed.

### 2026-11-07 · 2026-04-25-wegmann-why-tucker-carlson-is-turning-on-donald-trump
- Source: a WSJ news feature that NatCon hosts as a PDF of a web capture; comments, newsletter box and "Further Reading" dropped. A news
  report, so the register is plainer than an essay; the connectives came from the English joints (אמנם... אך, כלומר, אלא).
- Term: neoconservatives → ״הניאו־שמרנים״; regime change → ״החלפת משטרים״; anti-interventionism → ״התנגדות להתערבות צבאית בחו״ל״;
  "no new wars" → ״לא עוד מלחמות חדשות״; America First → ״אמריקה תחילה״, feminine throughout (״פירושה״, ״לדחות אותה״).
- Term: Resolute Desk → ״שולחן הרזולוט, שולחן העבודה של הנשיא״ (Wikipedia name means nothing alone); WASP explained by the text's own
  next sentence (״לבן, אנגלו־סקסי ופרוטסטנטי״).
- Title: chose ״מדוע טאקר קרלסון יצא נגד טראמפ״ (close) over ״טאקר קרלסון: ״אני מרגיש נבגד״״ (nested quote marks in a title),
  ״מאיש סוד לגולה״, ״קרלסון נגד טראמפ: הקרע על איראן״. The subtitle carries ״אני מרגיש נבגד״.
- Caught in pass 2 (major): tweet quote 1 put the reporter's paraphrase ("If America First is the gut instinct... Carlson said") inside
  Carlson's quotation marks, joined by [...]. Rule: a tweet quote may only join words inside the same speaker's quotation; the frame goes
  in the hook. The fix-check then caught that ״לדחות אותה״ had no referent inside the quote → ״לדחות את [׳אמריקה תחילה׳]״.
- Caught in pass 2 (minor, recurring kind): ״השיב לשיחות״ for "fielding calls" (received, not returned); ״מעצמות זרות״ for "foreign powers"
  in a vague smear (→ ״גורמים זרים״); ״עצוב ומשלים״ needs ״עם המצב״; ״הנחתי שהוא כן״ reads as "yes" (→ ״מתכוון לדבריו״).
- Pass 1 error caught by me before review: ״האיש שעזר לו להפוך לנשיא״ reversed who helped whom. Check the subject of every ״ש־״ clause
  after a name.

### 2026-11-07 · 2022-04-21-johnson-will-we-ever-actually-bother-with-biblical-law
- A Christian scholar writing to Christians (a Theopolis "conversation" reply). Kept his ״אנו״ as Christians; Bible references in
  Hebrew-Bible numbering (English Exod 22:1–3 = שמות כא, לז – כב, ב) with fidelity waivers; Lev 19:17 quoted from the original.
- Term: "keep the torah like you keep a garden or keep sheep" works natively in Hebrew (שמר); "break" a law → ״לשבור״, in quotation
  marks, so the garden/sheep joke survives ("Can you break a garden?"). teachings of Jesus → ״משנתו של ישו״, so it does not clash with ״תורה״.
- Title: chose ״שומרים תורה כמו ששומרים גן״ (the essay's central image) over the close ״האם נטרח אי־פעם לעסוק באמת במשפט המקראי?״,
  ״התורה אינה ספר חוקים״, ״הנוצרים והתורה: החזון שהוחמץ״.
- Caught in pass 2 (major): tweet 2 called Henri Frankfort ״ההיסטוריון״; he was an archaeologist and Assyriologist, and the source cites
  "Frankfort et al." Rule: a tweet hook describes a person only as the essay or an undisputed fact does.
- Caught in pass 2 (minor): the subtitle said "his fellow believers" where the essay says "many (possibly most?)"; ״הוערכו... על פי חוק״
  read as statute, the category the essay rejects (→ ״הועמדו חיי אדם, מבחינה משפטית, מעל הרכוש״); concessive "We may all roll our
  eyes, but" rendered as a hedge ״אולי״ (→ ״אמנם... אבל״); "let us be real" is "realistic", not ״כנים״.
- QC: English bibliographic notes fail the untranslated-paragraph check. Render notes in Hebrew form (author, translated title in italics,
  English short title, place and publisher in Hebrew, ״עמ׳״).

### 2026-11-07 · 2026-11-01-roberts-giorgia-meloni-threatens-to-remove-right-to-citizenship-from-rioting-teens
- A news report with critical framing (hard-right, post-fascist roots); kept exactly: ״הימין הקשה״ for hard-right, ״הימין הקיצוני״ for
  far-right, never merged.
- Caught in pass 2 (major): title ״לשלול אזרחות״ reads as revoking citizenship already held; the teens are not citizens yet and the bill
  blocks their path, while revocation is a separate measure in the same bill → ״למנוע אזרחות״.
- Caught in pass 2 (major): closing line "security had always been a priority" → ״בראש סדר העדיפויות״ sharpened it (→ ״בין העדיפויות״).
- Hard call: the source says the 17 October riots were "earlier this month" in a piece dated 1 November; wrote ״באוקטובר״.
- Names: Beccaria → ״בקאריה״ (Hebrew Wikipedia, Cesare Beccaria); the League → ״מפלגת הליגה״; ANSA, ASGI, YouTrend/AGI in Latin.

### 2026-11-08 · 2026-11-01-keeperman-midterms-zombie-gop-tucker-problem
- Source: a long X article (Jonathan Keeperman, two days before the 3 Nov 2026 midterms), listed on the NatCon essays page; it extracted
  cleanly, with one lead image. The X profile line (publisher and podcast links) is not an essay bio, so no bio.
- Term: Zombie GOP → ״המפלגה הרפובליקנית הזומבית״ throughout (״הרפובליקניות הזומבית״ for "Zombie Republicanism"); Vanceguard →
  ״הוואנסגארד״ glossed once as Vance + ״אוונגרד״, and "vanguard movements" later → ״תנועות ׳אוונגרד׳״ to keep the echo (not ״תנועות חלוץ״,
  which evokes Zionist youth movements); Tech Right → ״ימין הטק״; degrowth → ״הנסיגה מן הצמיחה״ (degrowth), not ״צמיחה שלילית״ (recession);
  NGO complex → ״תעשיית הארגונים הלא־ממשלתיים״, not ״ארגוני החברה האזרחית״ (positive in Israel); Never Trumpers → ״מתנגדי טראמפ המושבעים״.
- Term: nationalism/nationalist → לאומיות/לאומי, never לאומן (chauvinist). → glossary
- Caught in pass 2 (major): ״לאומנים / לאומן / מרד לאומני״ for the same camp the author calls לאומי elsewhere; ״מדוע מחק טראמפ את הפרויקט
  שלו״ read as Trump's own project (it was the old guard's; the first fix ״שלו עצמו״ made it worse, the fix-check caught it → ״שלהם״);
  "institutional reckoning" → ״חשבון הנפש״ (introspection) instead of ״התחשבנות עם המוסדות״.
- Caught in pass 2 (minor, recurring kinds): ״התגיירו ללאומיות״ (conversion to Judaism only) → ״חזרו בתשובה אל הלאומיות״; ״בידי היהודים״
  generalised "by Jews" → ״בידי יהודים״; ״מאבק בעלייה״ calque; ״הספסל שלה אינו עמוק״ sports calque → ״אין לה עתודה של ממש״; dropped
  hedges ("some of", "might portend", "really"); ואולם 11 times → varied with אבל, אך, ברם, עם זאת, אלא ש.
- Hard call: "retarded" in the closing polemic → ״מטומטמים״ (keeps the insult, without a slur about disability).
- Title: chose ״אחרי טראמפ: הזומבים, טאקר והמאבק על הירושה״ (topic: angle) over ״בחירות האמצע, המפלגה הזומבית ובעיית טאקר״ (close, dated
  by the election) and ״הטראמפיזם גווע, הזומבים מתעוררים״; the subtitle decodes ״הזומבים״.
- Correction (Hadar, 2026-11-08): "״המחנה הלאומי״: best" (asked for alternatives to ״אנשי הלאומיות״). Rule: the nationalists as a camp or people
  = ״המחנה הלאומי״; the adjective stays לאומי; never לאומן. Applied to this post. → glossary
- Correction (Hadar, 2026-11-08): "second best: הימין הלאומי". Rule: ״הימין הלאומי״ is the alternative to ״המחנה הלאומי״.
- Correction (Hadar, 2026-11-08): "third best: ״השמרנים הלאומיים״". Rule: third choice, fits where NatCon people are meant.

### 2026-11-13 · 2026-10-30-duggan-inside-the-roman-mind
- Source: First Things book review of Robert Harris, *Agrippa*, read alongside Tom Holland's *Dominion*. The image credit line was dropped.
- Term: Dominion → ״שררה״ (Dominion), a literal title since no Hebrew edition is confirmed, and "the new dominion" → ״השררה החדשה״ keeps the echo. Conclave film → ״עד שיצא עשן לבן״ (Wikipedia), the novel → ״קונקלבה״ (Conclave). Truce of God → ״שביתת הנשק של אלוהים״ (Wikipedia). Agrippa → ״אגריפה״ (Wikipedia), not ״אגריפס״.
- Caught in pass 2 (major): "great-nephew of Julius Caesar" → ״נכדו של אחי יוליוס קיסר״, a factual error. Fixed to ״נכד אחותו״. Kinship terms (great-nephew, grand-uncle) need checking word by word.
- Caught in pass 2 (minor): ״ההתגלות״ for "epiphany" reads as divine revelation in an essay on Christianity, so it became ״תובנתו״. ״הקיסר החדש״ for "the new Caesar" reads as "emperor". ״התנ״ך״ for a Christian's Bible became ״כתבי הקודש״. ״בשוויון נפש״ for "evenly" means indifference, so it became ״באורח מאוזן״. The fix-check then caught ״שהתנצרו״ (the knights were born Christian, so it reverted to ״הנוצרים״) and ״שעבד״ (subjugated, so ״הפך לעבדים״).
- Title: chose ״עולם בלי רחמים: בתוך התודעה הרומית״ over ״בתוך התודעה הרומית״ (too close), ״אגריפה פוגש את האבירים״ (closing reverie only) and ״לפני שהנצרות שינתה הכול״ (it states Holland's thesis as the headline).

### 2026-11-13 · 2026-11-04-purnell-the-best-and-worst-explanations-for-republicans-midterm-losses
- Source: The Federalist. The first graph ("This graph is worth 1,000 words") is not in the extracted page; the GasBuddy chart is kept. Elle → ״אל״ (as with Elle Fanning), with feminine verbs.
- Caught in pass 2 (major): the subtitle said she ranks the explanations "from worst to best". Her actual order is good, bad, better, worst, best. Rule: never describe a structure in a subtitle without checking it. Also major: ״הגירושים״ for deportations (reads as divorces). → glossary
- Caught in pass 2 (minor): ״חנינה״ for immigration amnesty → ״הסדרת מעמד גורפת״ (→ glossary). The SAVE America Act is a bill (״הצעת חוק״), not a law. Secretary of War → ״מזכיר המלחמה״ per US-POLITICS.md. ״נרטיב״ → ״מסגרת הדיון״ / ״הטענה״ / ״הגרסה״. bigots → ״בעלי הדעות הקדומות״, not ״הקנאים״. ״לא עוד מלחמות חדשות״ is redundant → ״בלי מלחמות חדשות״. Spelling: ״העניישו״ → ״הענישו״. Small numbers in prose are written in words (״שלושה מכל ארבעה״).
- Title: chose ״מדוע הפסידו הרפובליקנים? ההסברים הטובים והגרועים״ over a close rendering (too long), ״לא הגירוש, אלא איראן״ (gives away the ending) and ״מי אשם במפלת הרפובליקנים״.
- Skipped this run: The Free Press (Dougherty, "Trump Lost Because He Betrayed America First"): about 350 words, then a sign-in wall, so → paywalled.

### 2026-11-14 · 2026-11-04-mccarthy-the-twilight-of-boomer-republicanism
- Source: The Spectator (US), via the NatCon PDF of an archive.today capture. Dropped the archive header, site navigation and the
  "related articles" fragments that the PDF had spliced into the middle of P12. The author bio is on the page, so it is kept.
- Term: baby boomers → ״דור הבייבי בום״, then ״הבומרים״ (accepted loanword); "came out bust" → ״יצאו מהן פושטי רגל״ to keep boom/bust.
- Caught in pass 2 (major): "tying AI to affordability" → ״לקשור את הבינה המלאכותית ליוקר המחיה״ read as blaming AI for the high cost
  of living, the opposite of the author's advice (→ ״להציג את הבינה המלאכותית כדרך להקל על יוקר המחיה״). Rule: affordability is
  the goal of lowering the cost of living; render it so the direction is clear (״הורדת יוקר המחיה״), never bare ״יוקר המחיה״ as an object.
- Caught in pass 2 (minor): ״ברחבי הארץ״ for "across the country" means Israel (→ ״ברחבי ארצות הברית״); "war with Iran" is ״עם איראן״,
  not ״באיראן״; "marked a nation as a great power" ≠ ״הופך אומה למעצמה״; an added hedge ״כמעט״; "to be sure" ≠ ״מן הסתם״.
  The fix-check caught ״מי שדעתו צלולה״ (it broke the rhetorical question → ״מי שפוי בדעתו״) and an inline midterms gloss judged clumsy.
- Title: chose ״דמדומי הרפובליקנים של דור הבייבי בום״ (close to "twilight", the reviewer's pick) over the first draft
  ״ילדי המלחמה הקרה הפסידו את בחירות האמצע״ (moved into the subtitle), ״לא הימין החדש הובס, אלא הישן״ and ״שני טראמפים, מלחמה אחת״.

### 2026-11-14 · 2026-11-10-kotkin-the-return-of-generational-warfare
- Source: City Journal. Dropped the audio-player line, the newsletter prompt and the comment policy. No bio on the page.
- Terms: generational war ״מלחמת דורות״; forever renters ״שוכרי נצח״; Gen Z ״דור Z״ (״הזומרים״); millennials ״דור המילניום״;
  gerontocracy ״גרונטוקרטיה (שלטון זקנים)״; "Lulu Lenins" → ״הלנינים של לולולמון״ with a short gloss; Chinamaxxing ״צ׳יינה־מקסינג״.
- Caught in pass 2 (minor): the subtitle made "the young" want to confiscate boomer wealth, which the essay credits to a progressive
  movement (→ ״נמשכים לרעיון״); ״מחוששים״ is not a word; "truce" was ״שביתת נשק״ in the body but ״הפסקת האש״ in a tweet hook;
  ״חשוכת ילדים״ implies misfortune (→ ״נטולת ילדים״); book titles: Hebrew in italics, English in parentheses.
- The fix-check rejected ״בחירות האמצע לקונגרס״: these midterms included ballot measures, so the gloss narrowed the meaning.
- Names: Mamdani → ״זוהרן ממדאני״ (Hebrew Wikipedia; the draft had ״זוהראן״).
- Title: chose ״מלחמת הדורות חוזרת״ over ״שובה של מלחמת הדורות״, ״הבומרים נגד הזומרים״ and ״לא מלחמת דורות, אלא ברית דורות״.

### 2026-11-14 · 2026-11-05-dawsey-how-trump-lost-the-midterms
- Source: The Wall Street Journal news feature (Dawsey, Leary, Wise), via the NatCon PDF. Dropped 20 photo captions and credits,
  stray caption fragments, the print-edition line and the PDF footer; rejoined lines broken mid-sentence. The three bios are on
  the page; kept their first sentence each (the rest was cut off in the PDF).
- The PDF says "Sen. Darline Graham"; it is Lindsey Graham (South Carolina), rendered ״לינדזי גרהאם״.
- Caught in pass 2 (major): ״משמר הגבול״ alone is Israel's Border Police (→ ״משמר הגבול האמריקני״, agent ״סוכן״, not ״שוטר״); "decisive
  repudiation" → ״הסתייגות״ softened the lead verdict (→ ״גילויי הדחייה הנחרצים ביותר״). → glossary
- Caught in pass 2 (minor): "domestic terrorist" → ״טרוריסט מבית״, not ״מחבל מקומי״ (Israeli usage for Palestinian attackers); US
  secretaries are ״מזכיר/ת״ (Homeland Security, Defense); "gas prices" ״מחירי הבנזין״, "fuel" ״דלק״; "By May" is ״במאי״, not ״עד מאי״;
  "It was about the economy" ≠ ״בגלל הכלכלה״ (→ ״העניין היה הכלכלה״); resodding is planting turf, not ״ריצוף״; "vacillated" ≠ ״היסס״.
  Kept: italics for paraphrased thoughts, never quotation marks; every corruption claim stays ״טענות״.
- Title: chose ״לפני שבר גאון: כך הפסיד טראמפ את בחירות האמצע״ (Proverbs 16:18, from Ralph Norman's own quote) over the close
  ״כיצד הפסיד טראמפ בבחירות האמצע״, ״מאיראן ועד אולם הנשפים: שנת המפלה של טראמפ״ and ״המלחמה שהפילה את הרפובליקנים״.
- The fix-check caught: ״גילויי הדחייה... של נשיא״ read as the president rejecting (→ ״שספג נשיא״); the US-POLITICS.md first-use
  glosses for filibuster (״נאום סחבת״) and super PAC (״מגייס כסף לקמפיין״) are inaccurate for 2026 (the 60-vote rule; super PACs may
  not coordinate with campaigns), so this post uses corrected glosses. US-POLITICS.md itself should be corrected in a system change.

### 2026-11-14 · Mistake: double possessive (2026-11-01-keeperman-midterms-zombie-gop-tucker-problem)
- Correction (Hadar, 14 Nov 2026): "Keeperman article translated ״התנגדויותיי שלי״ is a redundancy". Rule: a possessive
  suffix and a ״של״ pronoun never together. Write ״התנגדויותיי״ or ״ההתנגדויות שלי״; where the English stresses "own"
  (his own version, their own losses), write ״משלו״ (״גרסה משלו״), ״בעצמו״, ״הם עצמם״, or the suffix alone. qc fails it.
- How many times we made it: 7 in 3 of our 17 posts (Keeperman 5, Wegmann 1, Purnell 1), about 1 per 3,900 Hebrew words;
  4 more in the October posts that were deleted (Rubio ״דיוקננו שלנו״, Pinkoski ״כישלונותיהם שלהם״, ״בשלמותו שלו״).
  Keeperman and Wegmann were live: fixed through state/live-fixes.json. Purnell fixed before publishing.
- The archive: professional translators do use the form, but sparingly and only for real contrast with someone else
  (״אנשיו שלו ביקשו לסקלו״ = even his own men; ״ביקרה את ממשלתה שלה״ = her own government, not another's;
  ״לזמננו שלנו״). Rates per 10,000 words: תכלת 0.8 (87 in 224 essays), השילוח 0.5, INSS 0.07, JISS 0.1, ours 2.6, three
  times תכלת. For plain "my/his own" תכלת mostly writes the suffix alone, or ״משלו״ (182 times) and ״עצמו״ forms (500+).
- Note for myself: "own" in English is usually not contrastive and needs no Hebrew word. Translate it only when the
  sentence sets the owner against someone else, and then with ״משלו״ or ״עצמו״, not a second ״של״.
- System: qc.py `double_possessive_problems`; pipeline/MISTAKE-PROTOCOL.md (new standing process for every mistake);
  pipeline/mistake_sweep.py; dud/publisher.py applies state/live-fixes.json to live posts.


### 2026-11-15 · 2026-09-25-sibarium-suicidal-compassion-meet-the-anthropic-officials
- Source: Washington Free Beacon investigative feature (Aaron Sibarium). Clean extraction; no bio on the page. Anthropic → ״אנת׳רופיק״
  (Hebrew Wikipedia); product names (Claude, ChatGPT, Fable, Opus, GPT-6) in Latin.
- Terms: AI/model welfare ״רווחת הבינה המלאכותית / רווחת המודל״; alignment ״יישור (alignment)״; regulatory capture ״שבי רגולטורי״;
  machine consciousness ״תודעת מכונה״ (not ״תודעה מכונית״, which reads as "car"); whistleblower ״מתריע״ (not ״חושף שחיתויות״);
  "digital holocaust" (lowercase) → ״השמדה דיגיטלית המונית״, since ״שואה״ means the Holocaust to an Israeli reader.
- Caught in pass 2 (major): "justified in going rogue" → ״מוצדקות אם ייצאו משליטה״ turned a deliberate act into a malfunction
  (→ ״אם ימרדו״); "rogue AI" as a state stays ״שיצאה משליטה״. The title dropped the quotation marks around "Suicidal Compassion",
  making a critic's charge our own statement. "hydrocarbon bigotry" → ״קנאות נגד פחמימנים״ reversed the phrase (→ ״קנאות פחמימנית״).
- Caught in pass 2 (minor): hedges dropped (as many as, a bit, could be); ״להעמיד לדין״ is criminal, the passage is civil liability.
  Names: Lina Khan ״לינה קאן״, Chalmers ״אוניברסיטת צ׳למרס לטכנולוגיה״ (Hebrew Wikipedia). The fix-check caught a hedge added to
  "would be" and ״עורכת״ for "author".
- Title: chose ״״חמלה אובדנית״: אנת׳רופיק ורווחת הבינה המלאכותית״ (the reviewer's pick) over the longer hook version, ״מי ישעבד את מי?״
  and ״זכויות אדם למכונה״.
- Skipped this run: Phetasy, "I Regret Being A Slut" (the URL redirects to the site's homepage, no text) → failed; WSJ editorial,
  "Passengers Defeat a Would-be Hijacker" (paywall after two paragraphs) → paywalled.

### Mistake: ״ברחבי הארץ״ for "across the country" (found 14 Nov by the reviewer in McCarthy)
- To a Hebrew reader ״הארץ״ is Israel. Swept our posts (grep of every post.json; the full mistake_sweep.py over the banks timed out
  in the daily run): 2 more, both live, Hankins (USA) and Murray (France). Fixed in post.json and through state/live-fixes.json
  (2026-11-15-hankins-1, -murray-1) → ״ברחבי ארצות הברית״, ״ברחבי צרפת״.
- Rule: name the country (״ברחבי ארצות הברית / צרפת״) whenever the country is not Israel. The bank comparison (תכלת rate) is still owed.

### 2026-11-16 · 2026-09-25-monnington-we-want-islam-for-this-country
- Reported news piece (The Federalist), mostly a speaker's quotations. Attribution kept: Farooq's words in quotes, the author's
  paraphrase unquoted, the author's claims (Muhammad, the Quran) at their own strength, "reportedly" → ״כך נמסר״.
- Caught in pass 2 (no major, 28 minor): ״צריח״ for steeple (also a minaret, in a church-to-mosque story) → ״מגדל פעמונים״;
  ״מליצי היושר הנוצרים״ for Christian apologists → ״האפולוגטים הנוצרים״; ״כנסייה של השטן״ → ״כנסיית השטן״; ״רגל רבוע״ → ״רגל
  רבועה״; ״באתר שבו עמדה כנסייה״ next to ״אתר הארגון״ read as the website → ״במקום שבו״; "the future is ours" had become ״העתיד
  שלנו״ (our future); "nationwide attention" → ״תשומת לב ארצית״ (the ״ברחבי הארץ״ trap again) → ״בכל רחבי ארצות הברית״;
  ״חזון אמריקה האסלאמית״ (a definite construct implies it exists) → ״חזון של אמריקה אסלאמית״.
- Fix-check: flagged that the new title drops Texas; kept short on purpose, the subtitle names North Texas.

### 2026-11-16 · 2026-10-20-portteus-congress-and-the-collapse-of-constitutional-republicanism
- Constitutional theory (The American Mind). Argument terms: delegation ״האצלה״, abdication ״התפטרות״, deliberation ״שקילה״,
  regime ״משטר״, constitutional republicanism ״רפובליקניות חוקתית״. The source's subheads are missing from the split English files;
  the Hebrew keeps them as ## lines.
- Caught in pass 2 (no major, 25 minor): deliberation ״השיקול״ collided with ״שיקול הדעת המעשי״ (practical judgment) and made P8 a
  near-tautology → ״השקילה״ / ״כושר השיפוט המעשי״, and a Greek gloss (פרונסיס) the English does not have was dropped; Madison's
  "a rule of action" ״כלל למעשה״ read as "in effect, a rule"; "protestations to the contrary" ״מחאותיהם״ (protests) → ״הכחשותיהם״;
  "hardened into a class" ״התקשה״ (had difficulty) → ״התקבע״; a hedge dropped ("might be ready"); a tweet quote cut words from inside
  the quotation marks without [...] (restored); book titles go in Hebrew with the English in parentheses.
- Fix-check (1 not ok): the fix for Hamilton's "prescribed rules" put ״מחייבים״ inside the quotation marks → ״כללים להסדרת החברה״
  שנקבעו.

### 2026-11-16 · 2023-02-06-stepman-two-cheers-for-milton-friedman
- A speech turned essay (The American Mind): appreciative of Friedman, then Kristol's 1972 critique as a blockquote. Argument terms:
  free market ״השוק החופשי״, school choice ״חופש הבחירה בחינוך״, government ״הממשלה״ (one ״השלטון״ fixed), the "self" ״עצמי״,
  vice ״מידות רעות״. Before review, qc made the joints explicit (5 → 10 distinct connectives) and caught ״לרעיונותיו שלו״.
- Caught in pass 2 (no major, 31 minor): Kristol's "vice" as ״חטא״ (sin) → ״מידות רעות״; ״שמאלנות / השמאלנית״ (glossary avoid
  form, pejorative) → ״השקפות שמאל / השמאלית״; ״כספך שלך״, a 2nd-person double possessive that qc does not catch (it skips a bare
  ״ך״ suffix because of words like ״דרך שלך״); ״המדינה הראשונה בארץ״ → ״בארצות הברית״ (the ״ברחבי הארץ״ trap, third run in a row);
  ״בני מיעוטים״ (an Israeli civic category) → ״מקבוצות מיעוט״; school boards are district bodies, not ״מועצות בתי הספר״; Burnham's
  managerial class ״מנהלתיים״ → ״מעמד מנהלים״; "incendiary" ״הסתה״ → ״התלהמות״; the program name keeps ״ויליאם פ׳ באקלי״ as the English has it (fix-check).
- Not fixed: ״תוכנית״ (the Academy's full spelling) and ״אי אפשר״ without maqaf, both accepted.

### Mistake: ״הארץ / בארץ / לארץ״ for America or another foreign country (17 Nov, after three daily runs in a row)
- The reviewer caught it on 14 Nov (McCarthy, ״ברחבי הארץ״) and twice on 16 Nov (Monnington ״תשומת לב ארצית״, Stepman
  ״המדינה הראשונה בארץ״). The 14 Nov fix only banned ״ברחבי הארץ״, so the other forms kept coming.
- How often we made it: a full read of all 21 posts found 15 more uses, in 5 posts: Hankins 6 (Malaysia and the US),
  Murray 4 (France), Greer 2 (the US), Parish 2 (Poland), Monnington 1 (״החוקה של הארץ הזאת״, the US). With the 2 fixed
  on 15 Nov that is 17 in 34,500 words, 4.9 per 10,000. Four of the five posts were live.
- The archive: in the 26 US-centred תכלת essays (115,000 Hebrew words) ״הארץ״ means the US once (124, ״שיכבד את הארץ
  ואת אזרחיה״), against 219 uses of ״ארצות הברית / אמריקה״: 0.09 per 10,000. Mida: once in 14,000 words (045, ״כלפי
  הארץ ותולדותיה״), against 40 names. Every other ״הארץ / בארץ״ in those essays is Israel or ״כדור הארץ״. For a country
  other than the US, תכלת writes ״הארץ״ only right after naming it, mostly with a demonstrative (171 ״בארץ זו״, Russia).
- How they render it: Mida 045 "describe this country as the 'land of the free'" → ״כשאנו מתארים את ארה״ב כ׳ארצם של
  החופשיים׳״; Mida 029 "Trump and the country survive" → ״גם הנשיא וגם המדינה שרדו אותה״; תכלת 124 "We perceive our
  country as inviolable" → ״אנו תופסים את ארצנו״; תכלת 175 "the country's housing bubble" → ״בארצות־הברית, ששורשיו
  נעוצים בבועת הנדל״ן״; תכלת 026 "nationwide protests" → ״מחאה ארצית״.
- Rule: never ״הארץ / בארץ / לארץ / מהארץ / ברחבי הארץ״ for a country other than Israel. Name the country (״ארצות
  הברית״, ״אמריקה״, ״צרפת״); in an American speaker's mouth ״ארצנו״; ״המדינה״ for a non-US country only (for the US it
  can read as "the state"). Fine: ״חוץ לארץ״, ״כדור הארץ״, ״ארץ מוסלמית״, ״בארץ זרה״, ״בארץ שבה״, ״ארץ המוצא״.
- Fixed: Monnington (queued) in post.json → ״החוקה האמריקנית״; the 14 live uses in post.json and through
  state/live-fixes.json (2026-11-17-*-haaretz-*). ״להעניק לארץ ציון״ (Hankins) is the one the new check does not catch
  (a following noun looks like a construct): the reviewer rule covers it.
- Now prevented by: qc.haaretz_problems (fails the post; a post that really means Israel lists the phrase in
  `haaretz_ok` with a reason), the same hits in hebcheck.py's list for the reviewer with a note, a line in REVIEWER.md's
  severity list, STYLE.md section 19, and the glossary entry. Tests in tests/test_qc_tweets.py.
- Correction (Hadar, 22 Nov 2026): ״בפנים הארץ״ "is not Hebrew". Fitzsimmons (live) had "Assyria contracted back to its
  inland imperial capital" as ״אל בירתה האימפריאלית שבפנים הארץ״, and on 21 Nov the check was wrongly loosened to allow it.
  The phrase appears 0 times in all the banks (תכלת, השילוח, Mida, Kohelet, Misgav, Israel Hayom); no other post has it.
  Fixed → ״שבלב היבשה״ (post.json and live-fixes 2026-11-22-fitzsimmons-haaretz-1); the exception is removed, so qc fails it
  again. Lesson: never widen a check to pass our own wording without the archive showing that wording.

### 2026-11-18 · Held: Malesic, "How I Uncovered a Prolific AI Author in Religious Magazines"
- An investigative post that names a little-known writer and says his degree claim is false and his work AI-written. Held
  (queue status `held`) for Hadar under the editorial-holds rule; not translated.

### 2026-11-18 · 2026-09-25-boudry-race-realist-rattles-rector
- First-person, sardonic Substack essay by a Belgian philosopher on the Cofnas affair at Ghent. Reader comments removed; the
  footnotes kept as a ״הערות״ section (footnotes 1 and 5 had no text in the page and their markers were dropped).
- Terms: race realist ״ריאליסט גזעי״ (always in quotation marks in a title: bare ״גזעי״ reads as pedigreed or racist, the one
  major finding); heckler's veto ״וטו של המפריעים״; pseudoscience ״מדע כזב״; plagiarism ״גניבה ספרותית״ (not ״העתקה״);
  pronatalism ״עידוד הילודה״; double standard ״איפה ואיפה״ (not ״כפל במידות״); rector glossed at first use (in Belgium the
  rector heads the university; in Israel the רקטור is under the president).
- Caught in pass 2 (minor): a dropped hedge ("seems clearly qualified"); the letters' own words lost their quotation marks;
  ״אמונות תיאוריות״ (descriptive) misread as theories; ״בדרך כלל״ for "on the whole"; ״אחת העבריינים״ (gender clash).
  Fix-check caught a doubled gloss and a ״שבהן״ with no antecedent.
- System note: three avoid forms added on 16 Nov (שיקול, מחאות, חטא, plus מנהלתי, צריח) are right in other senses and made qc
  fail correct text; moved from `avoid` to the note. An avoid form must be wrong in every context.

### 2026-11-18 · 2026-11-15-hains-rubio-warns-icc-on-weaponization-of-international-law
- RealClearPolitics report plus the speech transcript and Q&A at the Federalist Society. Rubio's repetitions and false starts
  kept; (Laughter)/(Applause) → (צחוק)/(מחיאות כפיים). Title: ״חוקים מול חרבות: רוביו נגד בית הדין בהאג״ (antithesis).
- Caught in pass 2 (major): the subtitle said the US ״לא תניח״ (will not allow) the ICC to prosecute Americans; the source says
  it would resist attempts → ״תתנגד לכל ניסיון״. Minor: global governance ״הממשל העולמי״ reads as world government →
  ״המשילות העולמית״; "simply" and "real" dropped; ״אנו מפרים״ changed the subject; ״מן המדיניות החוץ״ (article in a construct);
  Roe v. Wade and APEC need first-use glosses.

### 2026-11-19 · 2026-09-23-fitzsimmons-weapons-of-mass-decentralization
- Backfilled Works in Progress essay on how iron (and maybe drones today) decentralized military power. Three infographics
  with English-only labels removed; year waivers 1600 and 1950. Title ״נשק לביזור המוני״.
- Caught in pass 2 (major): the subtitle asked whether drones ״יעשו כך״ (will do so), but the source asks whether they can →
  ״האם יכולות טכנולוגיות כמו רחפנים לעשות זאת גם היום?״. Minor: smiths ״חרשים״ (reads as deaf without niqqud) → ״נפחים״;
  ״המתכות של תקופת הברזל״ → ״המטלורגים״; "offense-defense balance" → ״מאזן ההתקפה וההגנה״; ״טלאים של מדינות״ → ״פסיפס״;
  tribute ״מס עובד״ → ״מנחות״; battles named without ״קרבות״. Fix-check: 19 checked, all ok.

### 2026-11-19 · 2026-11-17-mitchell-natures-god-is-not-enough
- First Things essay (Joshua Mitchell): identity politics as an "incomplete religion"; dense with Christian theology and
  Gospel verses (chapters in Hebrew letters, verse numbers waived). Title ״אלוהי הטבע אינו מספיק״.
- Caught in pass 2 (4 major): anti-Christ ״אנטי־משיחי״ (reads as anti-Messianic, a Jewish frame) → ״אנטיכריסטי / אנטיכריסט״
  (Hebrew Wikipedia); colonizers/colonized ״המתיישבים והמושבים״ (settlers, an Israeli loaded term, and a non-word) →
  ״הכובשים הקולוניאליים והנכבשים״; the Declaration of Independence unqualified reads as Israel's → ״הכרזת העצמאות האמריקנית״.
  Minor: "purge" needs its object (״לטהר מהם את העולם״); established church ״ממוסדת״ → ״רשמית״; Plato's *Republic* is
  ״המדינה״; mansplaining → ״הסגברה״; ״אסלאמופוב״ spelling; one form for "incomplete religion" (״דת שלא הושלמה״);
  John 3:30 in its standard Hebrew wording; ״ארצנו״ → ״אמריקה״ (the ״הארץ״ trap again, in first-person plural).
- Fix-check (5 not ok, all fixed): ״מהפכות האנטיכריסט״ made the Antichrist a person; ״המקולנים״ is not a word; ״ובראשן״
  overstates "not least"; the new subtitle overstated "will not save" → "will not be enough to hold together". A C. S. Lewis
  attribution the reviewer proposed was reverted: the source does not name him. Lesson: never add attributions the author left out.

### 2026-11-19 · Mistake: English title idiom copied word for word (2023-02-06-stepman-two-cheers-for-milton-friedman)
- Correction (Hadar, 19 Nov 2026): "the hebrew title is unclear". ״שתי תשואות למילטון פרידמן״ copies "Two Cheers for",
  an English idiom (Forster, then Kristol's "Two Cheers for Capitalism") for praise with reservations; in Hebrew it says
  nothing. Hadar also rejected ״מילטון פרידמן: השוק לבדו אינו מספיק״ because it reads as Friedman's own claim: a title
  that names a person and states a thesis must make clear it is the author's verdict on him.
  Hadar's title: ״השוק לבדו אינו מספיק״ (the thesis alone; the subtitle carries author and book). Quote 3 is now the
  essay's own ״כמו כל שיטה כלכלית, אין הוא יכול לומר לנו אם מה שאנו חפצים בו טוב...״; live title fixed through
  state/live-fixes.json (`"field": "title"`).
- How many times we made it: 1 title of 25, plus 1 tweet quote in the same post (״שתי תשואות – אבל לא שלוש״). No other
  title, subtitle or quote in our posts copies an English idiom (checked all 25 by eye and with the new qc check). The
  body's last line keeps the phrase, because the paragraph before it names Kristol's essay and explains it.
- Why it slipped: pass 3 listed the calque first among the candidates, and the blind back-translator returned "Two
  Cheers for Milton Friedman" exactly, which was read as a pass. A calque always back-translates perfectly.
- The archive: in the 224 תכלת title pairs no idiomatic English title is copied word for word; idioms are rendered by
  meaning: Fukuyama's Second Thoughts ״חשבון הנפש של פוקויאמה״, Preaching to the Choir ״נאום ההגנה של הניאו-שמרנות״,
  The CIA Gets an F ״באשמת פקידי הסוכנות״, Who's Afraid of The Nation-State? ״קץ הלאומיות?״. In תכלת ״תשואות״ occurs
  only as literal applause (7 essays). (The full mistake_sweep over the network folder timed out twice; the title list
  in pipeline/azure/index.csv was checked instead.)
- Rule: an English idiom in a title, subtitle or tweet is translated by what it means, never word for word (TITLES.md
  section 8). qc.py `headline_idiom_problems` fails two/three cheers, elephant in the room, low-hanging fruit, moving the
  goalposts, kicking the can, Kool-Aid, deck chairs in the title, subtitle and quotes. REVIEWER.md: copied idiom = major
  title finding; a word-for-word back-translation of an idiom is a warning, not a pass.
- System: dud/publisher.py live fixes take `"field": "title"` to retitle a live post (same URL, no email).

### 2026-11-20 · 2026-11-16-lewis-i-know-why-tommy-robinsons-grooming-gang-book-is-a-bestseller
- First-person Spectator column by a foster carer (feminine forms kept). Not held: the crimes named (Banaz Mahmod, Sara Sharif)
  are court convictions, reported as such. Pull quotes and an unrelated image removed. Title ״השליח הפגום״.
- Glosses for the Israeli reader at first use: Robinson ״הפעיל הבריטי נגד האסלאם״, Bindel ״העיתונאית הפמיניסטית״ (fix-check: accurate, neutral).
- Caught in pass 2 (3 major): the subtitle dropped the author's hedge ("I suspect... less to do with") → ״לדעתה, לא כל כך... אלא״;
  "actively discouraged" became ״מונעות״ (stronger, and ambiguous) → ״מניאים במכוון״; "too squeamish" became ״מתחלחלים״
  (sympathetic) → ״אסטניסים״. Minor: "in care" one form (״בהשגחת המדינה״); one word for the "uncomfortable" motif; ״להתעמת ב״ → ״להתמודד עם״;
  ״משקות אותן בסמים״; "damning" is ״מרשיע״, not ״מחריד״; quotes must be verbatim and mark cuts with [...].
- Fix-check: ״בית המשפט העליון״ is the Supreme Court; the English High Court is ״בית המשפט הגבוה״. A noun swap
  (רשימה → תיעוד) left a feminine ״ממנה״ behind: after changing a noun, check the pronouns that follow.

### 2026-11-20 · 2026-09-24-williams-what-claremont-is-for
- Backfilled American Mind rebuttal by Claremont's president to Erick Erickson. Title ״לשם מה קיים מכון קלרמונט״ (the institute
  named: ״קלרמונט״ alone reads as a town or college). Slack's two passages kept as block quotes.
- Caught in pass 2 (major): Haywood's "Foundationalism" as ״יסודנות״ called him a fundamentalist → ״פאונדיישנליזם״ with the
  English at first use. Minor: natural law is ״המשפט הטבעי״, never ״חוק הטבע״ (a law of physics); "for good measure... into the mix"
  calqued as ״לשם הסדר הטוב... אל התערובת״; "Fittingly" ≠ ״ולא בכדי״; "have come to believe" ≠ ״באו להאמין״; lodges ״לשכות״;
  Erickson's [sic] must sit on a kept slip; "city in speech" glossed ״כלשון אפלטון״; Roosevelt's hyphen glossed.
- Fix-check: ״לשכות״ left ״ובמרכזם״ (gender, again after a noun swap); quote 2 not synced with a body fix.

### 2026-11-21 · 2026-09-08-fonte-the-smithsonian-has-no-business-saying-america-is-built-on-stolen-land
- Backfilled Federalist op-ed. Title ״מי גזל ממי?״ (the essay's own question). Land acknowledgement glossed at first use;
  ״נרטיב״ kept, since the author uses "narrative" as a term.
- Caught in pass 2 (major): the Revolutionary War as bare ״מלחמת העצמאות״, which is Israel's 1948 → ״מלחמת העצמאות האמריקנית״.
  Minor: Hebrew Wikipedia names (״הייעוד הגלוי״, אוניידה, קיווה, צ׳וקטאו, אגודת החינוך הלאומית); ״בארצם שלהם״ (double
  possessive, missed by qc); "hearing" is ״שימוע״; "weaponized" ≠ ״שהפך לנשק״ (who did it) → ״שהוסב לכלי נשק״; a curator of
  unknown gender must not become ״אוצרת״; "the Supreme Court" needs ״האמריקני״; cowboys doubled and homesteaders lost in a list.
- Fix-check: a new subject (״מוסד סמית׳סוניאן״) made ״הוא מציע״ point at the Smithsonian; a name moved before a verb left a
  gender clash (״אגודה... חיבר״). After any subject change, reread the verbs and pronouns that follow.

### 2026-11-21 · 2026-09-18-hammer-theres-a-prudent-path-forward-for-ai-and-pols-need-to-push-it-over-politics
- Backfilled NY Post op-ed in one-line paragraphs (kept). Title ״הבהלה הגדולה מן הבינה המלאכותית״. Bio from the source's footer.
- Caught in pass 2 (5 major): the subtitle blamed "both parties" for the panic (the essay blames the AI industry; the parties
  scapegoat) → ״פוליטיקאים מכל קצות הקשת רוכבים על הבהלה״; ״לפחות״ added inside Amodei's quotation; "isn't above" ≠
  ״אינו מתעלם מ״ → ״אינו בוחל ב״; Burke's "sacrifices it to your opinion" → ״על מזבח דעתכם״ (״לדעתכם״ reads "in your view");
  "at our own peril" ≠ ״על אחריותנו״. Minor: midterms ״בחירות האמצע״ (glossary); mob ≠ commoners; "kill your job" is
  ״מקומות העבודה שלכם״; apocalypse ״קץ העולם״, not the messianic ״אחרית הימים״.
- Note: prepare.py drops lines of 30 characters or less, so short one-line paragraphs are missing from the [P] files; the
  reviewer must check them against the source markdown.

### 2026-11-22 · 2026-09-14-thomas-dario-amodei-and-the-ai-apocalypse-alchemists
- Backfilled Spectator column. Title ״האלכימאים של אחרית הימים״. A duplicate pull quote removed.
- Caught in pass 2 (2 major): ״החלו לעבוד את Claude״ reads as "began working on Claude" in an AI essay → ״לסגוד ל־Claude״
  (and ״נסגוד לה״); a subtitle with bare ״חפיר״ (moat) means nothing to a Hebrew reader → spell out the point. Minor: "pause"
  as ״לבלום״ to match the brakes; ״מודל״ alone reads as an AI model → ״מודל עסקי״; "neither here nor there" → ״אינן מעלות ואינן מורידות״.
- Mistake: the company name. Our Sibarium post and Hebrew Wikipedia write ״אנת׳רופיק״; this draft and the Hammer post (not yet
  live) wrote ״אנתרופיק״. Both fixed; glossary entry with avoid ״אנתרופיק״ so qc fails it from now on.

### 2026-11-22 · 2024-02-02-cline-stop-hating-the-puritans
- American Mind polemic (two sections, three block quotes, subheads as ## headings). Title ״די לשנוא את הפוריטנים״.
- Pass 2 found no major issues (24 minor). The two argument terms must stay apart: filial piety ״כיבוד אבות״ vs ancestral
  veneration ״הערצת האבות״ (P5 mixed them). "stock" as ״גזע״ reads as race → ״שושלת״ / ״מקרבם קמו״; the author's own word
  (*puritanical*) had slipped inside Rothman's quotation marks; "wokeness" needs its first-use gloss; "trophies" ≠ ״גביעים״.
- Fix-check: ״מצאצאיהם צמחו״ was circular; ״ייחוד פוריטני״ misused ייחוד (uniqueness).

### 2026-11-23 · 2026-11-17-stein-bank-ceos-nsa-tell-congress-that-ai-driven-patches-are-behind-outages
- Washington Sun news report (11 paragraphs, anonymous sources). Title ״תיקונים שהפילו את המערכות״.
- Pass 2 (1 major): the subtitle turned the reporter's hedge ("it does not appear… a cyberattack") into a firm claim by the
  sources, and said ״הבנקים״ for bank executives → ״בכירי בנקים… וככל הנראה לא ממתקפת סייבר״. Lesson: a subtitle may not
  harden a hedge or move it to another speaker. Minor: "outages" must be ״השבתות״ throughout (P1 had ״שיבושים״);
  newspaper names in Hebrew letters without italics (״וול סטריט ג׳ורנל״); "rocky process" → ״רצוף מהמורות״; a pull
  quote silently dropped "on legacy systems". Title ״המערכת״ (singular) can read as "the establishment" → plural.
- qc caught a double possessive ״מערכותיהן שלהן״ in the draft.
- Goodwin "What Europe will look like in 2070" marked paywalled (subscribers-only Substack).

### 2026-11-23 · 2026-11-18-hanson-the-problem-with-the-new-american-right-part-1
- Daily Signal video transcript (33 paragraphs, spoken register kept). Title ״הבעיה של הימין האמריקני החדש (חלק א׳)״.
- Transcript garbles rendered cautiously: "left Never Trumpers" → ״שנותרו״ (context rules out leftists); "Fortress America,
  attack" → ״׳אמריקה כמבצר׳, ותו לא״; cut-off "nuclear …" kept with the ellipsis. YouTube subscribe line dropped as promo.
- First draft failed qc on connectives (1.0/1,000): spoken English has few joints, so add them where the logic is already
  there (״לא זו בלבד… אלא״, ״שכן״, ״ואולם״, ״על כן״) rather than leaving the Hebrew loose.
- Pass 2 found no major issues (14 minor). Watch for: reusing a term-of-art word elsewhere (״מושבעים״ is the Never Trumper
  word, so "vehement enemies" → ״החריפים ביותר״); "the issue that separates MAGA" splits it from within (״המפלגת את״),
  not ״המפרידה אותם מ־״; "especially X" ≠ ״ובראשם״ (who leads); a dropped hedge ("kind of ironic"); first-use glosses for
  midterms and NPR/PBS; agenda = ״סדר יום״, not ״מצע״; ״בוחרים בכוח״ reads as "by force".

### 2026-11-24 · 2026-09-21-mcgrew-greta-gerwigs-war-on-masculinity-narnia-and-c-s-lewiss-intent
- Daily Wire cultural polemic (9 paragraphs, female first person). Title ״האסלן של גרוויג אינו האסלן של לואיס״.
  A reader comment under the article ("One Major correction…") and the Substack plug were dropped.
- qc caught ״ג׳ו מארץ׳״ (Jo March) under the ״הארץ״ rule → ״ג׳ו מרץ׳״; ״של״ at 4.5/100 → construct forms.
- Pass 2 (3 major): "transspecies" as ״טרנס־מיני״ reads as trans-*sexual* (מין = sex), so "not only transgender but
  transspecies" collapsed into a repetition → ״טרנס־זני״ + gloss ״כלאיים של כמה בעלי חיים״. Lesson: a coined English
  compound must be back-checked for the Hebrew root's other sense. Minor: "a masculine figure" carried feminine agreement
  through ״דמות״ in an essay about masculinity → make the subject ״גבר״; "warp and woof" as ״שתי וערב״ is a calque here
  → ״ארוגה בכל חוטי אמנותו״; "evokes" ≠ ״מעורר דמות״; Unitarian Universalist = ״אוניטריאנית־אוניברסליסטית״ (order).
- Skipped today: Cass "Post-Midterm Post-Mortem" (chart-built survey report, charts don't extract). Paywalled: McCarthy
  "The Strange Death of Libertarianism" (NatCon's PDF is an archive.today capture of The Spectator).

### 2026-11-25 · 2026-09-16-fischer-irresponsible-principles-on-the-duty-to-win-in-politics-and-culture
- American Reformer manifesto (6 subheads, 2 image captions). Title ״עקרונות חסרי אחריות: על החובה לנצח״. The page's
  reader comments were dropped; the lead image duplicated the first inline image, so only the inline one (with caption) kept.
- qc: ״שמאלנים״ → ״אנשי השמאל״ (glossary); 6 distinct connectives → added ״אפוא״, ״אמנם… אך״, ״ממילא״, ״הרי״.
- Pass 2 found no major issues (19 minor). Keep the parody visible: "River Grande" → ״הנהר גרנדה״ to echo ״הגשר על הנהר
  קוואי״ (don't add ״שבגבול אמריקה״). "adherence" stays ״דבקות״ everywhere (not ״ציות״); "racial frenzy" as ״הטירוף
  הגזעי״ reads as racist → ״הטירוף סביב גזע ומין״; "mainstream Democrats" ≠ ״הדמוקרטים המרכזיים״ (leading) → ״מן הזרם
  המרכזי״; "largest faction" ≠ ״סיעה״ (parliamentary) → ״גוש״; "in-group loyalty" must stay ״קבוצתית״ to link to
  ״העדפת בני הקבוצה״; first-use gloss for "red pill". Fix-check caught ״תוצאותיו״ left masculine after ״ציות״ → ״דבקות״.

### 2026-11-25 · 2026-09-17-biggs-save-the-constitution-ditch-the-aba
- University of Austin op-ed with an editors' note and 13 footnotes. Title ״להציל את החוקה, להיפטר מלשכת עורכי הדין
  האמריקנית״. Reader comments and the follow/sign-up block dropped; footnote markers 5 and 14 have no note and were dropped.
- Footnotes: qc flags a note as untranslated when Latin letters outweigh Hebrew (URLs inside markdown links don't count).
  So translate citation titles and framing into Hebrew and wrap bare URLs as ״[קישור](url)״.
- Pass 2 (1 major): a title with bare ״לשכת עורכי הדין״ reads as the Israeli Bar → always ״האמריקנית״ in a title (same
  for ״משרד החינוך״ on first use). Minor: "trade association" ≠ ״איגוד מקצועי״ (a trade union) → ״התאחדות מקצועית״;
  "arguably" ≠ ״לכל היותר״; "state-assisted" (US states) → ״המדינות״; "grading" schools ≠ ״לדרג״ (rank);
  ״מפלגתיות עירומה״, ״באופן מופשט״ are calques; ״יותר מהוכפל״ is ungrammatical → ״גדל יותר מפי שניים״.
- Fix-check caught gender agreement broken by the noun swap (״התאחדות… שהקדיש… חזונו״ → ״שהקדישה… חזונה״).

### 2026-11-26 · 2026-09-11-fleitz-name-the-enemy-the-25th-anniversary-of-9-11-still-demands-it
- American Greatness anniversary op-ed (15 paragraphs). Title ״לקרוא לאויב בשמו״. Bio taken from the italic note at the end
  of the article, not the site's "About" box (they differ). Pinkoski's Washington Post piece the same day: registration wall,
  marked paywalled.
- First draft failed qc on connectives (1.4/1,000): short punchy op-eds need the joints rebuilt (״אלא״, ״שכן״, ״שהרי״, ״אמנם…
  אך״).
- Pass 2 (4 major): "Name who did this" as ״אמרו בשם מי עשה זאת״ means "on whose behalf" → ״אמרו מי עשה זאת״ (the essay's
  core demand; caught by the back-translation); "solemn day" as ״החגיגי״ = festive → ״הקודר״; subtitle said "3,000 Americans"
  where the source says "people on American soil". Minor: "nuance… amnesia" ≠ ״תחכום… שכחה״; "campaigned with" ≠ ran a
  campaign; "dissent" must not reuse ״חילוקי דעות״ (the excuse the essay rejects) → ״ביקורת מבית״; don't call 9/11 ״יום
  הזיכרון״ (Israel's civic name); a book title in a bio gets a Hebrew rendering with the English in parentheses.

### 2026-11-26 · 2026-09-11-kennedy-the-heavy-yoke-of-9-11
- American Mind long essay (6 subheads, 5 block quotes: Codevilla, Helprin, Koran 9:29 and 5:51, the 1991 Brotherhood memo,
  all translated from the author's English). Title ״העול הכבד של 11 בספטמבר״. The site's disclaimer and related images dropped.
- qc caught five double possessives from "own": ״מחשבתה שלה״, ״נסיכיו שלו״, ״חיינו שלנו״ (×2), ״מחשבתנו שלנו״ → ״שלה
  עצמה״, ״אנו״ forms. "Their own" / "our own" is the usual trap; reach for ״עצמו/אנו״ or drop it.
- Pass 2 (1 major): "Saudi and Gulf donors" as ״מתורמים סעודים וממדינות המפרץ״ turned private donors into states → keep the
  noun: ״ומתורמים ממדינות המפרץ״. Minor: "heavily outweighed" ≠ ״שקול כאין וכאפס״; "apostasy" ≠ ״כפירה״ next to ״כופר״
  (unbeliever) → ״נטישת האסלאם״; keep "subdued" = ״מוכנעים״ in the verse to match the author's echo; Treasury Secretary =
  ״מזכיר האוצר״; Wahhabism = ״והאביה״ (Hebrew Wikipedia), not ״ווהאביה״; "domestic" ≠ ״מקומיים״; ״ברצינות קטלנית״ calque.
- Swept ״ווהאב״: one more, Hankins (live) ״המלוכה הווהאבית״ → ״הוהאבית״ via state/live-fixes.json (2026-11-26-hankins-wahhabi-1).

### 2026-11-27 · 2026-07-27-conti-big-techs-war-on-human-achievement
- Compact essay (17 paragraphs, Rubio block quote). Title ״מלחמתן של ענקיות הטכנולוגיה בהישג האנושי״. Two pull-quote lines
  that repeat body sentences dropped as site furniture; no bio on the page, none added.
- Allusions: "the night comes when no man can work" (John 9:4) → ״בא הלילה שבו לא יוכל איש לעשות מלאכה״; "human, all too
  human" → ״אנושי, אנושי מדי״; findings/finders kept as a pun: ״ממצאים / מוצאים״.
- qc warned on ״ביותר״ (6.3/1,000 against a median of 1.3): "the latest models" ≠ ״החדשים ביותר״ → ״האחרונים/העדכניים״.
- Pass 2 (2 major): "Arguably the most important open problem… was solved" as ״ייתכן מאוד שהבעיה… נפתרה״ put the doubt
  on whether it was solved → hedge the superlative, not the verb; quote 2 skipped a clause without ״[...]״. Minor:
  "envision" ≠ ״מייעדים״ → ״חוזים״; "pause" ≠ ״עצירה״ → ״השהיה״; "demoralization" ≠ ״שקיעה מוסרית״ → ״שבירת רוח״;
  "frankly amazing" ≠ ״מדהימים בכנות״; "one fewer" ≠ ״עוד… אחת פחות״; "agentic" has no Hebrew yet → ״סוכני בינה מלאכותית״;
  Secretary of State → ״שר החוץ האמריקני״; "technological succession" needs a gloss (machines inheriting man's place).

### 2026-11-27 · 2026-11-12-fletcher-is-us-manufacturing-recovering-the-midterm-scorecard
- Industrial Policy for the United States (Substack) data essay, 73 paragraphs, numbered lists, a Fed chart image kept in
  place. Title ״האם התעשייה האמריקנית מתאוששת? מאזן אמצע הקדנציה״. Extraction lost every hyperlink, so the bare
  "(source)" and "here, here, here" markers were dropped or paraphrased (״כפי שטענו רבים״).
- Pass 2 (1 major): "tariff support for domestic investment" as ״תמיכה במכסים״ = support for tariffs → ״תמיכה באמצעות
  מכסים״ (and ״תמיכה באמצעות כלי מדיניות״, caught again by the fix-check). Minor: "dollar-denominated" ≠ ״צמודי דולר״ →
  ״נקובים בדולרים״; Commerce Secretary = ״מזכיר המסחר״ (match ״מזכיר האוצר״); "lumber" ≠ ״עצים״ → ״עץ מנוסר״; "at home" ≠
  ״בבית״; "dismiss tariffs" ≠ ״לפטור״ (exempt) → ״לפסול״; "prohibitive tariff" → ״חוסם״; "unfounded" ≠ ״מופרכים״.
- Fix-check: ״עומדים בקצבה״ reads as קִצבה (stipend) → ״בקצב שלה״.

### 2026-11-27 · 2026-11-25-frankopan-the-rise-and-fall-of-the-byzantine-empire
- Engelsberg Ideas popular history (book chapter, 44 paragraphs). Title ״עלייתה ונפילתה של האימפריה ה״ביזנטית״״ (scare quotes
  carry the thesis). Standfirst kept as an italic opening line; related-articles list and author box dropped; lead image
  caption translated. "the 400s / early 600s / 1340s / 1860s" rendered as centuries, listed in fidelity_waivers.
- qc caught ״אם בשמים אנו אם בארץ״ (a Kyiv visitor at Hagia Sophia, "heaven or earth") → ״על פני האדמה״: ״בארץ״ as "on
  earth" also trips the ״הארץ״ rule.
- Pass 2 (1 major): "Perhaps inevitably" as ״וכמעט בלית ברירה״ = "almost with no choice" → ״וכצפוי אולי״. Minor:
  "excommunicated" ≠ ״החרימו״ (boycotted) → ״הטילו נידוי״; "eulogy" (praise) ≠ ״הספד״ → ״שיר הלל״; "carrot" ≠ ״פיתיון״
  → ״תמריץ״; "take a long view" ≠ ״להביט למרחוק״; "ironed out" ≠ ״גיהצו״ → ״מיגרו״; "put their money where their mouths
  were" calqued → ״לגבות את דיבוריהם בכספם״; "much of Italy" ≠ ״רוב״; ארס is masculine (״נשפך״).
- Not taken: reviewer wanted ״קומנינה״ and ״זדאר״; Hebrew Wikipedia (lookup.py) gives ״אנה קומננה״ and ״זאדאר״.
- Papadopoulos (Heritage, Thanksgiving proclamations) marked failed: the extraction split the text at every footnote
  pop-up and lost the words before each italic span, and heritage.org refuses a direct fetch.

### 2026-11-28 · 2026-09-17-mccarthy-swedens-election-has-a-harsh-lesson-for-america-first-conservatives
- Daily Signal op-ed (18 paragraphs, backfill). Title ״הלקח הקשה של הבחירות בשוודיה לשמרני ״אמריקה תחילה״״. The page
  metadata named "Felix Miller", but the article's own author box (bio and photo) is Paul McCarthy; credited McCarthy,
  bio as on our earlier McCarthy post. Mid-article "Trending" block and the closing book promo dropped.
- Pass 2 (1 major): "deportations" as plural ״גירושים״ reads as divorces → ״גירוש מהגרים״. Minor: "heavily immigrant
  areas" ≠ ״שרוב תושביהם מהגרים״ (overstates) → ״שבהם ריכוז גבוה של מהגרים״; "reverse the consequences" ≠ ״להפוך״ →
  ״לבטל״; "a close parliamentary system" calqued as ״צמודה״; quote cut a leading ״אבל״ without ״[...]״.
- Not translated today: Goodwin "Why Britain will vote to Stay Out" (mattgoodwin.org TLS certificate error, failed);
  Moore & Weyl, American Affairs (only the endnotes are served, paywalled).

### 2026-11-29 · 2026-09-17-weingarten-why-trumps-plan-to-stop-noncitizens-from-rigging-the-census-might-work-this-time
- The Federalist op-ed (18 paragraphs, backfill). Title ״מדוע הפעם טראמפ עשוי להוציא לא־אזרחים מן המפקד״; the
  literal 13-word title failed the TITLES.md length check. No bio on the page.
- Pass 2 (2 major, one error): "blunting the impact of decades of open borders via the Census" came out as the borders'
  impact *on* the Census → ״שימוש במפקד כדי לרכך את ההשפעה של...״ (body and quote 3). Minor: subtitle "new rule" → it
  is only ״תקנה מוצעת״; "executive action" ≠ ״צו נשיאותי״; census "respondents" = ״הנשאלים״, not ״המשיבים״ (a court
  term); "latest salvo" ≠ ״המטח האחרון״ → ״האחרון עד כה״; "originalist reading" ≠ ״המקורנית״ or ״בפרשנות המקורית״
  (= first interpretation) → ״הנשענת על המשמעות המקורית של החוקה״ (caught again by the fix-check).

### 2026-11-29 · 2026-09-08-piper-losing-control-of-ai-is-actually-the-plan
- The Argument (Substack) explainer on recursive self-improvement, 26 paragraphs. Title ״אובדן השליטה בבינה המלאכותית
  הוא בעצם התכנית״. Reader comments and "Recommended reading" dropped; truncated image credit dropped.
- First draft failed qc on distinct connectives (5) → added ״אפוא״, ״אמנם… אך״, ״שהרי״, ״עם זאת״; ״עצמו״ forms over
  the median → cut emphatic ״עצמה/עצמם״.
- Pass 2 (0 major, 19 minor): ״תכנית״ not ״תוכנית״ (STYLE.md: 168 to 2 in תכלת; 13 older posts use ״תוכנית״);
  ״מרס״ not ״מרץ״; "sleepwalked into" = walked in ourselves → ״צעדנו כסהרורים אל״ (not ״נגררנו״); "track record" ≠
  ״הרקורד״; "beat the drum" calque; anaphora "It's that… It's that…" must not become bare ״ש…״ fragments.
- Heritage "Make Classical Education Roman Again" marked failed: same Heritage report extraction bug (footnotes
  interleaved, words lost before italic spans).
- Glossary note: an "avoid" form is checked across the whole body whenever the English term appears, so it must not be
  a common word with other meanings (״עצים״, ״מרץ״ = vigor, ״המשיבים״ in court). Waiting posts Weingarten, Fletcher and
  Frankopan re-finalized after ״תוכנית״ → ״תכנית״.

### 2026-11-30 · 2026-09-08-holland-the-sickness-and-silliness-of-modern-socialism
- spiked report on the Socialism 2026 conference, 15 paragraphs. Two inserted related-article subheads dropped.
- "tower blocks" (British public housing) → ״מגדלי המגורים של שכונות הדיור הציבורי״, in body and quote 2; the
  back-translation was re-run after the change.
- Pass 2 (0 major, 13 minor): keep the author's insults at full strength ("fattie" ≠ ״שמנמן״, "freaks" ≠ ״משונים״);
  "Sounds like a plan" is a stock phrase, not ״נשמע כמו תכנית״; unvocalized ״הדוגמה״ reads as "the example", so
  "dogma" gets a vowel (״הדוֹגמה״); comma goes outside the closing quote mark (STYLE §12); "up to $500" kept "up to".

### 2026-11-30 · 2026-09-10-neff-my-friend-charlie-and-the-line-between-good-and-evil
- Spectator memorial essay, one year after the Kirk assassination. Two pull quotes (repeats of P10, P19) dropped.
- Pass 2 (3 major, 24 minor): title ״חברי צ׳ארלי״ reads first as "Charlie's friends" → ״צ׳ארלי, חברי, …״. The blind
  back-translation missed it because it echoed the English; an unvocalized possessive in a title needs the reviewer.
  "more thinkable" ≠ "more likely to happen" (״קלה יותר להעלות על הדעת״); "an example to look up to" →
  ״לשאת אליה עיניים״, not ״להביט אליה״; "gloat" → ״לשמוח לאיד״; don't call the US ״המדינה״; ״מאז 11 בספטמבר״ →
  ״מאז פיגועי 11 בספטמבר״; explain TPUSA and MAGA on first use.
- Lesson: connectives added only to pass qc must match a connective in the English. ״זאת ועוד״, ״יתרה מזאת״ and
  ״לפיכך״ with no English counterpart were flagged and removed; ״ואולם״ was kept only where the English has "But".
- Fix-check round 1 found 4 fixes still broken (״מה ש״ with no verb, a three-noun construct chain, a sentence that
  restarted its subject, a possessive split by a parenthetical). Corrected and re-checked.

### 2026-11-30 · 2026-09-07-caldwell-why-the-afd-wins
- First Things long-form essay (5,600 words, 45 paragraphs) on the AfD and Germany's "fortified democracy".
  Title ״מדוע ״אלטרנטיבה לגרמניה״ מנצחת״: the Latin acronym alone is opaque to a Hebrew reader, so the title names the
  party and the body uses ה־AfD after first mention.
- Pass 2 (0 major, 33 minor): "revanchist" ≠ ״רוויזיוניסט״ (in Israel that means Jabotinsky's Revisionism) →
  ״שוחרי רוונש״; in a German-states essay don't call Germany ״המדינה״ (the Länder are ״מדינות״); "minister-president" →
  ״ראש ממשלת המדינה״; "traditionalist" ≠ bare ״מסורתי״ (reads as a traditionally observant Jew) → ״שוחר מסורת״;
  "housepainter" → vocalized ״צַבָּע״; "mug shot" = ״תמונת מעצר משטרתית״; keep authorial irony ("primitive" villages).
- Place names follow Hebrew Wikipedia: ״סקסוניה-אנהלט״ (not ״זקסוניה״); memorial = ״האנדרטה לזכר יהודי אירופה שנרצחו״.
- Assembly bug: joining translated chunks with a single newline merged P9/P10 and P30/P31. Join chunks with a blank line.
- ״כי״ was under the median (0.22/1,000): use ״כי״ after verbs of saying (טען, שוכנע, אמר, הסביר, חשש).

### 2026-12-01 · 2026-09-10-joseph-the-exile-of-pater-edmund
- Crisis Magazine, 14 paragraphs. Two "Tweet This" pull quotes and the comments line dropped; the author bio is from
  the essay's own page.
- Pass 2 (0 major, 20 minor). English initials must not become a Hebrew abbreviation: ״ט״ב״ is Tisha BeAv, so
  T. B. Joseph is ״ט. ב. ג׳וזף״. Catholic "teaching" ≠ ״התורה״ (reads as the Torah), and ״המשנה״ with the article
  reads as the Mishnah, so write ״משנתה של הכנסייה״; "Catholic social teaching" ״התורה החברתית״ may stay. ״ילמד
  קורס״ reads as "will study"; teach a course = ״יעביר קורס״. "women theologians" = ״נשים תאולוגיות״. One English
  word the closing line turns on ("disgrace") keeps one Hebrew word (״חרפה״) in both places, quote included.
- The title gained the surname (״גלותו של האב אדמונד ולדשטיין״) so a reader sees a real priest, not "father".

### 2026-12-01 · 2026-09-01-harris-the-right-without-roots
- Jon Harris (Substack), 48 paragraphs. Four reader comments at the end of the extracted text were dropped.
- Pass 2 (3 major, 27 minor): "Middle America" ≠ ״אמריקה התיכונה״ (= Central America) → ״אמריקה העממית״;
  "conditioned to think they are controlled by X": the agent is the conditioning, not the control; "subtle"
  ≠ ״מעודנת״ (praise) → ״סמויה״; "fool's errand", "familiarity breeds contempt", "bought and paid for" are calques;
  gloss MAGA, Turning Point, administrative state, evangelicals and "red pill" on first use, in brackets and without
  adding claims or the translator's view (״כביכול״).
- Rejected: the Sperry "American Medinas" report (RealClearInvestigations) was held for Hadar's call, because it
  names little-known people as tied to Hamas or al-Qaeda.

### 2026-11-30 · Mistake: bare ״המפקד״ for "census" in a title (Weingarten, live)
- Hadar got the Substack email for ״מדוע הפעם טראמפ עשוי להוציא לא־אזרחים מן המפקד״ and said it made no sense.
  Out of context, unvocalized ״המפקד״ is read as מְפַקֵּד ("the commander"). The blind back-translator returned
  "census" because it had the subtitle and quotes, so the check passed.
- Our posts: of 47, only this one (title, plus quote 3 ״שימוש במפקד״). It is now retitled live to ״רק אזרחים במפקד
  האוכלוסין: מדוע הפעם טראמפ עשוי להצליח״. Quote 3 and its body sentence now read ״במפקד האוכלוסין״, and quote 2's
  tail reads ״מפקד האוכלוסין של 2030״.
- Archive: in all eight banks, census is ״מפקד האוכלוסין״ 38 times, e.g. INSS ״על פי מפקד האוכלוסין האחרון״,
  ״נתוני מפקד האוכלוסין״, ״תוצאות מפקד האוכלוסין של 1997״. Bare ״מפקד״ appears 1,118 times and is almost always
  "commander" (תכלת ״כמפקד העליון של צבאה״, ״מפקד הכוחות הקרתגיניים״, ״מפקד הכיבוש האמריקני״). Professional
  translators never let bare ״מפקד״ mean census.
- Rule: census = ״מפקד האוכלוסין״ every time in a title, subtitle or quote; bare ״המפקד״ is allowed only in the body,
  after the full form. More generally, read a title as a stranger to the essay (TITLES.md section 9). The reviewer
  caught the same kind of error today in ״חברי צ׳ארלי״ (Neff).
- Prevention: qc `HEADLINE_HOMOGRAPHS` fails it in a title and warns in the subtitle and quotes; REVIEWER.md item 3.

### 2026-12-02 · 2026-09-08-herman-did-america-win-the-war-on-terror
- Arthur Herman (City Journal), 29 paragraphs. The audio-player line and comment policy were dropped from the extraction.
- Pass 2 (3 major, 26 minor): a subtitle must keep the author's hedge ("has rarely been weaker" ≠ ״חלש מאי־פעם״;
  "less to do with X, more with Y" ≠ ״אינה X אלא Y״). ״אובדן הביטחון של אמריקה״ alone reads as "security", not
  "confidence" (TITLES.md section 9) → ״אמריקה אינה בטוחה עוד בערכיה״. "the terrorist cause" ≠ ״מטרת הטרור״
  (reads as "the target of terror", which reverses the claim). "inspired" ≠ ״השרו״. George W. Bush = ״ג׳ורג׳ ווקר
  בוש״ (Wikipedia; no Hebrew initial ״ו׳״). Calques: ״הנה אנחנו״, ״שינוי הלב״, ״לשאת את המאבק אל האויב״ (→ ״להעביר
  את המלחמה לשטח האויב״). "in the wrong" (moral) ≠ ״טעינו״. Body image captions are translated.

### 2026-12-02 · 2026-09-01-schwarz-badenoch-keeps-her-options-open-in-tory-reshuffle
- Benjamin Schwarz (The American Conservative), British politics, 37 paragraphs. Names with no Hebrew Wikipedia entry
  were transliterated: גריפית׳, קוטיניו, לאם, בואי, היינדס, הרייט קרוס. Ted Heath = ״אדוארד הית׳״ (Wikipedia).
- Pass 2 (0 major, 43 minor). British terms: "Tory/Tories" bare ״הטורים״ reads as "columns"; gloss at first use
  ״השמרנים (ה״טורים״)״ and prefer ״השמרנים״ as an adjective. "cabinet minister" ≠ ״שר בקבינט״ (Israeli security
  cabinet) → ״שר בכיר״. "her opposition" (her party in opposition) ≠ ״האופוזיציה שלה״ (her opponents). "converts" ≠
  ״מומרים״ (apostates). "doctrinal" ≠ ״דוקטרינרי״ (dogmatic). "champion" (advocate) ≠ ״אלופה״. "defectors" =
  ״העריקים״ (my draft had the typo ״העורקים״, arteries). "unacceptable" ≠ ״בלתי קבילים״ (legal). "deportations" never
  ״גירושים״ (divorce); qc's glossary avoid caught only the form with ה־. "personnel" vs "policy" = ״מינויים״ vs
  ״מדיניות״. "rupture" = ״שבירת כלים״, not ״קרע״. "the pound" (Hague 2001) = ״המאבק על הליש״ט (מול האירו)״.
- Title: the first draft stated the "move right" that the essay calls the easy, partial description; the title now
  carries the essay's point, ״ממשלת הצללים של בדנוק: ימינה במדיניות, רחבה במינויים״ (״בהרכבה״ was dropped: it reads as הַרְכָּבָה, assembly).

### 2026-12-03 · 2026-11-29-kahloon-donald-trump-foreign-policy-intellectual
- Idrees Kahloon (The Atlantic, via a NatCon PDF), 13 paragraphs. Page furniture and an "October issue" link dropped.
- Pass 2 (3 major, 23 minor): a subtitle keeps the hedge ("more likely, if elected" ≠ ״יהפוך״) and the tense ("will leave"
  ≠ ״הותיר״). "blaming his party's performance on X" ≠ ״תלה את הישגי מפלגתו ב־X״ (credit, the reverse) → ״תלה את מפלת
  מפלגתו ב־X״. "rooted in" ≠ ״שורשית״ (radical). "as much as allies might hope, X" is a concession, not ״ככל ש...״ (the
  more). "self-reliance" ≠ ״עצמאות״. "did for Leninism" = ״עשה בלניניזם״, not ״ללניניזם״ (did to). Calques: ״רגשות
  שהוחזקו״ (sentiments held), ״במסלולה של המפלגה״ (in the orbit). Two verbs sharing one object must take the same
  preposition: ״לשמר ולהרחיב את״, not ״לשמור ולהרחיב את״.
- Kept ״סנאטור״ (Hebrew Wikipedia, השילוח) although US-POLITICS.md lists ״סנטור״; the table needs checking.
- Primacists / prioritizers / restrainers = ״מצדדי הבכורה / מצדדי סדרי העדיפויות / מצדדי הריסון״.

### 2026-12-03 · 2026-08-25-chattopadhyay-indian-foundations-of-british-imperial-power
- Rupak Chattopadhyay (Substack), about 9,600 words, 140 paragraphs plus 9 images. The bibliography, reader comments
  and the footnote mark after the Powell quote were dropped; image captions were written from the images (the alt
  texts were junk such as "No photo description available").
- Pass 2 (5 major, 23 minor): "Indian officials" (officials of the Government of India, mostly British) ≠ ״פקידים
  הודים״ (ethnic Indians), which contradicts the essay → ״פקידי ממשלת הודו״. "unitary state" ≠ ״אחידה״ (uniform) when
  the next sentence says "not homogeneous" → ״אחת ומאוחדת״. Secretary of State for India = ״השר לענייני הודו״
  (Wikipedia). "East Africa Protectorate" ≠ ״חסות מזרח אפריקה״ → ״פרוטקטורט מזרח אפריקה הבריטית״. "made Saudi Arabia"
  ≠ ״עשה את״ → ״הקים את״. Bushire and Bushehr are one Hebrew spelling, so no "(today Bushehr)".
- qc style warnings left on purpose: the essay is past-tense history (past negation is ״לא״, so ״אין/אינו״ stays low),
  and the author's own academic sentences are even; the reviewer's merges were applied where they fit.

### 2026-12-04 · 2026-08-26-patterson-chinese-grand-strategy-cannot-be-understood-apart-from-communism
- Eric Patterson (the page byline; the page metadata named the site's web editor), about 1,500 words. Bold run-in
  headings became ####; the bio is the page's own.
- Pass 2 (2 major, 18 minor): the first title, ״…אינה מובנת בלי הקומוניזם״, reads as "is incomprehensible" or as China
  "without communism" → ״אי אפשר להבין את האסטרטגיה של סין בלי הקומוניזם״. "how they radically diverge from" ≠
  ״במידה שבה הם רחוקים״ (drops "radically" and hedges a flat claim). "benign" ≠ ״נוח״. "militantly atheistic" is one
  idea (militant atheism), not ״האתאיסטית והמיליטנטית״. "intelligentized warfare" (PRC term for AI-enabled war) ≠
  ״אינטליגנטית״ (clever). "at home and abroad" ≠ ״בבית ובחוץ״ (calque) → ״בפנים ובחוץ״. "iron fist" = ״יד הברזל״.
  ״צבא עם שמציית״ reads as צבא עִם; ״מי ש־״ is for people, not an ideology. Keep a Hebrew prefix inside the italics
  (*ונשלטת*, not ו*נשלטת*).
- Fix-checks caught a cognate-object calque (״שגויות שגיאה חמורה״ → ״הן טעות חמורה״) and a run-on list of future
  verbs after ״כך ש״ (each item now its own ש־ clause).

### 2026-12-04 · 2026-08-24-eastman-the-40-trillion-hole
- John C. Eastman (The American Mind), about 1,860 words. Teaser line, H1, disclaimer and related images dropped; the
  CBO debt chart (1790–2030) is kept with a Hebrew caption. Bio and photo are the page's own.
- Pass 2 (9 major, 20 minor): a title with ״ששכחנו״ makes the Israeli reader the "we" whose constitution it is →
  ״והחוקה שנשכחה״. "project" ≠ ״מפעל״ (reads as factory, also in pull quotes) → ״מיזם״ throughout. "across the
  country" in a US essay ≠ ״ברחבי המדינה״ (reads as the state; in one sentence it reversed the argument) → ״בכל רחבי
  ארצות הברית״. "treated that limitation with extraordinary deference" means the Court deferred to Congress, not that it
  respected the limit. Revolutionary War = ״מלחמת העצמאות האמריקנית״. "paid it down" ≠ ״פרעו״ (paid off). A vetoed bill
  is a ״הצעת חוק״ (and the verb after it turns feminine). Social Security = ״הביטוח הלאומי האמריקני״; Administrative
  Procedure Act ≠ ״חוק סדרי המינהל״ (sounds Israeli). ״להלאים״ means nationalizing property. Claremont = ״קלרמונט״.
  A subtitle should not repeat the title's figure. Quote attributions must say what "it" is.
- Fix-checks: ״מאז ומתמיד״ overstates "traditionally"; ״הממשלים שבאו אחריו״ had no clear antecedent.

### 2026-12-05 · 2026-11-30-mccarthy-rubio-and-the-nevervance-coalition
- Daniel McCarthy (The Spectator, via a NatCon PDF), about 1,000 words. Site chrome, a pull quote and a sidebar of
  other articles that the PDF had dropped into the middle of P9 were removed; no lead image (brand cover).
- NeverTrump / NeverVance = ״רק לא טראמפ / רק לא ואנס״: it keeps the parallel and an Israeli reader hears ״רק לא
  ביבי״. Title ״רוביו ומחנה ״רק לא ואנס״״.
- Pass 2 (17 minor, 0 major): "another election in which war weighed heavily" ≠ ״המלחמה העיבה על הכול״ (overstated,
  and the definite ״המלחמה״ read as the Iran war). "enormously unpopular" ≠ ״שאינה פופולרית בעליל״. "turns on" ≠
  ״יפנה עורף״ (softer). "Frankenstein-like fusion" = ״מיזוג״, which keeps the link to fusionists; fusionists and
  uniparty need a short gloss. Secretary of State takes its US-POLITICS.md first-use gloss. A comparative adjective
  for a person (״קלינטון, ההתערבותית יותר״) → a clause. Names: ״ג׳יי. די. ואנס״ (glossary), ״ג׳ורג׳ ווקר בוש״.
- Fix-check: ״ולו הפסיד גם״ is archaic and ambiguous → ״ולאובמה הפסיד גם״.

### 2026-12-05 · 2026-08-21-greene-the-meritocracy-machine
- Russ Greene (The American Mind), about 2,500 words. Teaser line, H1, disclaimer, publisher blurb and related images
  dropped; the standfirst became the subtitle source; bold run-in headings became ####. Bio and photo from the page.
- Key terms kept fixed: meritocracy ״מריטוקרטיה״, merit ״מעלה״ (also in quotations: Kett's "essential merit" and
  Hayek's "merit", so the echo of ״אנשי המעלה״ holds), desert ״הגמול הראוי״, prudence ״התבונה המעשית״, natural
  aptitude ״כישרון טבעי״ (one spelling throughout).
- Pass 2 (1 major, 27 minor): a subtitle that says only ״הימין״ reads as the Israeli right → ״הימין האמריקני״. Adams's
  "I would trust one as soon as the other with unlimited Power" means he trusts neither; ״הייתי מפקיד כוח... בידי
  האחד באותה מידה״ says he would hand power to both. "laborer theory of value" needs ״ולא של העבודה״ for the pun to
  land. "does little" ≠ ״אין בו כדי״ and "nor can there be" ≠ ״אין״ (both stronger). "bright spots" ≠ ״נקודות
  שהאירו״ → ״נקודות האור״. ״מחברת פלנטיר״ reads as "author of Palantir" → ״איש חברת פלנטיר״. Hebrew Wikipedia:
  ת״ס אליוט, ורגיליוס, *אינאיס*. Progressivism = ״פרוגרסיביזם״; the administrative state = ״המדינה המנהלית״.
- Title: ״מכונת המריטוקרטיה״ was accurate but said nothing of the argument → ״מה רע במריטוקרטיה?״.

### 2026-12-06 · 2026-12-03-lake-how-foreign-adversaries-use-tucker-carlson
- Eli Lake (The Free Press, via a NatCon PDF), about 1,600 words. Page chrome, a gift-subscription ad, a tips box, tags,
  reader comments and the sidebar dropped; PDF line breaks joined. No lead image (brand cover). Bio from the page.
- Pass 2 (3 major, 22 minor): "Carlson accounted for 22.1 percent of the foreign amplification" ≠ ״היה קרלסון אחראי
  ל־...״ (reads as if he did the amplifying) → ״היו תכניו של קרלסון...״. ״מגבירות את עבודתו״ reads as "increase his
  workload" (it was also a pull quote) → ״מגבירות את תפוצת עבודתו״. At first mention the NSC is ״המועצה לביטחון
  לאומי של ארצות הברית״ (Israel has a body by that name). "picked up the story" ≠ ״אספו״ → ״הרימו״. "has not been
  charged" = ״לא הוגש כתב אישום״, not ״לא הואשם״. "correlates" ≠ ״משפיע על״. "Estimates can vary" ≠ ״עשויות
  להשתנות״. "parroting" ≠ ״שינון״. "audience capture" = ״לכידת קהל״. Megyn Kelly = ״מגין קלי״ (Hebrew Wikipedia).
- lookup.py maps Benny Johnson to ״בן ג׳ונסון״ (another person); kept ״בני ג׳ונסון״.

### 2026-12-06 · 2026-11-27-griswold-vocational-education-for-all
- Chris Griswold (Common Place, first published at American Compass), about 4,300 words with six long block
  quotations kept in italics. The editor's note and reader comments were dropped. Lead image kept; the bio is the page's own.
- Pass 2 (7 major, 22 minor): "So what if a student becomes a carpenter" is dismissive; ״ומה אם...״ is a worried "what if"
  → ״ומה בכך ש...״ (it was also a pull quote). "high school degree" ≠ ״תעודת בגרות״ (the Israeli matriculation
  certificate) → ״השכלה תיכונית״. "mental agency" ≠ ״היכולת השכלית״ → ״יכולת הפעולה השכלית״ (agency = ״יכולת
  פעולה״ throughout). A subtitle pronoun (״מעמדו״) attached itself to the wrong noun. ״לבנים״ in "Institute for Boys
  and Men" reads as "for whites" → ״לנערים ולגברים״. Cicero's "mother of all the others" ≠ ״אלא אם כולן״ (reads as
  "unless"). "trade associations" ≠ ״איגודים מקצועיים״ (unions) → ״התאחדויות מקצועיות״. Department of Labor needs
  ״האמריקני״. "We should indeed want" ≠ ״היינו צריכים לרצות״ (should have wanted).
- Glossary: the 4 Dec avoid-rule on ״מפעל״ also blocked "factory"; it is now a note only.

### 2026-12-07 · 2026-08-20-hitchens-the-douthat-decade
- Dan Hitchens (First Things), about 1,100 words; image credit dropped; the page has no bio. Two Douthat block
  quotations kept in italics.
- Pass 2 (3 major, 17 minor): "native backlash" ≠ ״תגובת הנגד של הילידים״ (reads as indigenous peoples, or to an Israeli
  reader as Arabs or sabras) → ״ילידי המקום״. A pull quote that opens with an imperative (״הציגו״) reads as past tense
  out of context; start the quote one sentence earlier so the advice reads as advice. "a reach" ≠ ״מתיחה״ (prank) →
  ״דחוק״. "assimilation" = ״התבוללות״ (glossary), also for immigrants. "Church teaching" = ״משנתה של הכנסייה״.
  "kicked around like footballs" ≠ ״כמו כדורגל״ (the game). "annoyingly reasonable" ≠ ״עד כדי עצבנות״. Gloss the pope
  emeritus (Benedict XVI) and Athanasius for the Israeli reader. Keep the emphasis of an italic imperative in the body.
- qc caught sentences averaging over 30 words after the fixes; two long periodic sentences were split.

### 2026-12-07 · 2026-08-15-mahoney-how-frances-far-left-radicals-infiltrated-american-schools
- Daniel J. Mahoney (New York Post), review of Zemmour's "The Suicide of France", about 1,300 words. Site prompts and
  "Advertisement" lines dropped, plus a book-cover image whose file did not match its alt text. The extractor flagged
  a paywall marker, but the text was complete (it ended with the author's bio). Captions were written from the alt text.
- Pass 2 (2 major, 26 minor): "anticolonial convictions" ≠ ״הרשעה״ (only a criminal conviction) → ״אמונה״. ״נהגים
  רודניים״ reads as "drivers" unvocalized (also in a pull quote) → ״שיטות רודניות״. "discredited" ≠ ״מוכפשת״
  (slandered, which flips the irony). "transgressive" ≠ ״חתרנית״ (subversive) → ״פורצת גבולות״. "republican values"
  (French) → ״ערכי הרפובליקה״, so it is not read as the US party. Ummah needs a gloss (״לאומה״ reads as "to the
  nation"). "corrupted" ≠ ״משחית״. "illiberal" = ״לא־ליברלי״, not ״אנטי־ליברלי״. A book name in a title takes
  quotation marks so it does not read as a flat claim.
- Kept the qc even-sentence warning, as the reviewer allowed: the joins it suggested were applied, and the review's
  short declarative style stays.

### 2026-12-09 · 2026-08-10-bovard-never-vancers-disgraceful-groyper-gambit
- Rachel Bovard (The Daily Wire), about 900 words; the closing bio line moved to `author_bio_he`. Title ״התכסיס המביש
  של מתנגדי ואנס המושבעים״: the reviewer added ״המושבעים״ so "Never Vancers" keeps its "never" (the glossary's form for
  Never Trumpers); plain ״מתנגדי ואנס״ would cover any critic, and the essay says disagreeing with Vance is fine.
- Pass 2 (3 major, 14 minor): a closing quote mark put the author's own word ("conservatives") inside a Politico quote.
  "and a cowardly one, at that" ≠ ״לכל הדעות״ (adds a consensus claim); the first fix ״ולא סתם שקר, אלא...״ then
  contradicted ״פשוט שקר״ and the fix-checker caught it → ״ועוד שקר פחדני״. Secretary of State = ״מזכיר המדינה״ with
  the gloss, never ״שר החוץ״. ״כוכב לאומי״ reads as "nationalist star". "infestation" ≠ ״שרץ״ (the vermin itself).
  White nationalist = ״גזען לבן״ (never ״לאומן״). A pull quote cannot open with ״״: start it so it is verbatim.
- qc: ״של״ at 4.36 per 100 words on the first draft; construct forms and ב־ phrases brought it to 3.1.

### 2026-12-09 · 2026-08-07-fricke-syria-is-not-yet-safe-for-christians-under-al-sharaa
- Lauren Fricke (Providence), about 1,650 words. extract.py gave the WordPress uploader as author; the visible byline
  is Lauren Fricke. Bio from the page.
- Pass 2 (2 major, 13 minor): both majors made the thesis stronger than the English ("restricts" ≠ ״חוסם כל״,
  "inhibits" ≠ ״מונעים כל״). A reported attack, not a report, caused the massacre. "a source / the only source" of
  law: use one noun (״מקור ... למשפט״) both times, or the contrast blurs. Transitional Authority = ״רשות המעבר״. A
  constitution issued by decree ״כוננה״, not ״נחקקה״. "waived sections" = ״השעה סעיפים״. No added pun (״לא תחזור
  לסורה״). qc ״בני מיעוטים״ glossary hit (US minority students) does not fit religious minorities → ״אנשים מן המיעוטים״.
- Kept the qc even-sentence warning: P8 is a run of short factual sentences, as in the source.

### 2026-12-09 · 2026-08-06-simms-the-catholic-church-must-learn-to-speak-to-americas-hebraic-spirit
- Luma Simms (Tikvah Ideas, reprinted as a PDF on the NatCon site), about 2,300 words; PDF line breaks joined; the
  photo caption had no image and was dropped; brand cover. Title ״״שובו בתשובה״: מה חסר לקתולים באמריקה״: the first
  choice, ״הרגע הקתולי שהוחמץ״, echoed a book title Israelis do not know and made the miss sound final.
- Pass 2 (2 major, 23 minor): Fall of man = ״נפילת האדם״ throughout, not ״החטא הקדמון״ in one place and ״תורת החטא״
  in the subtitle. Reformed churches ≠ ״הכנסיות הרפורמיות״ (reads as Reform Judaism) → ״הקלוויניסטיות״. "Hebraic
  culture" ≠ ״התרבות העברית״ (modern Hebrew culture). Old Testament = ״הברית הישנה״, Old Covenant = ״הברית שנכרתה עם
  ישראל״. "depravity" = ״השחתה״, not ״שחיתות״ (corruption). Book titles: Hebrew plus the English title at first use.
  "talk past" ≠ ״לדבר מעל לראשה״ (condescension) → ״לדבר בלי לפגוש את״. ״כאומה״ dangling after ״נעשתה אמריקה״ was
  read as "policeman among nations".
- Own catch before review: ״בני ארצם האמריקנים״ (the ״הארץ״ rule) → ״שאר האמריקנים״.

### 2026-12-10 · 2026-08-07-petti-trump-says-he-took-venezuelas-oil-heres-what-actually-happened
- Matthew Petti (Reason), about 1,000 words; bio from the page. Title ״הנפט של ונצואלה: מה קרה באמת?״ (the close
  option ran to 10 words; "To the victor belong the spoils" was kept out of the title as a copied idiom).
- Pass 2 (2 major, 17 minor): ״על הנייר הכסף״ out of context reads as ״נייר הכסף״ (tinfoil); a comma after ״על הנייר״.
  A subtitle that says "no one knows" overstates the essay: officials know, the public does not. "deal" one word
  throughout (עסקה). Restrictive vs non-restrictive commas changed who supported the operation. "privately" =
  ״בשיחות סגורות״, not ״בחשאי״. Quote 3 swapped from a flat line to ״גורלו של הכסף הזה הוא סוד מדינה״.
- qc: ״להחרים חשבון״ hit the glossary (excommunicate) → ״לתפוס״. Fix-checker wrongly called ״הכוח הבוטה״ a gender
  error (בּוֹטֶה is masculine); rejected and noted in review.not_fixed.

### 2026-12-10 · 2026-08-05-stepman-the-fall-of-a-dei-darling-reveals-why-universities-wont-reform-themselves
- Jarrett Stepman (American Greatness, reprinted from The Daily Signal); extractor misspelled the author; reprint
  line dropped, origin noted in the byline. Kaufmann's X post rendered as an italic quote with an attribution line.
  Arday is a public figure accused of plagiarism and fabrication; every "accused" hedge kept.
- Pass 2 (4 major, 11 minor): after ״השינוי באווירה״, ״הוא אינו נעלם״ read as the vibe shift, not DEI: name the
  subject. "merit" lost in ״הצטיינות ולמצוינות״ (near synonyms) → ״כשירות ומצוינות״. "the idea of you" ≠ ״הרעיון
  שלך״ → ״הדימוי שלך״. ״המוסדות״ is masculine (עליהם, not עליהן). "it's still 2020" needs ״השנה היא״. A construct
  form cannot take ״שלה״ (״פרופסור הכוכב שלה״ → ״הפרופסור הכוכב שלה״).
- prepare.py dropped the one-line paragraph "This wasn't possible." from the section file; check the src markdown.

### 2026-12-10 · 2026-08-07-sapir-where-did-gender-identity-come-from
- Leor Sapir (City Journal), book review of Brubaker, about 1,800 words; newsletter prompt and comments dropped;
  bio from the page. Gender terms settled (see glossary).
- Pass 2 (3 major, 18 minor): ״המחיר שווה את התמורה״ is the idiom backwards (״התמורה שווה את המחיר״). "arguably"
  dropped made a hedge a flat claim. A pull quote that paraphrases the advocates' logic reads, alone in a tweet, as
  the author's own demand: pick quotes that are the author's view. Italic asterisks show literally in a tweet:
  choose a quote without emphasis. David Cameron = ״דייוויד קמרון״ (Hebrew Wikipedia). ״זה פשוט לא הוגן״ → ״אינו״.

### 2026-12-11 · 2026-12-03-macintyre-the-nation-of-ideas-is-becoming-a-nation-of-nowhere
- Auron MacIntyre (The Blaze, via a NatCon PDF), about 1,100 words. Dropped: page furniture, a RELATED teaser with
  its image description, a section tag ("AMNESTY") and the first copy of a pull quote repeated in the body. No bio;
  brand cover. Title ״״אומה של רעיונות״, אומה בלי מקום״: the slogan keeps its quotation marks (it is the opponents'
  phrase); "nation of nowhere" copied word for word was rejected.
- Terms: propositional nation = ״האומה הרעיונית״; propositional nationhood = ״הלאומיות הרעיונית״; civic nationhood =
  ״לאומיות אזרחית״; "nationalism" = ״לאומיות״, never ״לאומנות״. In the Jay quote "country" = ״המרחב״ (qc's ״הארץ״ rule).
- Pass 2 (3 major, 23 minor): ״הפרוגרסיבים היחידים״ reads as "the only progressives" → ״היחיד הפרוגרסיבי״. "an
  exercise in standardization" ≠ ״תרגיל״ (drill) nor ״מלאכה״ → ״תהליך של האחדה״. ״התנועה השמרנית״ can be heard as
  the Masorti movement → ״המחנה השמרני האמריקני״. ״טרנסית״ is not in Dicta's lexicon → ״טרנסג׳נדרית״. ״קטגוריות
  המפקד״ reads as "the commander's" → ״מפקד האוכלוסין״. ״שקרי״ implies intent where the English says "false". "if
  allowed to continue" keeps "allowed". ״בעת החדשה״ is the historians' early-modern era, not "recent".
- prepare.py again dropped a one-line paragraph (P4) from the section file.

### 2026-12-15 · 2026-12-05-wegmann-how-stephen-miller-learned-to-bend-the-government-bureaucracy-to-his-will
- Philip Wegmann (Wall Street Journal news feature, via a NatCon PDF), about 1,530 words. Dropped: WSJ page furniture,
  photo captions, "Most Popular" and "Further Reading" inserts that split sentences mid-line. Bio from the PDF's own
  author box. Brand cover. Title ״כך למד סטיבן מילר להכפיף את הביורוקרטיה״ keeps "learned" (the years of preparation).
- Terms: chief of staff = ״ראש הסגל״; homeland security adviser = ״היועץ לביטחון המולדת״; Homeland Security Council =
  ״המועצה לביטחון המולדת״; national cyber director = ״מנהל הסייבר הלאומי״; Park Police = ״משטרת הפארקים״.
  populist = ״פופוליסטי״ (US-POLITICS.md), not ״עממי״: my brief had it wrong.
- Pass 2 (1 major, 17 minor): a paraphrase ("called the Park Police Trump's secret weapon") must not get quotation
  marks. "pressed pause" = ״השהה״, not ״עצר״. "record" ≠ ״מורשת״ (legacy). ״רשימת מבקריו... רואה בו״ is a calque and
  unvocalized ״מפלגת״ reads as "a party" → ״מי שמפלג את הציבור״. "a clear break from" → ״שונה בתכלית מ״. Jan. 6 = ״בקפיטול״,
  not ״גבעת הקפיטול״. ״תוכנית״ → ״תכנית״ (the glossary; qc blocks it). qc also needed 6 different connectives in
  news copy (אמנם/ואולם, אך, עם זאת, שכן, לא זו בלבד... אלא, אפוא).

### 2026-12-15 · 2026-12-04-mahoney-the-medias-eternal-far-right-trope
- Daniel J. Mahoney (The American Mind), about 980 words; footer and related-post images dropped. Bio and photo from
  the page; book title translated with the English in parentheses.
- Terms: Spanish Civil War "Nationalists" = ״הלאומיים״ (never ״לאומנים״); far-right = ״הימין הקיצוני״; firewall
  (German Brandmauer) = ״חומת אש״; "the 'centrist' establishment" = ״ממסד ה״מרכז״״ (״הממסד ה״מרכזי״״ reads as "main").
- Pass 2 (2 major, 14 minor): ״באלה״ (cudgel) in a subtitle reads first as ״באֵלֶּה״: a homograph, caught only by the
  reviewer since the back-translator already knew the sense. Catalans = ״קטלאנים״. "if there was one" is emphatic,
  not doubt. Fix-checker caught an added fact ("descendants of the expelled" for "of Spanish descent").

### 2026-12-16 · 2026-12-09-rosiak-81-of-immigrants-from-one-tiny-asian-country-are-on-welfare-but-they-live-better-than-you
- Luke Rosiak (Daily Wire), about 2,100 words. Skipped on 15 Dec as naming private people; Hadar cleared it ("nothing
  wrong with these pieces"). Dropped the "Read Part 1" teaser and the closing video plug. Captions folded into image
  alt text; no bio. Title ״הפליטים מבהוטן ומכרה הזהב של מדיקייד״.
- Terms: Medicaid = ״מדיקייד״ (US-POLITICS.md; Hebrew Wikipedia has ״מדיקאייד״, but the house table wins for programs);
  home care = ״סיעוד ביתי״; food stamps = ״תלושי מזון״; chumps = ״פראיירים״; Dauphin = ״דאופין״.
- Pass 2 (2 major, 18 minor): ״תושבי בהוטן מעל גיל 60״ reads as residents of the country → ״בני בהוטן״. A pronoun
  slip (״ישלם לה״ for "paid [the family]") moved a money claim onto a named private person: with named people, check
  every pronoun. "multiple DUIs" ≠ ״הורשעו״ (convicted). ״ברווחה״ in a title reads "in comfort", not "on welfare".
  ״ים אדום״ alone can read as the Red Sea → ״ים של אדום״. ״העולים החדשים״ is for Jewish immigrants.
- qc bug: the glossary avoid-string ״רגל רבוע״ also matches the correct ״רגל רבועה״, so ״רגל מרובעת״ was used.

### 2026-12-16 · 2026-12-01-miller-hold-fast
- Wade Miller (Chronicles), about 1,950 words; also cleared by Hadar on 15 Dec. The deck went into the subtitle;
  flourish separators dropped. No bio. Galatians 6:9 rendered in New Testament Hebrew style.
- Terms: Red-Green Alliance = ״הברית האדומה־ירוקה״; pro-lifers = ״מתנגדי הפלות (״פרו־לייף״)״; take the oath of office =
  ״יישבעו אמונים עם כניסתם לתפקיד״.
- Pass 2 (3 major, 13 minor): ״הפסד פשוט אינו אפשרות״ reads "a simple loss" → ״אינו בא בחשבון כלל״. A one-word title
  (״החזיקו מעמד״) needs a second half that says what the piece is about. ״תוצאה של בחירות אחת״ clashes in number →
  ״מערכת בחירות אחת״. "woke" was dropped at its first use. The reviewer flagged ״שום דבר מזה לא יהיה קל.״ as added,
  but it is in the source: prepare.py dropped the one-line paragraph again.

### 2026-12-17 · 2026-12-04-vance-the-era-of-rationalization-is-over
- JD Vance's Samford University speech (Commonplace), about 5,900 words. Reader comments dropped; the caption became
  the image alt text. The source itself repeats part of P21 in P23 and a sentence of P55 in P49: kept. Scripture: Genesis
  3:6 in the original Hebrew; John 8:32, Galatians 5:13 and 6:9 in Hebrew NT style. Tolkien's last line ״ובכן, חזרתי״.
- Name: ״ג׳יי. די. ואנס״ (Hebrew Wikipedia and six earlier posts), not ״ג׳יי די ואנס״. Samford needs ״שבאלבמה״: the
  back-translator read it as Stanford. Birmingham = ״ברמינגהאם שבאלבמה״.
- Title ״עידן התירוצים תם״: ״רציונליזציה״ alone in a title reads as economic streamlining or rationalism.
- Terms: super intelligence = ״בינת־על״; universal destination of goods = ״הייעוד האוניברסלי של הטובין״; wage slaves =
  ״עבדי שכר״; "the legislature" (Congress) = ״הקונגרס״; "in our own country" = ״במולדתנו״ (not ״בארצנו שלנו״: double
  possessive). Several ״בארץ הזאת״ for the US were rewritten before qc.
- Pass 2 (2 major, 30 minor): "fight for American health care" ≠ ״בריאותם״ (their health). Fix-checker: ״במקרה טוב״ means
  "at best", not "by chance"; ״חתרני״ is subversive, not pernicious; ״להסיח את הדעת מ״ is reflexive → ״את תשומת הלב״.
- Not translated today: Heritage "Republican Motherhood" (failed: the known Heritage extraction bug, text lost around
  footnotes and italic spans) and Lowry's NR column on Vance (paywalled, sign-in wall).

### 2026-12-17 · 2026-12-02-nationalpulse-hungarys-dark-horse-in-the-deadlocked-un-secretary-general-race
- The National Pulse analysis, no named author (credited to the editors), about 950 words; Pulse+ box and comments
  dropped. Brand cover.
- Terms: Security Council straw-poll "encourage" / "discourage" = ״עידוד״ / ״אי־עידוד״ (״ריפוי ידיים״ is an idiom, not a
  ballot option); maverick = ״שובר מוסכמות״ (״עצמאי״ reads "self-employed"); "orthodoxies" = ״דוגמות״ (״אורתודוקסיות״ reads
  as Jewish Orthodoxy); "nationalist reformer" = ״רפורמטור לאומי״.
- Pass 2 (1 major, 16 minor): a title ״...במרוץ לאו״ם״ must say the race is for Secretary-General. "Sources told this
  publication" must not become ״אמרו לנו״: on השמרן it reads as our own scoop; name the outlet. "understands" is a hedge.

### 2026-12-18 · 2026-12-03-stepman-woke-is-back-the-lefts-attack-on-john-wayne-is-just-the-beginning
- Daily Signal column, about 830 words. Queue URL was malformed (two URLs glued); extracted from the clean dailysignal.com
  URL. Summary bullets, "Trending" box and promo dropped.
- Title: a cut-down ״ג׳ון ויין הוא רק ההתחלה״ is undecodable (beginning of what?) and drops the attacker; final
  ״מתקפת השמאל על ג׳ון ויין היא רק ההתחלה״.
- Terms: "dishonored" ≠ ״יבוזו״ (reads "despised" or, unvowelled, "plundered") → ״יושפלו״; "coiled like a snake" =
  ״מכורבל כנחש״ (״מפותל״ = winding); "unleash a culture war on" = ״לפתוח במלחמת תרבות נגד״; "racially essentialist" =
  ״מהותנות גזעית״ (not ״גזעני מהותני״); "more productive" = ״מועיל יותר״ (not ״פורה״); "stand for civilization" = ״ניצבים
  לצד הציוויליזציה״. Red/blue and "the Duke" need a first-use gloss for Israeli readers.
- Connectives added to pass qc must carry a relation the English has: reviewer removed an added ״אפוא״ and ״לפיכך״.
- Fox News David Marcus column on the same John Wayne story: skipped as a duplicate of this one.

### 2026-12-18 · 2026-12-12-joshi-the-illusions-of-egalitarianism
- Hrishikesh Joshi, Desert Philosophy (Substack), about 3,000 words, on Kekes's *The Illusions of Egalitarianism*.
  Reader comments dropped; 16 block quotes restored as "> " (extraction lost the markers); one AVIF illustration dropped;
  Holodomor photo kept with a Hebrew caption. No author bio on the page, so none.
- Kekes's "merit" (desert) = ״ראויוּת (merit)״, never ״כשרון״ (talent), which collides with Rawls's "natural talents".
- Book titles: Rawls ״תאוריה של צדק״ (Hebrew Wikipedia), Nietzsche ״שקיעת האלילים״, ״מעבר לטוב ולרע״, Descartes ״הגיונות״.
- Calques caught: window-dressing ≠ ״קישוט חלון״ (״למראית עין״); shibboleth ≠ ״שיבולת״ (״אות ההיכר״); launchpad ≠
  ״כר זינוק״ (״קרש קפיצה״); "It would be one thing if" → ״אילו... ניחא״; "plausibly" ≠ ״באופן סביר״; "innocuous" ≠ ״תמימה״
  (״אינה מזיקה״); "disarming" = ״מפרקת מנשק״; "children of God" = ״ילדי האל״ (״בני האלוהים״ = Genesis 6 beings);
  "counterparts" ≠ ״עמיתיהם״. ״הכשרים״ (capacities) is a homograph of "kosher": use ״הכושר״.

### 2026-12-19 · 2026-12-15-holloway-jd-vance-and-the-future-of-the-american-right
- The American Mind op-ed, about 1,050 words, defending Vance's Samford speech. Claremont disclaimer and related-post
  images dropped. Bio from the essay page (book title: ״אין חירות להוצאת דיבה״; libel = דיבה, not השמצה).
- The Vance passage it quotes is kept word for word as already published in our Samford post: the same speech must read
  the same on השמרן, even where a fix-checker would phrase it differently.
- Caught: "risk making it toxic" ≠ ״מסכנים את הפיכתה לרעל״ (that means endangering the outcome) → ״עלולים להפוך אותה״;
  golden ticket ≠ ״כרטיס זהב״ → ״מתכון בטוח״; ״פוליטיקה״ has no construct form ״פוליטיקה הבחירות״; "conservative
  orthodoxy" ≠ ״הדוגמה״ (reads "the example"); politically viable = ״בעל סיכוי פוליטי״, not ״בר־קיימא״; "in modern
  times" ≠ ״בעת החדשה״ (a period name); "cost him the election" ≠ ״עלו לו בהפסד״ → ״פגעו בו בבחירות״.

### 2026-12-19 · 2026-12-01-gottfried-how-the-neoconservatives-clung-to-power
- Chronicles essay, about 2,800 words. Hard-line opinion from a mainstream conservative outlet, so translated per Hadar's
  15 Dec rule. No author bio on the page.
- "Jewish nationalists" = ״יהודים לאומיים״: the first draft had ״לאומנים״, caught before qc. Never ״לאומן״.
- Title: ״בשלטון״ alone reads as government; the essay is about power inside the movement → ״כך נאחזו הניאו־שמרנים
  בשלטון בימין״ (״נאחזו״ keeps "clung").
- Caught: "Vance straddle" ≠ ״הפיסוק״ (punctuation!) → ״התמרון הכפול״; propositional nation = ״רעיונית״ (glossary);
  Schmitt = ״המושג של הפוליטי״; grist for the mill = ״מביאה מים לטחנתם״; fishing expedition = ״לחטט בעברו״;
  "used to excess" ≠ ״נעשה בה שימוש״ → ״נשחקה מרוב שימוש״; "in relative terms" ≠ ״במונחים יחסיים״ → ״כעניין יחסי״;
  the Warren Court needs ״בית המשפט העליון בראשות ארל וורן״.
- Not translated today: WaPo Ten Commandments report (paywalled, 381 words came through) and The Atlantic data-center
  piece (failed: Cloudflare bot check, Firecrawl 403).

### 2026-12-20 · 2026-12-11-feser-ai-is-not-intelligent
- Edward Feser, First Things (NatCon-hosted PDF of the web page), about 1,600 words. Site navigation, sidebar and
  footer stripped; PDF line breaks joined. Bio from the page. No images, so brand cover.
- Terms: Chinese Room = ״החדר הסיני״ and intentionality = ״התכוונות״ (Hebrew Wikipedia); simulation/simulate =
  ״הדמיה/לדמות״ throughout, including the subtitle (not ״לחקות״); "manipulate symbols" = ״לטפל בסמלים״, not ״לתפעל״
  (operating a machine); "reduce X to" = ״להסביר כ... בלבד״ / ״לפרק ל...״, not ״לצמצם״; "doing arithmetic" = ״ביצוע
  פעולות חשבון״ (bare ״חשבון״ reads as a bill); "Now," in an argument = ״ובכן,״, not ״והנה,״; ״משמעות״ is feminine
  (״מובנית״). Penn and Teller need ״צמד הקוסמים״ for Israeli readers.
- An English sentence quoted inside Hebrew needs its question mark at the end plus an LRM mark.

### 2026-12-20 · 2026-12-16-duke-magas-thot-leaders
- Amber Duke, State of The Day (Substack), about 1,800 words. The paywall marker was only the upgrade box; the full text
  came through. Reader comments and "More from" dropped.
- Title: the English puns on a sexual slur ("thot"); the Hebrew title does not render it. ״משפיעניות הימין״ alone reads as
  the Israeli right → ״הימין האמריקני״. Same for ״הגבול הדרומי״ → ״של ארצות הברית״.
- Repentance = ״חזרה בתשובה״ (bare ״תשובה״ reads "answer"); qualification = ״כישור״, not ״הכשרה״ (training); "quite a
  stretch" = ״מוגזמת למדי״ (not ״מתיחה״, not ״מרחיקת לכת״); "dismissed as trolling" = ״פטרה כטרולינג״ (״ביטלה״ is a
  calque); ״קנאים״ reads "zealots" → ״מקנאים״; feminization = ״פמיניזציה״; a woman contact = ״אשת קשר״.
- qc connectives: reviewer removed an added ״הרי״ and ״אפוא״ with no English relation; replaced by ״יתר על כן״ (English
  "also") and ״שכן״ (the line explains the one before).
- Not translated: nothing failed today; Jordan Peterson (Deseret) and Domenech (Daily Wire) stay queued.

### 2026-12-21 · 2026-12-16-tomco-jordan-peterson-makes-the-case-for-belief
- Deseret News profile by Brigham Tomco, about 6,000 words: Peterson's first interview after 17 months of illness.
  Summary bullets at the top dropped; the five photos kept. No author bio on the page.
- Title: ״ג׳ורדן פיטרסון שב מן התהום״ said the opposite of the essay (he is still in the pit) → ״ממעמקים: ג׳ורדן פיטרסון
  והטיעון בעד אמונה״. A title must not resolve what the essay leaves open.
- "white nationalist": first draft had ״לאומן״ (forbidden) and the glossary's ״גזען לבן״ shifts the meaning → ״דוגל
  בלאומיות לבנה״. Fix the glossary entry.
- Caught: conspiracists = ״הוגי קונספירציות״ (״קונספירטורים״ = conspirators); prescient ≠ ״נבואיות״ (the next line is
  about prophecy) → ״מרחיקות ראות״; bristles = ״מתקומם״ (not ״מזדקף״); bad actors = ״גורמים זדוניים״; group-based
  thinking ≠ ״חשיבה קבוצתית״ (groupthink); religionists ≠ ״אנשי דת״ (clergy); bigot ≠ ״קנאי״ (zealot); catastrophist =
  ״קטסטרופיסט״, not ״נביא זעם״; grace before a meal ≠ ״ברכת המזון״ (the Jewish blessing after); ark ≠ ״כתיבה״ (reads
  "writing") → ״כתיבת נח״; sect ≠ ״כת״ (cult) → ״זרם״; accreditation = ״הסמכה״; plural ״אוניברסיטאות״; martyrdom = ״מות
  קדושים״ (not ״קידוש השם״, a Jewish term); marital divorce ״גירושים״ trips the deportations glossary check → ״פירוק נישואים״.
- Not translated today: Domenech, Daily Wire (paywalled, members wall); Restoring the West "Oxford is Shaping Britain's
  Future" (failed: invalid TLS certificate and Firecrawl 500).

### 2026-12-22 · 2026-08-04-walker-the-neutrality-myth-liberty-order-and-the-common-good
- Andrew T. Walker, The Daily Wire, about 2,700 words. Trailing reader comment and X handle dropped; bio from the
  essay's own author box ("Managing Editor" = ״העורך המנהל״, not ״העורך הראשי״).
- common good = ״טובת הכלל״ throughout (it gets a glossary entry); thick/thin = ״עבה/דלה״; intrinsic goods = ״טובין בעלי
  ערך עצמי״, kept apart from substantive = ״מהותי״; proceduralism and "procedures" must share one root (״פרוצדורליזם/נהלים״
  broke the link → ״הליכים פורמליים״).
- Caught: "harbors no doubts" ≠ ״אינו חושש מספקות״ (is not afraid of doubts); ״אינה רשות״ reads "is not an authority" →
  ״אינה עניין של בחירה״ (quote changed with it); ״השגחתו החסודה״ (pious) → ״הרחומה״; "post-Fall" needs the Fall named
  (״החטא הקדמון״); ״לנהל של ממש״ is broken (של ממש modifies nouns); imperative ״היה ברור״ reads as past → ״אמור בבירור״;
  "culture war" = ״מלחמת התרבות״ (singular, US-POLITICS.md). Subtitle: a two-word phrase is ״צירוף״, not ״מילה״.

### 2026-12-22 · 2026-07-21-munoz-the-founders-and-the-common-good
- Vincent Phillip Muñoz, First Things, about 4,100 words. No author bio on the page, so none. Founders' quotations
  (Hamilton, Wilson, Madison, Jefferson, Seabury) are our own translations.
- Title: bare ״האבות המייסדים״ reads as Israel's founders → ״האבות המייסדים של אמריקה״. Same trap: bare ״יום העצמאות״
  is Israel's → ״יום העצמאות האמריקני״. Any American "national" noun that has an Israeli twin needs the country.
- liberty/license = ״חירות/הפקרות״; natural-rights republicanism = ״הרפובליקניזם של הזכויות הטבעיות״, glossed once as
  self-government, not the party. "The Farmer Refuted" = ״הפרכת האיכר״ (not ״האיכר המופרך״); A. W. Farmer = "A Westchester
  Farmer"; Seabury was loyal to the British crown (״הנאמן לכתר האמריקני״ was wrong). Brackets in a quotation only where
  the source has them. Shortening ״של״ by construct forms broke ״לגופם או לרכושם של אחרים״ and ״גבולותיה ואת היקפה של״:
  keep ״של״ where a parallel suffix depends on it.

### 2026-12-22 · 2026-08-03-cline-a-catholic-moment-or-an-evangelical-century
- Timon Cline, First Things, about 1,170 words. No author bio on the page.
- Repeat mistake (already in the 2026-12-02 entry): converts ≠ ״מומרים״ (apostates) → ״מצטרפים לכנסייה״; doctrinally ≠
  ״דוקטרינרי״ (doctrinaire). Searched all posts: the three other hits are correct uses (apostates from Islam; doctrinaire
  economics; Hanson's "converts" in scare quotes). Both now have glossary entries.
- Caught: "past half century" first drafted as ״חצי היובל״ (25 years!); frontier ״פרוטסטנטיות הספר״ reads "of the Book" →
  pointed ״הסְּפָר״; steeple = ״מגדל פעמונים״, not ״צריח״ (minaret/turret); "in recent days" = ״לאחרונה״, not ״בימים
  האחרונים״; "poster children", "punched above its weight", "ecosystem" are calques; "prodigal children" = ״בניה האובדים״.
  Obergefell and Dobbs glossed for Israeli readers; "Americanism" glossed as the heresy Leo XIII condemned.
- Not translated today: none failed; all three queued items done.

### 2026-12-23 · 2026-08-03-adams-no-one-failed-harder-during-covid-than-our-media
- Becket Adams, The Hill, about 1,000 words; hard-line media-criticism column, translated per the 15 Dec rule. Bio from
  the essay's own closing line; related-story thumbnails and the copyright line dropped.
- Title: ״אף אחד לא נכשל בקורונה יותר מהתקשורת״ reads as the Israeli media ("failed in Corona") → ״העיתונות שהמליכה
  את פאוצ׳י״. Same TITLES.md §9 trap as the Founders title yesterday: a bare national noun needs its country or a name.
- pleading the Fifth = ״שמר על זכות השתיקה / נשען על התיקון החמישי״, not ״נאחז״ (desperation the English lacks);
  accountability = ״דין וחשבון״ throughout (not ״אחריות״); "failed the public" ≠ ״הכשילה״ (made it stumble) → ״כשלה
  בחובתה כלפי הציבור״; "talking point" ≠ ״מסר תעמולה״; "originated" ≠ ״נוצר״ (reads "engineered") → ״מקורו״; hacks =
  ״כתבלבים״; "editors Dean Baquet" → ״העורכים, דין באקה,״ (else ״עורכי דין״). An unnamed person keeps the source's
  (non-)gender: generic masculine, no facts from outside the essay.

### 2026-12-23 · 2026-08-02-oneill-the-overwhelming-migrant-blitz-on-spain
- Brendan O'Neill, New York Post (adapted from Spiked), about 1,150 words; polemical column, translated faithfully.
  Advertisement lines, newsletter box and image captions dropped; three photos kept.
- Israeli-loaded words: "illegal arrivals" ≠ ״מסתננים״; "newspaper of record" ≠ ״עיתון רשומות״ (Israel's gazette) →
  ״עיתון דגל״; "invaded" in a headline ≠ ״פלושה״ (squatted land) → ״תחת פלישה״; keffiyeh = ״כאפייה״ (״כפייה״ =
  coercion); red rag = ״סדין אדום״; euphemism with the article = ״הלשון הנקייה״. Keep the author's register: "intruded"
  is not ״פלשו״, "soft-touch" is ״טרף קל״, "inertia" is ״חוסר מעש״, not ״אוזלת יד״.
- Title must name the migrants (״הסתערות המהגרים על סאוטה״); bare ״ההסתערות״ reads military.
- Not translated today: Manno, Washington Monthly, "The Quiet Redesign of the Bachelor's Degree": skipped, not right for
  השמרן (centre-left policy explainer by a Progressive Policy Institute adviser, no conservative argument).

### 2026-12-24 · 2026-07-28-hanson-the-socialist-monster-awakens
- Victor Davis Hanson, American Greatness, about 1,800 words; the page itself starts at the first subhead (reviewer
  checked the live page). Bio from the essay's author box, book titles glossed in Hebrew.
- Caught: "lower the bar for extremism" went through three wrong drafts (״הנמיכו את רף הקיצוניות״ reads "reduced
  extremism"; "the bar above which one is extreme" inverts it) → ״הרחיקו את הגבול שמעבר לו נחשבת עמדה לקיצונית״. Any
  "bar" idiom: say which way the line moved. "would-be assassin" ≠ bare ״מתנקש״ (reads as a successful one); "how this
  plays out" ≠ ״איך מסתדר״ → ״לאן יוביל״; "canonization" ≠ ״הקדשה״ (dedication) → ״העלאה לדרגת קדוש״; "hoaxes" ≠
  ״מתיחות״ (pranks); minority leader = ״מנהיגת המיעוט״; US Cabinet ≠ ״הקבינט״ → ״הממשלה״; "born ... by" = ״נוצרו״.
  Glossary checks caught deportations = ״גירוש״ (not ״גירושים״) and Middle America = ״אמריקה העממית״.
- Counted connectives are qc.py's list only: ״יתרה מזו״ and ״במילים אחרות״ do not count; ״יתר על כן״, ״כלומר״ do.

### 2026-12-24 · 2026-07-27-kahn-bring-back-the-hollywood-asshole
- Joseph Kahn, The Hollywood Reporter, about 1,400 words; brash, profane first column by a music-video director. Bio from
  the essay's closing line; related stories and the subscribe line dropped; five photos kept.
- "asshole" = ״מניאק״ (register kept); "Stop fucking around" = ״תפסיקו לזיין את השכל״. "having a soul" ≠ ״להחזיק נשמה״
  (barely alive) → ״להיות בעלי נשמה״. Connective padding must fit the register: ״ברם״ and ״לפיכך״ were too stiff for a
  brash column, and "But." as a punchline stays ״אבל.״; find counted connectives where the English has a real joint.
- Glosses must be right: Dan Lin heads Netflix's film division, not "content"; Vanguard is an asset manager (״ענקית
  ההשקעות״), not a fund; Kirkland = Costco's house brand.
- Not translated today: Kimball, "The Rise and Fall of Anthony Fauci" (American Greatness), held for Hadar: it endorses
  a list of medical claims as fact (mRNA shots dangerous, ivermectin worked). Mead, WSJ: paywalled. Basham, CBN "Inside
  Middle Earth": skipped, a 2003 article re-dated 22 Dec 2026 by a site migration.
