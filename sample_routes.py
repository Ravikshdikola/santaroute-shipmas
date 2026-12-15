"""Illustrative Bengaluru routes with named, sourced places."""

from india_calendar import PlanDay
from maps_places import known_maps, listing_from_url
from planner import DEFAULT_DAY, SEARCH_ERRORS, Intent, Locale, Location, Party, Planner, ServiceError, day_part

TOURISM = "https://karnatakatourism.org/en"
CITY_MAP = "https://karnatakatourism.org/wp-content/uploads/2020/05/Bangalore-Map.pdf"

PLACES = {
    "fort": ("Bangalore Fort", "KR Market", "https://bengalurufort.com/en/"),
    "mtr": ("Mavalli Tiffin Rooms", "Lalbagh Road", "https://mavallitiffinrooms.com/locations/lalbagh-road"),
    "museum": ("Visvesvaraya Industrial and Technological Museum", "Kasturba Road", "https://vismuseum.gov.in/"),
    "church": ("Holy Trinity Church", "Trinity Circle", f"{TOURISM}/attractions/holy-trinity-church/"),
    "gallery": ("Karnataka Chitrakala Parishath", "Kumara Krupa Road", "https://karnatakachitrakalaparishath.com/"),
    "airlines": ("Airlines Hotel", "State Bank of India Road", f"{TOURISM}/experiences/airlines-hotel/"),
    "amoeba": ("Amoeba Church Street", "22 Church Street", "https://amoebasportsbar.com/churchstreet-bengaluru/"),
    "oota": ("Bengaluru Oota Company", "Cambridge Cross Road", "https://www.slurrp.com/amp/article/off-duty-chef-regi-mathew-picks-his-go-to-bengaluru-spots-1708159877082"),
    "palace": ("Bengaluru Palace", "Palace Road", "https://bengaluruurban.nic.in/en/tourist-place/bangalore-palace/"),
    "koshys": ("Koshy's", "St. Mark's Road", "https://www.cntraveller.in/story/timeless-tables-for-old-and-new-bangaloreans-koshys-is-an-emotion-parade-cafe/"),
    "cubbon": ("Cubbon Park", "Kasturba Road", f"{TOURISM}/attractions/cubbon-park/"),
    "ub": ("UB City", "Vittal Mallya Road", "https://ubcitybangalore.in/"),
    "lalbagh": ("Lalbagh Botanical Garden", "Lalbagh Road", f"{TOURISM}/attractions/lalbagh-botanical-garden/"),
    "planetarium": ("Jawaharlal Nehru Planetarium", "T. Chowdiah Road", f"{TOURISM}/attractions/jawaharlal-nehru-planetarium-bangalore/"),
    "basilica": ("St. Mary's Basilica", "Shivajinagar", CITY_MAP),
}

