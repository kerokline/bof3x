---
title: Enemies
parent: Game wiki
nav_order: 6
permalink: /wiki/enemies/
---

# Enemies

An enemy that has different stats in different places has one row for each. Some fights in the story store an HP of 65535.

The **Areas** column shows each area whose data holds the enemy. The game does not always use the enemy there. For the area numbers, see [Places]({{ site.baseurl }}{% link wiki/places.md %}).

{% include filter.html %}

| English | Japanese | Level | HP | Attack | Defense | Agility | EXP | Zenny | Areas |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
{% for r in site.data.enemies %}| {{ r.name }} | {{ r.japanese }} | {{ r.level }} | {{ r.max_hp }} | {{ r.atk }} | {{ r.def }} | {{ r.agi }} | {{ r.exp }} | {{ r.zenny }} | {{ r.areas }} |
{% endfor %}
