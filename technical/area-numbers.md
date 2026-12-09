---
title: Area numbers
parent: PC port technical reference
nav_order: 5
permalink: /technical/area-numbers/
---

# Area numbers

The game has 200 numbered areas. Area 12 is `AREA012.DAT` on the PC and `AREA012.EMI` on the PlayStation. One place often uses more than one area, for example for a different season or a different floor.

The **Place** column is this project's description of the area, and is not always the game's own name. The **Developer's name** column is from the map list that the developers left on the Japanese disc. In that list, `S` is spring and `A` is autumn. An empty place is one that we have not named yet.

{% include filter.html %}

| Area | Place | Developer's name |
|---:|---|---|
{% for r in site.data.places %}| {{ r.area }} | {{ r.name }} | {{ r.japanese }} |
{% endfor %}
