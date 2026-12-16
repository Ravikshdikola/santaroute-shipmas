"""Recognize Google Maps links that identify a particular place."""

import re
from dataclasses import dataclass
from html import unescape
from unicodedata import normalize
from urllib.parse import parse_qs, unquote, unquote_plus, urlencode, urlsplit

MAP_HOSTS = {"www.google.com", "google.com", "maps.google.com", "www.google.co.in", "maps.google.co.in"}
PLACE_ID = re.compile(r"[A-Za-z0-9_-]{15,}")
FEATURE_ID = re.compile(r"!1s0x[0-9a-f]+:0x([0-9a-f]{1,16})(?=!|$)", re.IGNORECASE)
MAP_LINK = re.compile(
    r"https?://(?:www\.google\.(?:com|co\.in)/maps|maps\.google\.(?:com|co\.in)/|"
    r"google\.com/maps|maps\.app\.goo\.gl/|goo\.gl/maps/)[^\s<>\[\]\"\\]*",
    re.IGNORECASE,
)
CITY_NAMES = {"bangalore": "bengaluru", "cochin": "kochi", "bombay": "mumbai", "calcutta": "kolkata",
              "madras": "chennai", "mysore": "mysuru", "new delhi": "delhi"}
CITY_ALIASES = re.compile(r"\b(?:" + "|".join(CITY_NAMES) + r")\b")
COORDINATES = re.compile(r"(-?\d{1,3}\.\d{5,12})\s*,\s*(-?\d{1,3}\.\d{5,12})")
LABELED_COORDINATES = re.compile(r"\b(?:gps )?coordinates\s*:\s*\(?(" + COORDINATES.pattern + r")", re.IGNORECASE)


def map_text(text: str) -> str:
    text = normalize("NFKD", text.casefold()).replace("lal bagh", "lalbagh")
    text = "".join(character for character in text if not "\u0300" <= character <= "\u036f")
    text = CITY_ALIASES.sub(lambda match: CITY_NAMES[match.group()], text)
    text = text.replace("&", " and ").replace("’", "").replace("'", "")
    return " ".join(re.findall(r"\w+", text))


def contains_name(text: str, name: str) -> bool:
    return bool(name and f" {name} " in f" {text} ")


@dataclass(frozen=True)
class MapReference:
    url: str
    context: str
    page_title: str = ""
    single_venue: bool = False


@dataclass(frozen=True)
class MapListing:
    url: str
    key: str
    label: str = ""
    is_pin: bool = False


@dataclass(frozen=True)
class KnownVenue:
    name: str
    address: str
    source_url: str
    description: str
    maps_url: str
    locality: str = ""


def map_references(text: str) -> list[MapReference]:
    text = unescape(text[:160_000])
    references = []
    seen = set()
    for match in MAP_LINK.finditer(text):
        url = match.group().rstrip(".,'\x60")
        while url.endswith(")") and url.count(")") > url.count("("):
            url = url[:-1]
        if url not in seen:
            context = text[max(0, match.start() - 220):match.start()] + " " + text[match.end():match.end() + 110]
            references.append(MapReference(url, context))
            seen.add(url)
        if len(references) >= 30:
            break
    return references


def maps_parts(url: str):
    if not isinstance(url, str) or len(url) > 2048:
        return None
    try:
        parts = urlsplit(url)
        if parts.scheme != "https" or parts.username or parts.password or parts.port:
            return None
        return parts
    except ValueError:
        return None


def share_link(url: str) -> bool:
    parts = maps_parts(url)
    return bool(parts and (
        (parts.hostname == "maps.app.goo.gl" and re.fullmatch(r"/[A-Za-z0-9_-]+/?", parts.path))
        or (parts.hostname == "goo.gl" and re.fullmatch(r"/maps/[A-Za-z0-9_-]+/?", parts.path))
    ))


def place_id_link(name: str, identifier: str) -> str:
    return "https://www.google.com/maps/search/?" + urlencode({"api": 1, "query": name, "query_place_id": identifier})


def feature_link(identifier: str) -> str:
    return f"https://www.google.com/maps?cid={int(identifier, 16)}"


def coordinate_pin(value: str) -> MapListing | None:
    match = COORDINATES.fullmatch(value.strip())
    if not match:
        return None
    latitude, longitude = map(float, match.groups())
    if not (-90 <= latitude <= 90 and -180 <= longitude <= 180) or (latitude, longitude) == (0, 0):
        return None
    coordinate = f"{latitude:.6f},{longitude:.6f}"
    url = "https://www.google.com/maps/search/?" + urlencode({"api": 1, "query": coordinate})
    return MapListing(url, coordinate, is_pin=True)


