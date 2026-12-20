# Reciprocal HRC · Evidence map

**[Explore the interactive graph](https://konovalov-nk.github.io/radiance-evidence/)** · [Reply timeline](https://konovalov-nk.github.io/radiance-evidence/#audit) · [Code history](https://konovalov-nk.github.io/radiance-evidence/#contribution) · [Sources](https://konovalov-nk.github.io/radiance-evidence/#evidence)

This is a public-source review of the December 20, 2026 discussion about Reciprocal Holographic Radiance Cascades. The person publishing this map participated in the discussion as [@br11k_dev](https://x.com/br11k_dev/status/2134493298307801144). The research and report were prepared with AI assistance. Check the linked records and [suggest corrections](https://github.com/konovalov-nk/radiance-evidence/issues).

## What did the announcement credit?

[The announcement](https://x.com/OrionReedOne/status/2134462440645808482) calls the work “a close descendant of Holographic Radiance Cascades.” It does not name **Rouli Freeman, Alexander Sannikov and Adrian Margel** or link to [their paper](https://arxiv.org/abs/2505.02041). A [September 17 wiki capture](https://web.archive.org/web/20260917212825/https://radiance.wiki/papers/holographic-rc) already credited all three. [Reed’s clarification](https://x.com/OrionReedOne/status/2134486833870553179) describing the work as an improvement preceded the request for attribution.

## Which code came from the other contributor?

The GitHub account that owns [Amitābha](https://web.archive.org/web/20251217222044/https://github.com/entropylost/amitabha) submitted [PR #1](https://github.com/OrionReed/radiance/pull/1). It added a ray visualizer, [later renamed Digital extensions](https://github.com/OrionReed/radiance/commit/dbbfe32aff46aadff57634d225fcc20fee852803). The [Reciprocal HRC directory](https://github.com/OrionReed/radiance/commits/main/site/reciprocal-hrc) has a separate history. The PR does not establish authorship of the algorithm.

The [first Amitābha commit](https://github.com/entropylost/amitabha/commit/9cd59953365cf3f17ea09dbefac3da15f6083048) displays `ReversedGravity` without a linked GitHub login. The [September 2024](https://web.archive.org/web/20240921085841/https://github.com/entropylost) and [November 2024](https://web.archive.org/web/20241115064457/https://github.com/entropylost) snapshots show `entropylost` with the same account ID before and after the commit. [Git names and account logins are different fields](https://docs.github.com/en/get-started/git-basics/setting-your-username-in-git).

## Who replied to whom?

| UTC, Dec 20 | Post |
|---|---|
| 03:37:13.941 | [@br11k_dev asks for attribution](https://x.com/br11k_dev/status/2134493298307801144) |
| 03:40:17.271 | [@CodyBennett replies to @yunqalus](https://x.com/CodyBennett/status/2134494067249631692) in another branch |
| 03:41:35.345 | [@CodyBennett replies directly to @br11k_dev](https://x.com/CodyBennett/status/2134494394715672651), quoting the previous reply |

The direct reply came **4 minutes and 21.404 seconds** after the request. The public data does not establish who saw which notification, whether the participants followed each other, who typed the replies, or whether the posts were automated or coordinated. No account takeover or payment for engagement was established.

## Inspect the records

Open `index.html` locally or use the site. Select an arrow or a node for supporting references. The 16 recovered posts are a partial record; the parent of the reply to @yunqalus was unavailable.

- [Graph](data/graph.json), [nodes](data/nodes.csv) and [edges](data/edges.csv): the same relationship may appear in several views.
- [References](data/references.json): dated source links and notes. Git dates are not independent publication timestamps. An archive establishes what was visible by the capture date.
- [Thread](data/thread.json): text and reply/quote fields from FxTwitter, with selected posts also checked via X oEmbed. IDs are strings. [X IDs](https://docs.x.com/fundamentals/x-ids) encode creation times, not reading or typing times.
- [Amitābha history](data/amitabha.csv): 109 distinct commits through `38b7ee2`, extracted from GitHub’s commit listings. Empty login fields represent `null`, not a deleted account.
- [Capture manifest](data/manifest.json): hashes and sizes of local captures. `sources/` paths in the data are inventory identifiers, not public downloads. Use the reference URLs for the originals. The [initial link list](data/links.txt) is a research log, not evidence of relationships.

Run `python3 verify.py` to check timestamp arithmetic, reply and quote IDs, references and the exported Git author fields. This checks internal consistency, not the truth of participants’ claims.
