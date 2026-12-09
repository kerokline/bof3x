---
title: Items
parent: Game wiki
nav_order: 2
permalink: /wiki/items/
---

# Items

Prices are in zenny. A shop usually buys an item from you for half its price. A price here does not mean that a shop sells the item: for that, see [Shops and inns]({{ site.baseurl }}{% link wiki/shops.md %}).

The weight of equipment is subtracted from the wearer's agility.

{% include filter.html %}

## Consumables

| English | Japanese | Price |
|---|---|---:|
{% assign rows = site.data.items | where: "category", "consumable" %}{% for r in rows %}| {{ r.name }} | {{ r.japanese }} | {% if r.price == "0" %}-{% else %}{{ r.price }}{% endif %} |
{% endfor %}

## Weapons

| English | Japanese | Attack | Weight | Element | Price | Equip |
|---|---|---:|---:|---|---:|---|
{% assign rows = site.data.items | where: "category", "weapon" %}{% for r in rows %}| {{ r.name }} | {{ r.japanese }} | {{ r.power }} | {{ r.weight }} | {{ r.element }} | {{ r.price }} | {{ r.equip }} |
{% endfor %}

{% assign slots = "Body:Body armor,Shield:Shields and gloves,Helmet:Helmets" | split: "," %}{% for s in slots %}{% assign p = s | split: ":" %}
## {{ p[1] }}

| English | Japanese | Defense | Weight | Price | Equip |
|---|---|---:|---:|---:|---|
{% assign rows = site.data.items | where: "category", "armour" | where: "slot", p[0] %}{% for r in rows %}| {{ r.name }} | {{ r.japanese }} | {{ r.power }} | {{ r.weight }} | {{ r.price }} | {{ r.equip }} |
{% endfor %}
{% endfor %}

## Accessories

| English | Japanese | Weight | Price | Equip |
|---|---|---:|---:|---|
{% assign rows = site.data.items | where: "category", "accessory" %}{% for r in rows %}| {{ r.name }} | {{ r.japanese }} | {{ r.weight }} | {{ r.price }} | {{ r.equip }} |
{% endfor %}

## Key items

| English | Japanese |
|---|---|
{% assign rows = site.data.items | where: "category", "key" %}{% for r in rows %}| {{ r.name }} | {{ r.japanese }} |
{% endfor %}