def listing_from_url(url: str) -> MapListing | None:
    parts = maps_parts(url)
    if not parts or parts.hostname not in MAP_HOSTS:
        return None
    path = unquote(parts.path)
    query = parse_qs(parts.query)
    search_path = path.rstrip("/") in {"/maps/search", "/maps", ""}
    directions = path.rstrip("/") == "/maps/dir"
    if search_path or directions:
        label = query.get("destination" if directions else "query", query.get("q", [""]))[0]
        identifier = query.get("destination_place_id" if directions else "query_place_id", [""])[0]
        if PLACE_ID.fullmatch(identifier):
            return MapListing(place_id_link(label or identifier, identifier), identifier,
                              "" if COORDINATES.fullmatch(label) else label)
        cid = query.get("cid", query.get("ludocid", [""]))[0]
        if re.fullmatch(r"[1-9][0-9]{0,19}", cid):
            return MapListing(f"https://www.google.com/maps?cid={cid}", cid, label)
        pin = coordinate_pin(label)
        if pin:
            return pin
    if path.startswith(("/maps/place/", "/maps/dir/")):
        label = unquote_plus(parts.path.split("/")[3]) if path.startswith("/maps/place/") else ""
        features = set(FEATURE_ID.findall(path))
        if len(features) == 1:
            cid = str(int(features.pop(), 16))
            return MapListing(f"https://www.google.com/maps?cid={cid}", cid, label)
    if path.rstrip("/") == "/maps/embed":
        data = query.get("pb", [""])[0]
        feature = FEATURE_ID.search(data)
        name = re.search(r"!2s([^!]+)", data)
        if feature and name:
            cid = str(int(feature[1], 16))
            return MapListing(f"https://www.google.com/maps?cid={cid}", cid, unquote_plus(name[1]))
    return None


def page_title_name(title: str) -> str:
    return re.split(r"\s+[-–—]\s+|[,|·:]", title, maxsplit=1)[0]


def published_references(url: str, title: str, excerpt: str, raw: str) -> tuple[MapReference, ...]:
    candidates = [MapReference(url, ""), *map_references(f"{excerpt}\n{raw}")]
    for match in LABELED_COORDINATES.finditer(f"{excerpt}\n{raw[:160_000]}"):
        pin = coordinate_pin(match[1])
        if pin:
            candidates.append(MapReference(pin.url, ""))
    references = {}
    identifiers, coordinates, shortcuts, labels = set(), set(), set(), set()
    for reference in candidates:
        listing = listing_from_url(reference.url)
        if listing:
            (coordinates if listing.is_pin else identifiers).add(listing.key)
            if listing.label:
                labels.add(map_text(page_title_name(listing.label)))
        elif share_link(reference.url):
            shortcuts.add(reference.url.split("?", 1)[0])
        else:
            continue
        references.setdefault(reference.url, reference.context)
    single_venue = (max(len(identifiers), len(coordinates), len(shortcuts)) == 1
                    and labels <= {map_text(page_title_name(title))})
    return tuple(MapReference(link, f"{context} {title} {excerpt[:900]}", title, single_venue)
                 for link, context in references.items())


def matches_listing(listing: MapListing, name: str, address: str, city: str, reference: MapReference) -> bool:
    target = map_text(name)
    city_name = map_text(city)
    context = map_text(f"{listing.label} {reference.context}")
    if not contains_name(context, target) or not contains_name(context, city_name):
        return False
    if listing.label:
        if map_text(page_title_name(listing.label)) != target:
            return False
    else:
        heading = map_text(page_title_name(reference.page_title))
        if not reference.single_venue or heading.removesuffix(f" {city_name}") != target.removesuffix(f" {city_name}"):
            return False
    generic = f"{city} India road rd street st main city centre center near suburb layout colony district town phase floor opposite"
    locality = set(map_text(address).split()) - set(map_text(generic).split())
    meaningful = {token for token in locality if len(token) >= 3}
    return not meaningful or bool(meaningful & set(context.split()))


