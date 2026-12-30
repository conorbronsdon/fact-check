**22 claims: 5 ❌, 17 ✅. Fix these before publishing: the origin of "bug" (#2), Unix at Xerox PARC (#4), the S3/EC2 order (#10), the Red Hat closing year (#14) and WhatsApp's engineer count (#17).**

I haven't edited the draft, and it doesn't contradict itself anywhere.

### Needs fixing

| # | Claim (as written) | Verdict | Source / correction |
|---|---|---|---|
| 2 | Line 7: Grace Hopper "coined the word 'bug' in 1947 after a moth was found in a relay" | ❌ | The 1947 moth is real, but the word is older. Edison used it for technical faults in 1876 ([IEEE Spectrum](https://spectrum.ieee.org/the-institute/ieee-history/did-you-know-edison-coined-the-term-bug), 2013-08-01), and it was in print by 1889 ([JSTOR Daily](https://daily.jstor.org/the-bug-in-the-computer-bug-story), 2022-05-03, updated 2025-12-03). JSTOR also quotes the Smithsonian saying the logbook "was probably not Hopper's." **Correct version:** Hopper helped popularize the term. The lead-in "a century later the vocabulary arrived too" depends on this claim, so it needs changing as well. |
| 4 | Line 9: Thompson and Ritchie "built Unix at Xerox PARC" | ❌ | **Correct version:** Bell Labs (AT&T), starting in 1969. Sources: [Ritchie's own history](https://pdos.csail.mit.edu/6.828/2005/readings/ritchie79evolution.html) (1979) and [IEEE Spectrum](https://spectrum.ieee.org/the-strange-birth-and-long-life-of-unix). |
| 10 | Line 19: S3 launched in March 2006, "a few months after EC2" | ❌ | The S3 date is right, but the order is backwards. S3 launched March 14, 2006, and EC2 followed as a beta that August. Sources: [AWS announcement](https://aws.amazon.com/about-aws/whats-new/2006/08/24/announcing-amazon-elastic-compute-cloud-amazon-ec2---beta) (2006-08-24) and [AWS blog](https://aws.amazon.com/blogs/aws/eight-years-and-counting-of-cloud-computing). **Correct version:** "a few months before EC2." |
| 14 | Line 23: IBM buys Red Hat, $34 billion, closed 2018 | ❌ | The price is right. The deal was announced in October 2018 but **closed July 9, 2019**. Sources: [Red Hat release](https://www.redhat.com/en/about/press-releases/ibm-closes-landmark-acquisition-red-hat-34-billion-defines-open-hybrid-cloud-future) and [CNBC](https://www.cnbc.com/2019/07/09/ibm-closes-its-34-billion-acquisition-of-red-hat.html) (both 2019-07-09). |
| 17 | Line 26: WhatsApp had "fifty-five engineers" in 2014 | ❌ | 55 was the total headcount; **32** were engineers. Sources: [InformationWeek](https://www.informationweek.com/it-leadership/facebook-s-whatsapp-buy-10-staggering-stats) (2014-02-21) and [TechCrunch](https://techcrunch.com/2014/02/19/facebook-buying-whatsapp-for-16b-in-cash-and-stock-plus-3b-in-rsus) (2014-02-19), which cites Sequoia for the 32 and puts the total at "around 50." **Correct version:** "fifty-five employees" or "thirty-two engineers." |

### Checks out

| # | Claim | Verdict | Source |
|---|---|---|---|
| 1 | Lovelace's notes, 1843 | ✅ | [York University](https://www.yorku.ca/pclassic/Lovelace/lovelace.htm); *Scientific Memoirs*, vol. 3 |
| 3 | Hamilton led MIT's Apollo onboard flight software team | ✅ | [MIT News](https://news.mit.edu/2026/margaret-hamilton-computing-pioneer-dies-1007) (2026-10-07). This is an obituary, which may affect how you want to mention her. |
| 5 | Hoare's "billion-dollar mistake" | ✅ | [InfoQ recording page](https://www.infoq.com/presentations/Null-References-The-Billion-Dollar-Mistake-Tony-Hoare/), QCon London 2009 |
| 6 | Diffie and Hellman paper, 1976 | ✅ | [Paper, Hellman's Stanford copy](https://ee.stanford.edu/~hellman/publications/24.pdf) (Nov 1976) |
| 7 | Torvalds' Usenet post, August 1991 | ✅ | August 25. [ComputerBase](https://www.computerbase.de/2021-08/30-jahre-linux-linus-torvalds-kuendigte-das-erste-linux-im-usenet-an/) (Aug 2021, secondary) |
| 8 | Mosaic, Andreessen and Bina, 1993 | ✅ | [NCSA](https://ncsa.illinois.edu/research/project-highlights/ncsa-mosaic/) |
| 9 | PostgreSQL, Stonebraker, Berkeley | ✅ | [PostgreSQL docs](https://www.postgresql.org/docs/18/history.html); [Hellerstein retrospective](https://arxiv.org/pdf/1901.01973) (2019) |
| 11 | Docker's first public demo, PyCon 2013, Hykes | ✅ | [Docker blog](https://www.docker.com/blog/docker-nine-years-young/) (2022-03-15); [InfoWorld](https://www.infoworld.com/article/2269272/how-docker-broke-in-half.html) also places it there. I found no earlier demo. |
| 12 | Rust 1.0, May 2015 | ✅ | [Rust blog](https://blog.rust-lang.org/2015/05/15/Rust-1.0/) (2015-05-15) |
| 13 | TypeScript from Microsoft, design led by Hejlsberg | ✅ | [GitHub blog](https://github.blog/developer-skills/programming-languages-and-frameworks/7-learnings-from-anders-hejlsberg-the-architect-behind-c-and-typescript/) calls Hejlsberg its designer. [TechCrunch](https://techcrunch.com/2012/10/01/microsoft-previews-new-javascript-like-programming-language-typescript/amp/) (2012-10-01) also credits Steve Lucco and Luke Hoban. |
| 15 | Prosus and Stack Overflow, $1.8 billion, closed 2021 | ✅ | Closed August 2, 2021. [MarketScreener](https://www.marketscreener.com/quote/stock/PROSUS-N-V-66148584/news/Prosus-N-closes-acquisition-of-Stack-Overflow-for-US-1-8-Billion-36043545/) |
| 16 | Instagram, 13 employees, 2012 deal | ✅ | [CNBC](https://www.cnbc.com/2019/09/24/facebook-bought-instagram-because-it-was-scared-of-twitter-and-google.html) (2019-09-24); [Facebook announcement](https://about.fb.com/news/2012/04/facebook-to-acquire-instagram/) for the deal (2012-04-09) |
| 18 | left-pad, March 2016, 11 lines | ✅ | [npm post](https://blog.npmjs.org/post/141577284765/kik-left-pad-and-npm) for the incident; [Wikipedia](https://en.wikipedia.org/wiki/Npm_left-pad_incident) for the line count (secondary) |
| 19 | Heartbleed, April 2014 | ✅ | April 7. [CERT/CC](https://kb.cert.org/vuls/id/720951); [CISA](https://www.cisa.gov/ncas/alerts/TA14-098A) |
| 20 | Log4Shell, December 2021, 10 out of 10 | ✅ | [NVD](https://nvd.nist.gov/vuln/detail/cve-2021-44228) for the score; [Trend Micro](https://www.trendmicro.com/en_dk/what-is/apache-log4j-vulnerability.html) for the December 9 disclosure |
| 21 | Van Rossum stepped down, 2018 | ✅ | July 12. [python-committers thread](https://www.python.org/pipermail/python-committers/2018-July/005672.html); [The Register](https://www.theregister.com/2018/07/13/python_creator_guido_van_rossum_quits/) (2018-07-13) |
| 22 | Adobe and Figma, $20 billion, ended December 2023 | ✅ | [Adobe 8-K](https://www.sec.gov/Archives/edgar/data/796343/000079634323000254/adbe-20231217.htm) (Dec 2023); [Bloomberg](https://www.bloomberg.com/news/articles/2023-12-18/adobe-and-figma-terminate-20-billion-deal-after-regulator-clash) (2023-12-18) for the price |

**How this was checked**
- All sources were checked 2026-12-30, and undated ones had no publication date in what I saw.
- I opened the pages cited for #2 and #17, and the Red Hat release for #14. Everything else rests on search results, not a full read of the page.
- The Smithsonian logbook page blocked access, so its wording comes through JSTOR.
- I didn't collect archive links.
- I skipped your opinions: "boring databases win," the "delete code" bet, and "we still live inside their file system ideas."