---
title: Shops and inns
parent: Game wiki
nav_order: 3
permalink: /wiki/shops/
---

# Shops and inns

Prices are in zenny. To find who sells an item, type its name in the box.

If a party member wears the Coupons accessory, shops charge 20% less. If you have the Flier, the two shops at Genmel charge 30% less.

Some shops are open only in a part of the story. The shops of the Faerie Village are not in this list, because their stock changes with the level of the building.

{% include filter.html %}

## Inns

| Place | One night |
|---|---:|
{% for r in site.data.inns %}| {{ r.place }} | {{ r.price }} |
{% endfor %}

{% assign shops = site.data.shops | group_by: "shop" %}{% for s in shops %}
## {{ s.items[0].places | replace: "; ", ", " }}

| Item | Price |
|---|---:|
{% for r in s.items %}| {{ r.item }} | {{ r.price }} |
{% endfor %}
{% endfor %}