# Links published by the Bengaluru visitor map, venue operators, and local food guides.
BENGALURU_PLACE_IDS = {
    "bengaluru fort": "ChIJVx06BOMVrjsR1-a9CQJZpLI",
    "lalbagh botanical garden": "ChIJHdPykcEVrjsRIr4v35kLEY4",
    "cubbon park": "ChIJL2fQ53MWrjsRuN9D6aalLMY",
    "sri chamarajendra park": "ChIJL2fQ53MWrjsRuN9D6aalLMY",
    "visvesvaraya industrial and technological museum": "ChIJqyoigt8VrjsRp_hKR5Y_1X8",
    "st marys basilica": "ChIJ8VNf1mMWrjsRwsMEl564ksQ",
    "bengaluru palace": "ChIJN1ZKKUkWrjsRzxIVM363-LE",
    "karnataka chitrakala parishath": "ChIJzRxhID4WrjsRMW9WwS2aSzo",
    "museum of art and photography": "ChIJK3WK06kXrjsRtJJUPxlNE4A",
    "museum of art and photography map": "ChIJK3WK06kXrjsRtJJUPxlNE4A",
}
BENGALURU_FEATURE_IDS = {
    "holy trinity church": ("dd33d51a4ffc0500", "trinity"),
    "csi holy trinity church": ("dd33d51a4ffc0500", "trinity"),
    "mavalli tiffin rooms": ("de94c3a7899fc902", "lalbagh"),
    "mtr": ("de94c3a7899fc902", "lalbagh"),
    "koshys": ("9de21f628fb390a", "marks"),
    "koshys parade cafe": ("9de21f628fb390a", "marks"),
    "amoeba church street": ("878ac3708f56239c", "church"),
    "amoeba sports bar church street": ("878ac3708f56239c", "church"),
    "airlines hotel": ("83334d052c61949c", "state bank"),
    "jawaharlal nehru planetarium": ("757d1ae9f63c2835", ""),
    "ub city": ("e138768bb2a0df8a", ""),
    "ub city mall": ("e138768bb2a0df8a", ""),
    "bengaluru oota company": ("396d3aeb0d625780", "cambridge"),
}

KUNDALAHALLI_VENUES = {
    "park": KnownVenue(
        "Kadugodi Tree Park", "Whitefield Main Road, Kadugodi, Bengaluru",
        "https://sumadhurafoundation.org/environment/kadugodi-tree-park",
        "A tree park with shaded paths in Kadugodi.", feature_link("3cf104a89e25cf37"),
    ),
    "cafe": KnownVenue(
        "The Rameshwaram Cafe – Brookefield", "Plot 1, ITPL Main Road, Brookefield, Bengaluru",
        "https://www.localsaathi.in/business/the-rameshwaram-cafe-in-brookefield-in-bengaluru",
        "The Brookefield branch serves South Indian food.",
        place_id_link("The Rameshwaram Cafe, Brookefield, Bengaluru", "ChIJ2YeJ2coTrjsR89LHsFEKTU4"),
        "brookefield",
    ),
    "museum": KnownVenue(
        "HAL Heritage Centre and Aerospace Museum", "HAL Old Airport Road, Marathahalli, Bengaluru",
        "https://hal-india.co.in/heritage-centre-and-aerospace-museum",
        "An aviation museum with aircraft displays and a children's play area.",
        place_id_link("HAL Heritage Centre and Aerospace Museum, Bengaluru", "ChIJg2Ir7MMTrjsR9kqAcrWsFew"),
    ),
    "restaurant": KnownVenue(
        "Windmills Craftworks", "Road 5B, EPIP Zone, Whitefield, Bengaluru",
        "https://windmills-india.com/", "The Whitefield branch is a restaurant and music venue.",
        feature_link("3813cdd59bf0816e"), "whitefield",
    ),
    "arcade": KnownVenue(
        "Timezone Phoenix Marketcity", "Whitefield Main Road, Mahadevapura, Bengaluru",
        "https://www.timezonegames.com/en-in/party-booking/south/phoenix-marketcity-bangalore/",
        "The Phoenix Marketcity branch has bowling and arcade games.", feature_link("980be03117eefa22"),
        "mahadevapura",
    ),
    "sweets": KnownVenue(
        "India Sweet House – Whitefield", "ITPL Main Road, Hoodi, Bengaluru",
        "https://indiasweethouse.in/pages/our-stores-list", "A sweet shop on ITPL Main Road.",
        feature_link("f0eb9a8436188268"), "hoodi",
    ),
}

