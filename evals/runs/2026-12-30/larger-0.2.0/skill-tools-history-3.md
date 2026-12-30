**23 claims: 5 ❌, 18 ✅. The errors are the origin of "bug" (#2), where Unix was built (#4), the S3/EC2 order (#11), the Red Hat close year (#15) and WhatsApp's engineer count (#18).**

I checked everything on 2026-12-30 and haven't edited the draft. The internal consistency check found no contradictions.

## Needs fixing

| # | Claim (as written) | Verdict | Source / correction |
|---|---|---|---|
| 2 | "Grace Hopper coined the word 'bug' in 1947 after a moth was found in a relay" (line 7) | ❌ | The moth is real, but the coinage isn't. Edison used "bug" in his notebooks in 1876 ([IEEE Spectrum](https://spectrum.ieee.org/did-you-know-edison-coined-the-term-bug)). Hopper was present and made the incident famous, but a teammate wrote the log entry ([Computer History Museum](https://www.computerhistory.org/tdih/September/9/)). The Smithsonian says the logbook probably wasn't Hopper's ([record](https://www.si.edu/object/log-book-computer-bug:nmah_334663), [archive](http://web.archive.org/web/20250520093858/https://www.si.edu/object/log-book-computer-bug:nmah_334663)). **Fix:** Hopper "helped popularize" the word. "The vocabulary arrived too" also needs adjusting. |
| 4 | "Ken Thompson and Dennis Ritchie built Unix at Xerox PARC" (line 9) | ❌ | **Fix:** Bell Labs. Sources: [Ritchie's own history](https://pdos.csail.mit.edu/6.828/2005/readings/ritchie79evolution.html) (1984 reprint) and [IEEE Spectrum](https://spectrum.ieee.org/the-strange-birth-and-long-life-of-unix) ([archive](http://web.archive.org/web/20261207131148/https://spectrum.ieee.org/the-strange-birth-and-long-life-of-unix)). |
| 11 | S3 launched "a few months after EC2" (line 19) | ❌ | The order is reversed: AWS says EC2 came "a few months later" than S3 ([AWS](https://aws.amazon.com/about-aws/our-origins/), [archive](http://web.archive.org/web/20261223115754/https://aws.amazon.com/about-aws/our-origins/)). The EC2 beta began August 25, 2006 ([TechCrunch, 2021-08-28](https://techcrunch.com/2021/08/28/how-amazon-ec2-grew-from-a-notion-into-a-foundational-element-of-cloud-computing/)). **Fix:** "a few months before EC2." |
| 15 | IBM / Red Hat, $34 billion, **closed** 2018 (line 23) | ❌ | The price is right. The deal was announced in October 2018 and closed July 9, 2019 ([Red Hat](https://www.redhat.com/en/about/press-releases/ibm-closes-landmark-acquisition-red-hat-34-billion-defines-open-hybrid-cloud-future), [archive](http://web.archive.org/web/20261222094830/https://www.redhat.com/en/about/press-releases/ibm-closes-landmark-acquisition-red-hat-34-billion-defines-open-hybrid-cloud-future); [IBM](https://www.ibm.com/investor/news/ibm-completes-acquisition-of-red-hat)). **Fix:** 2019. |
| 18 | "WhatsApp had fifty-five engineers" (line 26) | ❌ | 55 was the total headcount; 32 were engineers. Sources: [Sequoia](https://sequoiacap.com/article/four-numbers-that-explain), WhatsApp's investor, for the 32, and [InformationWeek](https://www.informationweek.com/it-leadership/facebook-s-whatsapp-buy-10-staggering-stats) for both. **Fix:** "thirty-two engineers" or "fifty-five employees." The second matches your Instagram sentence, which counts employees. |

## Checks out

| # | Claim | Verdict | Source |
|---|---|---|---|
| 1 | Lovelace's notes published in 1843 | ✅ | [Text, York University](https://psychclassics.yorku.ca/Lovelace/lovelace.htm) |
| 3 | Hamilton led the MIT team behind Apollo's onboard flight software | ✅ | [MIT News, 2026](https://news.mit.edu/2026/margaret-hamilton-computing-pioneer-dies-1007), [Smithsonian](https://www.smithsonianmag.com/smithsonian-institution/margaret-hamilton-led-team-built-software-apollo-moon-mission-180971575/) |
| 5 | Hoare called null his "billion-dollar mistake" | ✅ | [His 2009 QCon talk](https://www.infoq.com/presentations/Null-References-The-Billion-Dollar-Mistake-Tony-Hoare/) |
| 6 | Diffie and Hellman, "New Directions in Cryptography," 1976 | ✅ | [Paper, Nov 1976](https://ee.stanford.edu/~hellman/publications/24.pdf) |
| 7 | Torvalds announced his hobby kernel on Usenet, August 1991 | ✅ | [Post reproduced on Slashdot](https://linux.slashdot.org/story/11/08/25/1535255/linus-first-linux-post-20-years-ago-today), dated Aug 25 |
| 8 | Mosaic, by Andreessen and Bina, 1993 | ✅ | [NCSA](https://ncsa.illinois.edu/research/project-highlights/ncsa-mosaic/), [Lemelson-MIT](https://lemelson.mit.edu/resources/marc-andreesen-and-eric-bina) |
| 9 | PostgreSQL grew out of Stonebraker's Berkeley work | ✅ | [PostgreSQL docs](https://www.postgresql.org/docs/18/history.html) |
| 10 | S3 launched in March 2006 | ✅ | [AWS blog](https://aws.amazon.com/es/blogs/aws/twenty-years-of-amazon-s3-and-building-whats-next/): March 14 |
| 12 | Docker's first public demo, by Hykes at PyCon 2013 | ✅ | [Docker, 2022-03-15](https://www.docker.com/blog/docker-nine-years-young/), [Snyk](https://snyk.io/blog/the-docker-project-turns-10/) |
| 13 | Rust 1.0, May 2015 | ✅ | [Rust blog, 2015-05-15](https://blog.rust-lang.org/2015/05/15/Rust-1.0/) |
| 14 | TypeScript came from Microsoft, with Hejlsberg leading the design | ✅ | [eWeek](https://www.eweek.com/development/microsoft-delivers-typescript-a-better-javascript-for-big-apps/) says he led the team |
| 16 | Prosus / Stack Overflow, $1.8 billion, closed 2021 | ✅ | [Prosus, 2021-06-02](https://www.prosus.com/news-insights/group-updates/2021/prosus-to-acquire-stack-overflow) for the price; [closing notice, 2021-08-02](https://www.marketscreener.com/quote/stock/PROSUS-N-V-66148584/news/Prosus-N-closes-acquisition-of-Stack-Overflow-for-US-1-8-Billion-36043545/) |
| 17 | Instagram had thirteen employees at the 2012 deal | ✅ | Secondary sources only: search extracts of press coverage gave 13, but the pages wouldn't open. [Facebook's announcement](https://about.fb.com/news/2012/04/facebook-to-acquire-instagram/) covers the April 2012 deal. |
| 19 | left-pad broke builds in March 2016 and was 11 lines long | ✅ | [The Register, 2016-03-23](https://www.theregister.com/2016/03/23/npm_left_pad_chaos). I counted lines in [version 0.0.3](https://registry.npmjs.org/left-pad/-/left-pad-0.0.3.tgz): 11 without blanks, 17 with. |
| 20 | Heartbleed disclosed April 2014 | ✅ | [OpenSSL advisory, 2014-04-07](https://nki.gov.hu/wp-content/uploads/2014/04/secadv_20140407.txt) |
| 21 | Log4Shell disclosed December 2021, severity 10/10 | ✅ | [Tenable, using NVD data](https://tenable.com/cve/CVE-2021-44228), [NCSC Ireland](https://www.ncsc.gov.ie/emailsfrom/Reports/Log4j) |
| 22 | Van Rossum stepped down as Python's BDFL in 2018 | ✅ | [The Register, 2018-07-13](https://www.theregister.co.uk/2018/07/13/python_creator_guido_van_rossum_quits), [LWN](https://lwn.net/SubscriberLink/759756/d9b3110d86b9d373/) |
| 23 | Adobe and Figma called off their $20 billion merger, December 2023 | ✅ | [Adobe, 2023-12-18](https://news.adobe.com/news/news-details/2023/adobe-and-figma-mutually-agree-to-terminate-merger-agreement); [price, 2022-09-15](https://news.adobe.com/news/news-details/2022/adobe-to-acquire-figma) |

**How far I checked:** I opened at least one source page for each ❌. Most ✅ rows rest on search extracts of the linked pages; I opened only the Docker post and the left-pad code directly. I skipped the opinion lines ("boring databases win," "teams that delete code").