ROUTES = {
    "solo": [
        ("09:45", "fort", "Explore the fort at your own pace.", "अपनी मर्ज़ी से किले की सैर करें।"),
        ("12:45", "mtr", "Order a South Indian meal for one.", "अपने लिए दक्षिण भारतीय भोजन मँगाएँ।"),
        ("15:15", "museum", "Browse the exhibits that interest you.", "अपनी पसंद की प्रदर्शनियाँ देखें।"),
        ("17:45", "church", "See the church and check its visitor hours.", "चर्च देखें और वहाँ जाने का समय जाँचें।"),
    ],
    "friends": [
        ("10:30", "gallery", "Explore the galleries together and compare your favorite pieces.", "साथ में दीर्घाएँ देखें और अपनी पसंदीदा कलाकृतियों पर बात करें।"),
        ("13:15", "airlines", "Order a few dishes to share at lunch.", "दोपहर में बाँटकर खाने के लिए कुछ पकवान मँगाएँ।"),
        ("15:45", "amoeba", "Book a bowling lane or play an arcade game together.", "बॉलिंग लेन बुक करें या साथ में आर्केड गेम खेलें।"),
        ("19:00", "oota", "Check reservations for a shared Karnataka-style dinner.", "साथ में कर्नाटक का खाना खाने के लिए बुकिंग की जानकारी लें।"),
    ],
    "couple": [
        ("10:15", "palace", "Explore the palace together at an unhurried pace.", "साथ में आराम से महल की सैर करें।"),
        ("13:00", "koshys", "Leave time to share dessert after lunch.", "दोपहर के खाने के बाद साथ में मिठाई के लिए समय रखें।"),
        ("16:15", "cubbon", "Take photos together in the afternoon light.", "दोपहर की रोशनी में साथ की तस्वीरें लें।"),
        ("18:30", "ub", "Choose a restaurant for dinner for two.", "साथ में रात के खाने के लिए रेस्तराँ चुनें।"),
    ],
    "family": [
        ("09:00", "lalbagh", "Turn the garden walk into a plant-spotting game.", "बगीचे में बच्चों के साथ पौधे पहचानने का खेल खेलें।"),
        ("12:30", "mtr", "Take a sit-down lunch break near the gardens.", "बगीचे के पास बैठकर आराम से दोपहर का खाना खाएँ।"),
        ("14:30", "planetarium", "Check the sky-show schedule and book seats together.", "आकाश के शो का समय जाँचें और साथ की सीटें बुक करें।"),
        ("17:30", "basilica", "Make a short early-evening stop before heading home.", "घर लौटने से पहले शाम में थोड़ी देर चर्च के पास रुकें।"),
    ],
}


def sample_plan(party: Party, language: Locale, day: PlanDay = DEFAULT_DAY) -> dict:
    hindi = language == "hi-IN"
    stops = []
    for time, venue, english, hindi_text in ROUTES[party]:
        name, address, source = PLACES[venue]
        stops.append({"time": time, "period": day_part(time), "name": name, "address": address,
                      "highlight": hindi_text if hindi else english, "availability": "check_hours",
                      "maps_url": known_maps(name, address, "Bengaluru"), "source_url": source})
    return {"sample": True, "party": party, "date": day.date.isoformat(), "occasion": None,
            "location": "बेंगलुरु" if hindi else "Bengaluru",
            "summary": "आपके समूह के लिए बेंगलुरु में एक नमूना रूट।" if hindi else "An example route for your group in Bengaluru.",
            "route_note": "समय उदाहरण के लिए हैं। जाने से पहले जगहों के खुलने का समय जाँचें।" if hindi else
            "Times are illustrative. Check opening hours for your date before visiting.",
            "stops": stops}


def central_bengaluru_plan(party: Party | None, language: Locale, day: PlanDay, location: str) -> dict:
    example = sample_plan(party or "solo", language, day)
    stops = []
    for stop in example["stops"]:
        listing = listing_from_url(stop["maps_url"])
        if listing:
            stops.append({**stop, "map_pin": listing.is_pin})
    hindi = language == "hi-IN"
    return {"date": day.date.isoformat(), "occasion": None, "location": location, "party": party,
            "summary": ("मध्य बेंगलुरु में पुष्टि किए हुए मैप लिंक वाली जगहें।" if hindi else
                        "Stops in central Bengaluru with verified Google Maps links."),
            "route_note": ("लाइव खोज उपलब्ध नहीं है। जाने से पहले चुनी हुई तारीख के लिए खुलने का समय जाँचें।" if hindi else
                           "Live search is unavailable. Check each venue’s opening hours for your selected date."),
            "stops": stops, "local_fallback": True}


async def plan_with_city_fallback(planner: Planner, location: Location, intent: Intent,
                                  language: Locale, voice_language: Locale, day: PlanDay):
    try:
        return await planner.draft(location, intent, language, voice_language, day)
    except ServiceError as exc:
        if (exc.code not in SEARCH_ERRORS or day.occasion or location.city != "Bengaluru"
                or location.neighborhood or intent.preferences.strip()):
            raise
        plan = central_bengaluru_plan(intent.party, language, day, location.label)
        if not plan["stops"]:
            raise
        return plan, planner.brief_script(plan["stops"], voice_language, day)