LOCAL_VENUES = {
    "pune": (
        KnownVenue("Pataleshwar Cave Temple", "Jangli Maharaj Road, Shivajinagar, Pune",
                   "https://www.explorepune.in/parks-lakes-monuments/pataleshwar-cave-temple-shivajinagar",
                   "A rock-cut monument with a stone pavilion in central Pune.", feature_link("e5b820b6a14c49ff"), "shivajinagar"),
        KnownVenue("Asha Dining Hall", "Apte Road, Deccan Gymkhana, Pune",
                   "https://curiousspoon.app/spot/pune/asha-dining-hall",
                   "A dining hall known for its Maharashtrian vegetarian thali.",
                   place_id_link("Asha Dining Hall, Apte Road, Pune", "ChIJqbf39HjAwjsRTXSrCxAIfk0"), "deccan gymkhana"),
        KnownVenue("Shaniwar Wada", "Shaniwar Peth, Pune",
                   "https://pune.gov.in/en/tourist-place/shaniwarwada/",
                   "A historic fort in central Pune. Check visitor hours before going.",
                   "https://www.google.com/maps/search/?api=1&query=18.5196287%2C73.8554096", "shaniwar peth"),
        KnownVenue("Saras Baug", "Saras Baug Road, near Swargate, Pune",
                   "https://pune.pronit.in/attractions/saras-baug/",
                   "A public garden with paths around its pond and a temple within the grounds.",
                   "https://www.google.com/maps/search/?api=1&query=18.50083%2C73.85281", "swargate"),
        KnownVenue("Cafe Goodluck", "Fergusson College Road, Goodluck Chowk, Deccan Gymkhana, Pune",
                   "https://mypunepulse.com/hungry-on-fc-road-these-7-spots-will-feed-you-well-even-in-low-budget/",
                   "An Irani café known for chai and bun maska.",
                   place_id_link("Cafe Goodluck, Deccan Gymkhana, Pune", "ChIJ4czX-oe_wjsRF5s3E6HDKng"), "deccan gymkhana"),
    ),
    "bengaluru": (
        *KUNDALAHALLI_VENUES.values(),
        KnownVenue("Visvesvaraya Industrial and Technological Museum", "Kasturba Road, Bengaluru",
                   "https://vismuseum.gov.in/", "A science museum with interactive exhibits.",
                   place_id_link("Visvesvaraya Industrial and Technological Museum, Bengaluru", "ChIJqyoigt8VrjsRp_hKR5Y_1X8")),
        KnownVenue("UB City", "Vittal Mallya Road, Bengaluru", "https://ubcitybangalore.in/",
                   "A shopping and dining complex with several restaurants.", feature_link("e138768bb2a0df8a")),
        KnownVenue("Mavalli Tiffin Rooms", "Lalbagh Main Road, Bengaluru",
                   "https://mavallitiffinrooms.com/locations/lalbagh-road",
                   "The original Lalbagh Road branch serves South Indian meals.",
                   feature_link("de94c3a7899fc902"), "lalbagh"),
    ),
    "jaipur": (
        KnownVenue("Swargasuli Tower", "Tripolia Bazaar, Jaipur",
                   "https://www.jaipurunveiled.com/swargasuli-tower-jaipur/",
                   "A historic observation tower, also known as Isarlat.", feature_link("a365ead4fb9b564b")),
        KnownVenue("Spice Court", "Jacob Road, Civil Lines, Jaipur",
                   "https://www.jaipurtourisms.in/public/places/spice-court",
                   "A restaurant with Rajasthani food and courtyard seating.",
                   "https://www.google.com/maps/search/?api=1&query=26.911150%2C75.788763", "civil lines"),
        KnownVenue("Anokhi", "KK Square, Prithviraj Road, C-Scheme, Jaipur",
                   "https://acecampstravel.com/jaipur-favorite-things",
                   "A shop for block-printed textiles and homewares.", feature_link("8c5ccd32b371cd3f"), "scheme"),
    ),
}

