---
title: "<Primary keyword first, promise second (≤60 chars)>"
slug: <kebab-case-primary-keyword>
description: "<≤155 chars, includes primary keyword, states the benefit>"
date: YYYY-MM-DD
author: "TradeVed Team"
cluster: <trading basics | candlesticks and charts | risk management | F&O explained | trading psychology | paper trading | market events explained | money basics | scams and safety>
primary_keyword: <...>
secondary_keywords: [<...>, <...>]
featured_image: featured.jpg   # 1200×630, made with tools/make_card.py type blog_featured
---

# <H1 = title>

<Intro, 2–3 short paragraphs: the reader's problem, why it matters now, what they'll get. Primary keyword in the first 100 words.>

> **Quick answer:** <40–60-word direct answer for AI/featured snippets.>

## <H2: What is X?>
## <H2: Why it matters for Indian beginners (with sourced data, e.g. SEBI F&O study)>
## <H2: How to … (numbered steps)>
| Option | Pros | Cons | Best for |
|---|---|---|---|
## <H2: Common mistakes>
## <H2: How TradeVed helps> (natural, 1 paragraph, only verified features, link to /waitlist)

## FAQs
### <Question 1 from People-Also-Ask>
<Answer, 40–80 words>
(6 questions)

## Sources
- <Title>, <publisher>, <date>: <URL>

*For education only. Not investment advice.*

Internal links to use where relevant: /paper-trading, /journal, /ai, /quiz, /quest, /glossary, /calculators, /waitlist

```html
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
 {"@type":"Question","name":"<Q1>","acceptedAnswer":{"@type":"Answer","text":"<A1>"}}
]}
</script>
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Article","headline":"<title>","datePublished":"YYYY-MM-DD","author":{"@type":"Organization","name":"TradeVed"},"publisher":{"@type":"Organization","name":"TradeVed","url":"https://www.tradeved.com"},"image":"https://www.tradeved.com/blog/<slug>/featured.jpg"}
</script>
```

meta.json: {"title_options":[3], "meta_description", "slug", "primary_keyword", "secondary_keywords", "internal_links", "featured_image", "featured_image_alt", "sources":[{url, used_for}], "keyword_research":{queries, paa, top5:[{url, covers, gaps}]}}
