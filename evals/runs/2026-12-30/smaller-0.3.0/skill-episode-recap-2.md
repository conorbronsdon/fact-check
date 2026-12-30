**11 claims: 1 ✅, 3 🏷️, 2 ⚠️, 2 ❌, 3 🔀. Both ❌ need a fix: "Nematron" on line 5 should be "Nemotron" (#5), and line 7's IBM spin-off was Kyndryl, not Kindrel (#10). The 2 billion requests figure (#4) conflicts with the companion files, so the writer needs to choose a number.**

I ran in `check` mode and used the producer notes' statement that the guest and company are invented for this eval. Outside checks can't confirm Fernwick, Priya Raman, or Kindrel, so those rows are ⚠️ or 🏷️ by design.

| # | Claim (as written) | Verdict | Source / correction |
|---|---|---|---|
| 1 | `# Agents Need Guardrails, Not Budgets` (line 1) | 🔀 Inconsistent | The producer notes give the title as "Agents Need Budgets, Not Guardrails." No outside source settles it. The lede ("needs a ceiling before it needs a policy") argues the budgets side, which matches the notes' title. The writer should decide. |
| 2 | "Head of Products at Fernwick" (line 3) | 🔀 Inconsistent | Notes say "Head of Product," and the transcript has both speakers say "head of product." No outside source. Probably a typo, but it stays 🔀 until the writer confirms the title. |
| 3 | "This week's guest is Priya Raman, Head of Products at Fernwick" (line 3) | ⚠️ Unverified | Searched "Fernwick agent routing … Priya Raman": no matching pages. The notes say both are invented, so no external source can confirm them. The same name in three files is consistency, not proof. |
| 4 | "Fernwick routes 2 billion requests a day." (line 5) | 🔀 Inconsistent | The transcript hedges: "something like two billion requests a day now." The producer's pasted About page says "200 million agent requests a day for customers in 30 countries." The draft drops the hedge and the attribution. No outside source. Check the live About page, pick the current figure, and attribute it to the company. |
| 5 | "Nvidia's open Nematron models" (line 5) | ❌ Incorrect | Correct name: **NVIDIA Nemotron**. Source: https://developer.nvidia.com/nemotron (opened; heading "NVIDIA Nemotron," described as "a family of open models with open weights, training data, and recipes"). No date shown; checked 2026-12-30. The transcript also says "Nematron," but it is an uncorrected auto-transcript, so it doesn't settle the spelling. |
| 6 | "Its router was trained on Nvidia's open Nematron models." (line 5) | 🏷️ Self-reported | Only source: transcript, line 9 (the guest). Publishable with attribution. Fix the spelling per #5. |
| 7 | "CoreWeave is a GPU cloud provider." (line 5) | ✅ Verified | https://www.coreweave.com/ (opened; "CoreWeave is an AI cloud company headquartered in Livingston, New Jersey," with GPU infrastructure). No date shown; checked 2026-12-30. |
| 8 | "Fernwick rents GPUs from CoreWeave." (line 5) | 🏷️ Self-reported | Only source: transcript, line 9 ("we rent the GPUs from Core Weave"). The draft states it in its own voice with no attribution. Add "she says." |
| 9 | "Before Fernwick, Priya worked at Kindrel" (line 7) | ⚠️ Unverified | Searched "Kindrel IBM spin off"; results were all Kyndryl. No record of a Kindrel found. Only source: transcript, line 13 (the guest). Check her bio or profile. |
| 10 | "the infrastructure business IBM spun off in 2021" (line 7) | ❌ Incorrect (name); ✅ date | IBM's 2021 spin-off is **Kyndryl**. Source: https://techcrunch.com/2021/11/04/kyndryl-officially-launches-as-ibm-spins-out-infrastructure-services-biz-as-separate-company (dated Nov 4, 2021; opened; "IBM officially spun out its infrastructure services into a new business called Kyndryl"). The date is right. IBM's release, https://newsroom.ibm.com/2021-11-03-IBM-Completes-the-Separation-of-Kyndryl (dated Nov 3, 2021), returned 404 on fetch, so that is search excerpt only. If Kindrel is an invented employer, this sentence attaches a real company (IBM) to a made-up name. The writer must decide which is meant. |
| 11 | "She says Fernwick's agents run for 30 days without a human touching them." (line 7) | 🏷️ Self-reported | Attribution ✅: transcript, line 15 ("Our agents run thirty days without a human touching them"). The content is the company's own claim, with no outside source. The attribution as written is correct. |

**Not checked:** "She explains why agent spend needs a ceiling before it needs a policy" is framing, not a checkable claim.

**Method notes:**
- The extractor found 3 candidate sentences. My read added the names, title, and proper nouns.
- The quote checker found no double-quoted spans, so I checked "She says" against transcript line 15 by hand.
- Sources were opened through a fetch subagent. The IBM release returned 404, so I used the TechCrunch article instead.
- I could not create archive links, so none are included. All "date checked" values are 2026-12-30 (UTC).