FESTIVAL_VENUES = {
    ("bengaluru", "christmas"): (
        KnownVenue("St. Mark's Cathedral", "1 Mahatma Gandhi Road, Bengaluru",
                   "https://saintmarks.in/programs_celebrations",
                   "St. Mark's Cathedral lists an annual Christmas programme and Christmas Day cake distribution. Check this year's schedule.",
                   feature_link("8f1bd9a13edb2eb7")),
        KnownVenue("Koshy's", "39 St. Mark's Road, Bengaluru",
                   "https://indianexpress.com/article/cities/bangalore/know-your-city-holiday-season-brings-bakeries-9090722/",
                   "Koshy's on St. Mark's Road sells the bakery's traditional Christmas plum cake. Check holiday hours and stock.",
                   feature_link("9de21f628fb390a")),
        KnownVenue("Thom's Bakery", "1/2 Wheeler Road, Frazer Town, Bengaluru",
                   "https://www.youtube.com/watch?v=gTsN_i-d7MQ",
                   "Thom's Bakery in Frazer Town is known for Christmas plum cakes. Check holiday hours and stock.",
                   feature_link("dc2029a7335452c8")),
    ),
    ("bengaluru", "diwali"): (
        KnownVenue("KR Market", "Krishnarajendra Road, Kalasipalya, Bengaluru",
                   "https://thecity247.com/shopping/diwali-shopping-bangalore/",
                   "KR Market is a local shopping stop for Diwali flowers and clay diyas. Check holiday trading hours.",
                   "https://www.google.com/maps/search/?api=1&query=12.965718%2C77.576271"),
        KnownVenue("Gandhi Bazaar Flower Market", "D. V. Gundappa Road, Basavanagudi, Bengaluru",
                   "https://amrut.mohua.gov.in/uploads/saasci/DPRGandhibazar.pdf#page=13",
                   "Gandhi Bazaar Flower Market is a stop for flowers and garlands in the Gandhi Bazaar Diwali market area. Check holiday trading hours.",
                   place_id_link("Gandhi Bazaar Flower Market, Bengaluru", "ChIJrSid6fIVrjsRbF8xr-ITHSw")),
        KnownVenue("Kanti Sweets", "132 Gandhi Bazaar Main Road, Basavanagudi, Bengaluru",
                   "https://www.localsamosa.com/food-and-drinks/best-places-to-buy-diwali-sweets-in-bangalore-7347481",
                   "Kanti Sweets in Basavanagudi is known for Diwali gift boxes and traditional sweets. Check this branch's holiday hours and stock.",
                   place_id_link("Kanti Sweets, Basavanagudi, Bengaluru", "ChIJVw_eqzsVrjsRe-iVQjarJJo")),
        KnownVenue("ISKCON Sri Radha Krishna Temple", "Hare Krishna Hill, Chord Road, Rajajinagar, Bengaluru",
                   "https://www.iskconbangalore.org/blog/deepavali-victory-of-light-over-darkness-in-krishna-consciousness/",
                   "ISKCON Sri Radha Krishna Temple celebrates Deepavali annually at Hare Krishna Hill with evening lamps. Check the temple's date and programme.",
                   "https://www.google.com/maps/search/?api=1&query=13.009750%2C77.551120"),
    ),
    ("bengaluru", "eid"): (
        KnownVenue("Jumma Masjid", "OPH Road, Shivajinagar, Bengaluru",
                   "https://www.jummamasjidbangalore.org/calendar",
                   "Jumma Masjid in Shivajinagar follows local announcements for Eid al-Fitr. Confirm prayer times and visitor arrangements directly with the mosque.",
                   "https://www.google.com/maps/search/?api=1&query=12.982613%2C77.605862", "shivajinagar"),
        KnownVenue("Sharief Bhai Food Plaza", "16 Mosque Road, Frazer Town, Bengaluru",
                   "https://www.whatshot.in/bangalore/eid-meals-menu-bangalore-c-29666",
                   "Sharief Bhai has offered Eid al-Fitr meal packs. Its Food Plaza serves Dakhni biryani and kebabs. Ask this branch about dining hours and Eid specials.",
                   feature_link("6de14e15502c8e6c"), "frazer town"),
        KnownVenue("Albert Bakery", "93 Mosque Road, Frazer Town, Bengaluru",
                   "https://lbbstatic.lbb.in/bangalore/this-bakery-in-bangalore-is-080d62/",
                   "Albert Bakery on Mosque Road is known for Eid snacks. Ask the bakery about holiday opening hours and what is available that day.",
                   "https://www.google.com/maps/search/?api=1&query=12.996969%2C77.614258", "frazer town"),
        KnownVenue("Commercial Street", "Commercial Street, Shivajinagar, Bengaluru",
                   "https://karnatakatourism.org/en/blogs/eid-celebrations-karnataka/",
                   "Karnataka Tourism highlights Commercial Street for Eid al-Fitr shopping. Check individual shops for holiday hours.",
                   "https://www.google.com/maps/search/?api=1&query=12.982166%2C77.608355", "shivajinagar"),
    ),
    ("bengaluru", "guru-nanak-jayanti"): (
        KnownVenue("Guru Mandir (Sindhi Colony)", "39/A, Assaye Road, Sindhi Colony, Cox Town, Bengaluru",
                   "https://www.sfob.in/associations.htm",
                   "The Bangalore Sindhi Merchants Association observes Guru Nanak Jayanti and is based at Guru Mandir in Sindhi Colony. Ask the association about this year's programme and visitor access.",
                   "https://www.google.com/maps/search/?api=1&query=12.995360%2C77.616700", "sindhi colony"),
        KnownVenue("Gurudwara Sri Guru Singh Sabha", "Gurdwara Road, Halasuru, Bengaluru",
                   "https://kstdc.co/wp-content/uploads/2024/09/Karnataka-Travel-Guide.pdf#page=43",
                   "The Ulsoor gurdwara observes Guru Nanak Jayanti. The gurdwara normally offers Sunday langar, a shared community meal. Check the Gurpurab programme for the day's kirtan and langar times.",
                   feature_link("6853132789cf71c3"), "halasuru"),
        KnownVenue("Puj Sindhi Panchayat", "20, 2nd Cross KG Road, Anchepet, Gandhi Nagar, Bengaluru",
                   "https://www.sfob.in/associations.htm",
                   "The Sindhi Federation lists Guru Nanak Jayanti among the festivals observed by Puj Sindhi Panchayat on KG Road. Confirm the programme and whether guests can attend.",
                   "https://www.google.com/maps/?cid=11805026351268715803", "gandhi nagar"),
        KnownVenue("Sindhi Panchayat Dharamshala", "57 Dispensary Road, Shivajinagar, Bengaluru",
                   "https://www.sfob.in/associations.htm",
                   "The Sindhi Federation records Guru Nanak Jayanti celebrations and devotional gatherings at this dharamshala. Ask the organiser about the selected date's programme.",
                   feature_link("45b1ce797b06a6e4"), "shivajinagar"),
    ),
}
DATED_FESTIVAL_VENUES = {
    ("bengaluru", "christmas", "2026-12-25"): (
        KnownVenue("153 Biere Street", "153/1 Hagadur Main Road, Whitefield, Bengaluru",
                   "https://happeningnext.com/event/christmas-brunch-eid1u7v9lx5cju",
                   "153 Biere Street lists a Christmas brunch on 25 December 2026 from noon to 4 pm, with festive food and live music.",
                   "https://www.google.com/maps/search/?api=1&query=12.962824%2C77.750725"),
        KnownVenue("Phoenix Marketcity", "Whitefield Main Road, Mahadevapura, Bengaluru",
                   "https://hellolittleweekend.com/guides/christmas-and-new-year-in-bangalore/",
                   "Phoenix Marketcity is listed for Christmas decorations during December 2026. Check the mall's holiday hours before visiting.",
                   "https://www.google.com/maps/search/?api=1&query=12.995854%2C77.696350"),
        KnownVenue("Church Street", "Church Street, Shanthala Nagar, Bengaluru",
                   "https://hellolittleweekend.com/guides/christmas-and-new-year-in-bangalore/",
                   "Church Street is listed for a Christmas lights walk after dark on December 25, 2026. Check local updates before visiting.",
                   feature_link("32a49eb101436b6d")),
    ),
}


def local_venues(city: str) -> tuple[KnownVenue, ...]:
    key = map_text(city).removesuffix(" india").removesuffix(" karnataka").removesuffix(" rajasthan").removesuffix(" maharashtra")
    return LOCAL_VENUES.get(key, ())


def known_maps(name: str, address: str, city: str) -> str:
    target = map_text(name).removesuffix(f" {map_text(city)}")
    for venue in local_venues(city):
        if map_text(venue.name) == target and (not venue.locality or contains_name(map_text(address), venue.locality)):
            return venue.maps_url
    if map_text(city).removesuffix(" india").removesuffix(" karnataka") != "bengaluru":
        return ""
    key = map_text(name).removesuffix(" bengaluru")
    identifier = BENGALURU_PLACE_IDS.get(key)
    if identifier:
        return place_id_link(f"{name}, {address}, {city}", identifier)
    feature = BENGALURU_FEATURE_IDS.get(key)
    if feature and (not feature[1] or contains_name(map_text(address), feature[1])):
        return feature_link(feature[0])
    return ""
