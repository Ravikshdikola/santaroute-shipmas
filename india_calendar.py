"""Published Indian observance dates used to theme a selected Gregorian day."""

from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone

IST = timezone(timedelta(hours=5, minutes=30))
CHRISTMAS_SAMPLE = date(2026, 12, 25)

CENTRAL_CALENDAR = "https://www.iirs.gov.in/holidaycalender/"
RESTRICTED_CALENDARS = {
    2026: "https://cag.gov.in/en/pages/single/page-defence-new-delhi-holidaylist",
    2027: "https://cdnbbsr.s3waas.gov.in/s3kv05c620bb840f3c37721275743f5e1a/uploads/2026/12/2026120276.pdf",
}

NAMES = {
    "new-year": ("New Year’s Day", "नव वर्ष"),
    "sankranti": ("Makar Sankranti", "मकर संक्रांति"),
    "pongal": ("Pongal / Magh Bihu", "पोंगल / माघ बिहू"),
    "republic-day": ("Republic Day", "गणतंत्र दिवस"),
    "basant-panchami": ("Basant Panchami", "बसंत पंचमी"),
    "shivratri": ("Maha Shivratri", "महाशिवरात्रि"),
    "holi": ("Holi", "होली"),
    "eid": ("Eid al-Fitr", "ईद-उल-फ़ित्र"),
    "ugadi": ("Ugadi / Gudi Padwa", "उगादी / गुड़ी पड़वा"),
    "ram-navami": ("Ram Navami", "राम नवमी"),
    "mahavir-jayanti": ("Mahavir Jayanti", "महावीर जयंती"),
    "good-friday": ("Good Friday", "गुड फ्राइडे"),
    "easter": ("Easter", "ईस्टर"),
    "vaisakhi": ("Vaisakhi / Vishu", "वैसाखी / विषु"),
    "bohag-bihu": ("Bohag Bihu", "बोहाग बिहू"),
    "buddha-purnima": ("Buddha Purnima", "बुद्ध पूर्णिमा"),
    "bakrid": ("Eid al-Adha", "ईद-उल-अज़हा"),
    "muharram": ("Muharram", "मुहर्रम"),
    "rath-yatra": ("Rath Yatra", "रथ यात्रा"),
    "independence-day": ("Independence Day", "स्वतंत्रता दिवस"),
    "milad": ("Milad-un-Nabi", "मीलाद-उन-नबी"),
    "onam": ("Onam", "ओणम"),
    "raksha-bandhan": ("Raksha Bandhan", "रक्षा बंधन"),
    "janmashtami": ("Janmashtami", "जन्माष्टमी"),
    "ganesh-chaturthi": ("Ganesh Chaturthi", "गणेश चतुर्थी"),
    "gandhi-jayanti": ("Gandhi Jayanti", "गांधी जयंती"),
    "durga-puja": ("Durga Puja", "दुर्गा पूजा"),
    "dussehra": ("Dussehra", "दशहरा"),
    "diwali": ("Diwali", "दिवाली"),
    "bhai-dooj": ("Bhai Dooj", "भाई दूज"),
    "chhath": ("Chhath Puja", "छठ पूजा"),
    "guru-nanak-jayanti": ("Guru Nanak Jayanti", "गुरु नानक जयंती"),
    "christmas": ("Christmas", "क्रिसमस"),
}

FIXED_DATES = {
    "01-01": ("new-year",),
    "01-26": ("republic-day",),
    "08-15": ("independence-day",),
    "10-02": ("gandhi-jayanti",),
    "12-25": ("christmas",),
}

# Published dates may differ between regional traditions and local moon sightings.
MOVABLE_DATES = {
    2026: {
        "01-14": ("sankranti", "pongal"), "01-23": ("basant-panchami",), "02-15": ("shivratri",),
        "03-04": ("holi",), "03-19": ("ugadi",), "03-21": ("eid",), "03-26": ("ram-navami",),
        "03-31": ("mahavir-jayanti",), "04-03": ("good-friday",), "04-05": ("easter",),
        "04-14": ("vaisakhi",), "04-15": ("bohag-bihu",), "05-01": ("buddha-purnima",),
        "05-27": ("bakrid",), "06-26": ("muharram",), "07-16": ("rath-yatra",),
        "08-26": ("onam", "milad"), "08-28": ("raksha-bandhan",), "09-04": ("janmashtami",),
        "09-14": ("ganesh-chaturthi",), "10-18": ("durga-puja",), "10-19": ("durga-puja",),
        "10-20": ("dussehra", "durga-puja"), "11-08": ("diwali",), "11-11": ("bhai-dooj",),
        "11-15": ("chhath",), "11-24": ("guru-nanak-jayanti",),
    },
    2027: {
        "01-14": ("sankranti",), "01-15": ("pongal",), "02-11": ("basant-panchami",),
        "03-06": ("shivratri",), "03-10": ("eid",), "03-23": ("holi",), "03-26": ("good-friday",),
        "03-28": ("easter",), "04-07": ("ugadi",), "04-14": ("vaisakhi",),
        "04-15": ("ram-navami", "bohag-bihu"), "04-19": ("mahavir-jayanti",), "05-17": ("bakrid",),
        "05-20": ("buddha-purnima",), "06-16": ("muharram",), "07-05": ("rath-yatra",),
        "08-15": ("milad",), "08-17": ("raksha-bandhan",), "08-25": ("janmashtami",),
        "09-04": ("ganesh-chaturthi",), "09-12": ("onam",), "10-06": ("durga-puja",),
        "10-07": ("durga-puja",), "10-08": ("durga-puja",), "10-09": ("dussehra",),
        "10-29": ("diwali",), "10-31": ("bhai-dooj",), "11-04": ("chhath",),
        "11-14": ("guru-nanak-jayanti",),
    },
}
MOON_SIGHTING = {"eid", "bakrid", "muharram", "milad"}


def today_in_india() -> date:
    return datetime.now(IST).date()


def observance_info(key: str) -> dict:
    english, hindi = NAMES[key]
    return {"id": key, "en-IN": english, "hi-IN": hindi, "tentative": key in MOON_SIGHTING}


def events_for(day: date) -> tuple[str, ...]:
    month_day = day.isoformat()[5:]
    return FIXED_DATES.get(month_day, ()) + MOVABLE_DATES.get(day.year, {}).get(month_day, ())


def indian_calendar(year: int) -> dict:
    movable = MOVABLE_DATES.get(year, {})
    events = []
    for month_day in sorted(FIXED_DATES.keys() | movable.keys()):
        day = date.fromisoformat(f"{year:04d}-{month_day}")
        events.extend({"date": day.isoformat(), **observance_info(key)} for key in events_for(day))
    sources = [CENTRAL_CALENDAR, RESTRICTED_CALENDARS[year]] if year in RESTRICTED_CALENDARS else []
    return {"year": year, "events": events, "movable_dates": bool(movable), "sources": sources}


@dataclass(frozen=True)
class PlanDay:
    date: date
    occasion: str | None

    @classmethod
    def select(cls, day: date, theme: str = "auto") -> "PlanDay":
        events = events_for(day)
        if theme == "regular":
            return cls(day, None)
        if theme == "auto":
            return cls(day, events[0] if events else None)
        if theme in events:
            return cls(day, theme)
        raise ValueError("The selected observance is not listed for this date")

    def info(self) -> dict | None:
        return observance_info(self.occasion) if self.occasion else None
