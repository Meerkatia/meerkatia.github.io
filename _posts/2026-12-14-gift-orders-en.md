---
layout: post
project: de-arsenal
project_name: de arsenal · libra
lang: en
date: 2026-12-14 09:00:00 +0900
permalink: /projects/de-arsenal/blog/gift-orders/
alt: /ko/projects/de-arsenal/blog/gift-orders/
title: "Every customer total matched. Two orders still went to the wrong people."
description: "A gift-order experiment with arche, fons and Libra shows how a customer-level SQL diff can miss a buyer swap."
---

Ada sends Ben a $20 gift. Ben sends Ada a $20 gift. If I credit each purchase to the recipient, can a sales report catch the mistake?

I tried it. **Comparing every customer total found zero differences. Comparing the same purchases by order ID found two.**

## Who gets credit?

For this report, the person who paid gets credit. A shipping report might care about the recipient. I fixed the rule before running the test. Each order’s customer ID must match its buyer.

I took three views from the [SQL example](/impact/) and changed one line.

```diff
- buyer AS customer_id,
+ recipient AS customer_id,
```

Ada spent $100 on herself and Ben spent $60 on himself. I kept those orders fixed and varied the gifts.

| Gifts (Ada to Ben / Ben to Ada) | Sales | Customers changed | Orders changed |
|---|---:|---:|---:|
| None | $160 | 0/2 | 0/2 |
| $20 / $20 | $200 | 0/2 | 2/4 |
| $30 / $10 | $200 | 2/2 | 2/4 |

Each fraction counts changed rows over compared rows. Total sales stayed constant across the SQL edit in all three cases.

## What the checks missed

**arche** compared two Git snapshots and traced the changed column.

```text
orders.customer_id
  → customer.customer_id
  → reporting.account
```

The affected list omitted the spending column, `reporting.value`. The sum expression stayed the same, but different orders fed each group. With unequal gifts, Ada went from $130 to $110 and Ben from $70 to $90.

**fons** ran one query on each source CSV.

```sql
SELECT buyer, recipient, price
FROM sales
WHERE buyer <> recipient
ORDER BY buyer
```

The equal-gift case returned these two rows.

```text
Ada,Ben,20
Ben,Ada,20
```

Each customer lost $20 and gained $20. Once the report reduced those orders to $120 for Ada and $80 for Ben, the evidence of the swap was gone.

**Libra** first compared the report by `account`. Then I went upstream and compared two projections keyed by `order_id`.

```sql
SELECT order_id, buyer AS customer_id, price FROM raw_orders;
SELECT order_id, recipient AS customer_id, price FROM raw_orders;
```

Even with equal gifts, two rows differed in `customer_id`. The final report no longer contains an order ID, so changing the key option alone would not have worked.

## What I would leave on the pull request

> This report credits the buyer. Two gift orders now credit the recipient. Keep the buyer as the customer and expose the recipient separately for shipping. Add two equal gifts in opposite directions as a regression test.

With the skills installed in Claude Code or Codex, here is a prompt to adapt.

> Use arche to trace the customer ID into downstream aggregates. Use fons to count orders where buyer and recipient differ. Use Libra to compare both customer totals and individual buyers by order ID. If a key is missing, show where it disappears. Leave the source unchanged.

## Reproduction and limits

I used up to four synthetic orders per case. fons 0.6.0 read CSV. de-libra 1.5.1 ran on the same rows in SQLite. The arche scripts came from commit `ca577e9`. Two complete runs produced byte-identical JSON.

I ran the tools separately on a local machine. The prompt illustrates a workflow. I did not measure agent autonomy, model costs or warehouse performance. Even the order check missed the bug when everyone bought for themselves. Keep at least one gift in the fixture.

[Code and instructions](https://github.com/Meerkatia/meerkatia.github.io/tree/main/_demo/gifts) · [Raw JSON](https://github.com/Meerkatia/meerkatia.github.io/blob/main/_demo/gifts/results.json)
