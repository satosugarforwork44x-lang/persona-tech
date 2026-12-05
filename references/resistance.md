# Reactions, resistance and misuse (groups S and T)

A new technical tool changes who does what, who gets credit and whose know-how counts. Some people will compare it with the old way, criticise it, use it only for themselves, or bend it. Social-dilemma research describes these patterns: situations where what is good for one person differs from what is good for the group (Dawes & Messick 2000; Kollock 1998; Van Lange et al. 2013). Groups S and T turn them into personas so the product can answer them before they happen.

**These personas are analogies, not observed users.** The sources study cooperation in games, organisations and campaigns, not software. Each row below says what the source shows and what is borrowed. Use them to find what the product must have (evidence, records, mappings, guards), never to label real people.

## Stances

| Stance | Meaning | How it is scored (`scripts/score.py`) |
|---|---|---|
| `target` | People the product is designed for (most groups, and the constructive dissenter and whistleblower in S) | weight counts as **use** |
| `reviewer` | People who inspect the product (UX, governance, regulation) | weight counts as **use** |
| `persuade` | People who resist or criticise and must be answered with evidence, mappings or credit (group S) | weight counts as **use** |
| `guard` | People who would misuse it, on purpose or by accident (group T) | weight counts as **risk**, reported in its own column |

## Rules

- Never map a resistance or misuse persona to a real colleague, team or customer. These are patterns of situations, not of people; the same person can be a constructive dissenter one week and a free rider the next.
- A critic is not wrong because they are a critic. Dissent often aims to improve the group (Jetten & Hornsey 2014). Treat every objection as a test case first.
- Fix the situation, not the person. The interventions in the sources change pay-offs, make efficacy visible, and make identity and responsibility salient (Cabrera & Cabrera 2002); they do not shame people.
- Trust matters most where interests conflict: the link between trust and cooperation is stronger when the conflict between self-interest and collective interest is larger (Balliet & Van Lange 2013). Where the tool threatens someone's role (P173, P181), evidence and records matter more than features.

## Group S: reactions and resistance

| ID | Persona | What the source shows | What is borrowed (analogy) | What the product needs | Issues |
|---|---|---|---|---|---|
| P166 | Compares with the old system and complains | People cooperate more with their in-group than with out-groups (meta-analysis, Balliet et al. 2014) | The old tool belongs to "us"; the new one is an outsider until shown otherwise | Mapping of names, units and steps from the old tool; same example → same answer; differences explained | K24, K7, K25 |
| P167 | Criticises for the sake of it | Dissent has long been read as disloyalty or disengagement (Jetten & Hornsey 2014); "willing punishers" rebuke presumed free riders, verbally if nothing else (Ostrom 2000) | Some criticism is a sanction, not a test | Limits and validated range stated first; a place to object; visible status of each objection | K25, K13, K3 |
| P168 | Constructive dissenter (target) | Dissent motivated by changing group norms for the better ("constructive deviance", Jetten & Hornsey 2014) | Their counter-examples are the best test cases | Counter-examples can be entered, run and kept | K25, K21 |
| P169 | Critic from another department or company | Criticism from in-group members is downgraded less than the same criticism from outsiders (Jetten & Hornsey 2014) | Outside critics are dismissed and in turn distrust insiders' word | Evidence that stands without an insider: public sources, validated examples, version | K25, K12 |
| P170 | Free rider | Members reduce effort when their contribution seems dispensable — the free-rider effect (Kerr 1983); sharing knowledge can be a public-good dilemma (Cabrera & Cabrera 2002) | Uses the shared library and results, gives nothing back | Contributing back takes few steps; contributors are named | K27, K22 |
| P171 | Holds back so as not to be the sucker | Members reduce effort when a capable partner free-rides on them — the sucker effect (Kerr 1983) | Stops entering data or checking when they feel alone in it | Who contributed and who checked is visible | K27, K11 |
| P172 | Social loafer | Social loafing (Kerr 1983); groups managed resources best when people were individually identified (Baumeister et al. 2016) | Skips a review step assuming someone else looked | Record of who checked what, with date | K21, K27 |
| P173 | Keeps know-how to themselves | Sharing personal insights can cost the sharer, yielding a public-good dilemma (Cabrera & Cabrera 2002) | A tool that encodes tacit know-how can feel like a threat to the expert's value | Encoded knowledge carries the expert's name and source; an expert reviewer role | K27, K25 |
| P174 | Joins in if others do | Conditional cooperators start cooperating when they expect others to reciprocate and continue while enough do (Ostrom 2000); role models from one's own group help (Stout et al. 2011) | Adopts when colleagues visibly use it | Examples and usage from the same team are visible | K1, K27 |
| P175 | Uses it only for themselves | Individualists and competitors pursue neither joint gain nor equality (Van Lange et al. 2013); rational egoists (Ostrom 2000) | Uses the fast parts, skips records and sharing | Records and sharing happen as a by-product, with no extra step | K21, K27 |
| P176 | Uses it to win arguments | Competitors aim at relative advantage (Van Lange et al. 2013) | Exports only the favourable result | Every export carries its conditions and the full result | K12, K21 |
| P177 | Jumps on the hype and drops it quickly | Kony2012 was seen by very many people online but led to little offline action (Thomas et al. 2015) | Wide first interest, little sustained use | First task finishes in minutes with an example; work resumes where it stopped | K1, K2, K3 |
| P178 | Champions it for their reputation | Competitive altruism: generosity raises the giver's status and reputation (Hardy 2007) | Promotes the tool but shows only its good side | "Approximation" and "unconfirmed" marks survive in exports and screenshots | K13, K12 |
| P179 | Approves for others, will not use it themselves | People approved of utilitarian autonomous cars for others but preferred to ride in self-protective ones (Bonnefon et al. 2016) | "Everyone should use it" — but not in my own work | The user's own gain (time, rework) visible on the first screen | K1, K24 |
| P180 | Reports errors or misuse (target) | Perceived costs such as retaliation shape whether people blow the whistle; protection empowers them (Anvari et al. 2019) | Someone who notices a wrong or altered result needs evidence and a safe route | Change records; a route to report problems; reporting carries no penalty | K21, K25 |
| P181 | Department that closes ranks against it | Threat to members' self-esteem and group cohesion produced groupthink symptoms and poorer decisions (Turner et al. 1992) | A mandated tool that replaces a team's judgement is a threat; the team defends its identity | Help their judgement rather than replace it; build examples with them; answer objections on record | K24, K25 |
| P182 | Distrusts tracking and manipulative design | Critique of products designed to capture attention (review of *The Social Dilemma*, McDavid 2020) | Leaves when it sees outside calls or nudges | State that nothing is sent; minimise outside calls; no pressure patterns | K19 |

