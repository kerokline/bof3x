---
title: Music
parent: Game wiki
nav_order: 8
permalink: /wiki/music/
---

# Music

The game's songs, matched to the *Breath of Fire Original Soundtrack Special Box*. The bof3x launcher has a Jukebox that plays them from your own copy of the game.

The **In the game** column is the title in the US game's Faerie Village music menu, when it is different from the soundtrack's.

{% include filter.html %}

| Disc | Track | Soundtrack title | In the game |
|---:|---:|---|---|
{% for r in site.data.music %}| {{ r.disc }} | {{ r.track }} | {{ r.title }} | {{ r.game_title }} |
{% endfor %}
