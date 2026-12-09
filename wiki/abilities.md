---
title: Abilities
parent: Game wiki
nav_order: 4
permalink: /wiki/abilities/
---

# Abilities

Spells and skills, for the party and for enemies. A name is in the list more than one time when the Japanese game has different names for it.

{% include filter.html %}

| English | Japanese |
|---|---|
{% for r in site.data.abilities %}| {{ r.name }} | {{ r.japanese }} |
{% endfor %}
