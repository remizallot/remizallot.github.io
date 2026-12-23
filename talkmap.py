# Data for the map at /talkmap.html
#
# Writes talkmap/org-locations.js, read by the static page talkmap/map.html.
# Two separate sources, never mixed:
#   - _data/career.yml : places of training and work  -> kind "work"
#   - _talks/*.md      : talks, posters, workshops and meetings attended
#                        -> kind from the `type` field
# A talk without a `location` field gets no pin.
#
# Run from the repository root:  python talkmap.py
# The GitHub workflow .github/workflows/scrape_talks.yml runs it on every push
# that touches the talks or the career data.
import glob
import json
import re

import frontmatter
import yaml
from geopy import Nominatim
from geopy.extra.rate_limiter import RateLimiter


def kind_of(talk_type):
    t = talk_type.lower()
    for word, kind in (("poster", "poster"), ("workshop", "workshop"), ("attended", "attended")):
        if word in t:
            return kind
    return "talk"


def html(text):
    text = text.replace("&", "&amp;").replace("<", "&lt;")
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)  # markdown italics


# Nominatim's usage policy caps requests at 1/second, so space requests out
# and retry on the 429s that a bare geocode() loop hits.
_geocode = RateLimiter(Nominatim(user_agent="academicpages.github.io", timeout=10).geocode,
                       min_delay_seconds=1.5, max_retries=5, error_wait_seconds=5.0)
_seen = {}


def locate(place):
    if place not in _seen:
        _seen[place] = _geocode(place)
        print(place, "->", _seen[place])
    return _seen[place]


def main():
    points, missing = [], []

    def add(popup, place, kind):
        found = locate(place)
        if found is None:
            missing.append(place)
        else:
            points.append([popup, found.latitude, found.longitude, kind])

    with open("_data/career.yml", encoding="utf-8") as f:
        for e in yaml.safe_load(f):
            add("<strong>%s</strong><br />%s<br />%s–%s" % (
                html(e["venue"]), html(e["title"]), e["start_year"], e["end_year"]),
                e["location"], "work")

    for path in sorted(glob.glob("_talks/*.md")):
        t = frontmatter.load(path).to_dict()
        if "location" not in t:
            continue
        add("<strong>%s</strong><br />%s<br />%s; %s (%s)" % (
            html(t["type"]), html(t["title"].strip()), html(t["venue"].strip()),
            html(t["location"].strip()), t["date"].year),
            t["location"].strip(), kind_of(t["type"]))

    with open("talkmap/org-locations.js", "w", encoding="utf-8") as f:
        f.write("var addressPoints = " + json.dumps(points, indent=1, ensure_ascii=False) + ";\n")
    print("%d pins written" % len(points))
    # Fail the run rather than silently drop a pin.
    assert not missing, "No coordinates found for: %s" % missing


if __name__ == "__main__":
    assert kind_of("Poster") == "poster" and kind_of("Workshop instructor") == "workshop"
    assert kind_of("Conference attended") == "attended" and kind_of("Invited talk") == "talk"
    assert html("in *Mycobacterium* & co") == "in <em>Mycobacterium</em> &amp; co"
    main()