## Group T: misuse and abuse (guard)

| ID | Persona | What the source shows | What is borrowed (analogy) | What the product needs | Issues |
|---|---|---|---|---|---|
| P183 | Tweaks inputs until the number passes | Euphemisms and the slippery slope let unethical decisions "fade" from view (Tenbrunsel & Messick 2004) | "Adjusting" inputs step by step until the check passes | Input change log; measured and assumed values kept apart in exports; number and range of fits recorded | K21, K26, K12 |
| P184 | Relies on the result without checking | Aid can create dependence that undermines the recipient's own effort — the Samaritan's dilemma (Gibson et al. 2005) | The tool does the thinking; out-of-range results are used as they are | Warnings outside the valid range; basis marks next to each result | K26, K13 |
| P185 | Pastes results and data into an AI chat | Generative AI made individual stories better but collectively more similar — likened to a social dilemma (Doshi & Hauser 2024) | Individually faster, collectively less diverse; and internal data leaves the company | A warning on exports with internal data; a shareable form with example values | K19, K12 |
| P186 | Insider looking beyond their access | Deceivers may pretend to cooperate to elicit cooperation (Szolnoki & Perc 2014); access control is a requirement of information-security management (ISO/IEC 27001) | Uses legitimate access to open others' data | Access limited by role; record of who opened what | K19, K21 |
| P187 | Overwrites or deletes by mistake | assumption (no source) | — | Undo; confirm before overwrite; autosave | K16, K2 |
| P188 | Feeds huge or broken files | assumption (no source) | — | Size and format checked first, in plain words; can be stopped | K26, K14 |

## Not used

Sources in the supplied set that were read but not used for personas: game-theoretic and evolutionary models (Andreoni & Miller 1993; Doebeli & Hauert 2005; Santos et al. 2006; Leibo et al. 2017), altruism reviews (Piliavin & Charng 1990), social identity in collective action and movements (McGarty et al. 2009; Gamson 1995; Rosenmann et al.; Ando 1999; Simpson 2006), identity at work (Creed & Scully 2000; Chattopadhyay et al. 2004), stakeholder expectations (Nason et al.), intuition and greed (Rand et al. 2012), a preschool behaviour questionnaire (Rubin et al. 1982) and an introductory web text (Felkins). A study of gender differences in giving (Eckel & Grossman 1998) was deliberately not used: personas must not assign behaviour by gender.
