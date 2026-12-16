"""Traditional Christian dates and provisional civil Hijri dates for India."""

from datetime import date, timedelta
from typing import Iterator

CALENDAR_YEARS = range(1900, 2100)
FAITH_SOURCES = {
    "western": "https://www.archdioceseofhyderabad.org/downloads/ordo/Archdiocese-Hyderabad--ORDO-TCBC-2025-26.pdf",
    "orthodox": "https://www.oca.org/fs/paschal-cycle",
    "islamic": "https://aa.usno.navy.mil/faq/islamic",
}

CHRISTIAN_FIXED = {
    (1, 7): "orthodox-christmas", (2, 2): "candlemas",
    (3, 19): "saint-joseph", (6, 24): "nativity-john-baptist", (6, 29): "saints-peter-paul",
    (7, 3): "saint-thomas", (8, 15): "assumption", (9, 8): "nativity-mary",
    (9, 14): "holy-cross", (11, 1): "all-saints", (11, 2): "all-souls",
    (12, 3): "saint-francis-xavier", (12, 8): "immaculate-conception",
    (12, 24): "christmas-eve", (12, 26): "saint-stephen",
}
WESTERN_EASTER_OFFSETS = {
    -46: "ash-wednesday", -7: "palm-sunday", -3: "maundy-thursday", -2: "good-friday", -1: "holy-saturday",
    0: "easter", 1: "easter-monday", 7: "divine-mercy", 42: "ascension", 49: "pentecost",
    56: "trinity-sunday", 63: "corpus-christi", 68: "sacred-heart",
}
ORTHODOX_EASTER_OFFSETS = {
    -48: "orthodox-clean-monday", -7: "orthodox-palm-sunday", -3: "orthodox-holy-thursday",
    -2: "orthodox-good-friday", -1: "orthodox-holy-saturday", 0: "orthodox-easter",
    1: "orthodox-bright-monday", 39: "orthodox-ascension", 49: "orthodox-pentecost",
}
HIJRI_DATES = {
    (1, 1): "islamic-new-year", (1, 10): "muharram", (2, 20): "arbaeen", (3, 12): "milad",
    (7, 13): "hazrat-ali", (7, 27): "shab-e-miraj", (8, 15): "shab-e-barat",
    (9, 1): "ramadan", (9, 27): "laylat-al-qadr", (10, 1): "eid",
    (12, 8): "hajj-begins", (12, 9): "arafah", (12, 10): "bakrid",
}
MOON_SIGHTING = set(HIJRI_DATES.values()) | {"jamat-ul-vida"}

# Date ordinals count from 1 January 1 CE. The civil Hijri epoch is 19 July 622 CE.
HIJRI_EPOCH = date(622, 7, 19).toordinal()
# Delhi moon-sighting committees confirmed 19 February as the first fast in 1447.
RAMADAN_STARTS = {1447: date(2026, 2, 19)}


def western_easter(year: int) -> date:
    """Meeus/Jones/Butcher Gregorian computus."""
    century, year_in_century = divmod(year, 100)
    quad_century, century_remainder = divmod(century, 4)
    quad_year, year_remainder = divmod(year_in_century, 4)
    golden = year % 19
    solar = (century + 8) // 25
    lunar = (century - solar + 1) // 3
    epact = (19 * golden + century - quad_century - lunar + 15) % 30
    weekday = (32 + 2 * century_remainder + 2 * quad_year - epact - year_remainder) % 7
    correction = (golden + 11 * epact + 22 * weekday) // 451
    month, day = divmod(epact + weekday - 7 * correction + 114, 31)
    return date(year, month, day + 1)


def orthodox_easter(year: int) -> date:
    lunar = (19 * (year % 19) + 15) % 30
    weekday = (2 * (year % 4) + 4 * (year % 7) - lunar + 34) % 7
    month, day = divmod(lunar + weekday + 114, 31)
    # Julian Pascha falls in March or April. Convert the date to Gregorian.
    return date(year, month, 1) + timedelta(days=day + year // 100 - year // 400 - 2)


def christian_dates(year: int) -> Iterator[tuple[date, str]]:
    for (month, day), key in CHRISTIAN_FIXED.items():
        yield date(year, month, day), key
    # Epiphany, Ascension and Corpus Christi use the Indian Catholic Sunday observance.
    epiphany_week = date(year, 1, 2)
    yield epiphany_week + timedelta(days=(6 - epiphany_week.weekday()) % 7), "epiphany"
    easter_date = western_easter(year)
    for easter, offsets in ((easter_date, WESTERN_EASTER_OFFSETS),
                            (orthodox_easter(year), ORTHODOX_EASTER_OFFSETS)):
        for offset, key in offsets.items():
            yield easter + timedelta(days=offset), key
    annunciation = date(year, 3, 25)
    if -7 <= (annunciation - easter_date).days <= 7:
        annunciation = easter_date + timedelta(days=8)
    elif annunciation.weekday() == 6:
        annunciation += timedelta(days=1)
    yield annunciation, "annunciation"
    advent = date(year, 11, 27)
    advent += timedelta(days=(6 - advent.weekday()) % 7)
    yield advent, "advent"
    yield advent - timedelta(days=7), "christ-the-king"


def hijri_date(year: int, month: int, day: int) -> date:
    months = (59 * (month - 1) + 1) // 2
    days = 354 * (year - 1) + (3 + 11 * year) // 30
    return date.fromordinal(HIJRI_EPOCH + days + months + day - 1)


def islamic_dates(year: int, published: dict[str, list[date]]) -> Iterator[tuple[date, str]]:
    start = date(year, 1, 1)
    approximate_year = (start.toordinal() - HIJRI_EPOCH) * 30 // 10631 + 1
    for hijri_year in range(approximate_year - 1, approximate_year + 3):
        dates = {key: hijri_date(hijri_year, month, day) for (month, day), key in HIJRI_DATES.items()}
        ramadan_start = RAMADAN_STARTS.get(hijri_year, dates["ramadan"])
        dates["laylat-al-qadr"] += ramadan_start - dates["ramadan"]
        dates["ramadan"] = ramadan_start
        for key, official_dates in published.items():
            if key in dates:
                official = next((day for day in official_dates if abs((day - dates[key]).days) <= 3), None)
                if official:
                    difference = official - dates[key]
                    dates[key] = official
                    if key == "muharram":
                        dates["islamic-new-year"] += difference
                    if key == "bakrid":
                        dates["arafah"] += difference
                        dates["hajj-begins"] += difference
        # These observances take place after sunset on the preceding civil date.
        for key in ("shab-e-miraj", "shab-e-barat", "laylat-al-qadr"):
            dates[key] -= timedelta(days=1)
        eid = dates["eid"]
        dates["jamat-ul-vida"] = eid - timedelta(days=(eid.weekday() - 4) % 7 or 7)
        for key, day in dates.items():
            if day.year == year and key not in published:
                yield day, key

        ramadan_day = dates["ramadan"] + timedelta(days=1)
        while ramadan_day < eid:
            if ramadan_day.year == year:
                yield ramadan_day, "ramadan-ongoing"
            ramadan_day += timedelta(days=1)
