"use strict";

const copy = {
  "en-IN": {
    heroFirst: "Your day,", heroSecond: "all mapped out.",
    intro: "Choose a date, starting point, and group. Find real places to visit from morning to evening.",
    plannerLabel: "Day planner", destination: "Destination",
    useLocation: "Use current location", locating: "Finding your current location…",
    usingLocation: "Using your current location.", usingApproximate: "Using your approximate city.",
    usingCoordinates: "Location found. The planner will look up your starting area.",
    enterLocation: "Current location is unavailable. Enter a destination.",
    visitDate: "Plan date", planStyle: "Plan style", calendar: "Indian festival calendar",
    chooseFestival: "Choose a festival date", checkingDate: "Checking date…", autoTheme: "Based on the date", regular: "Regular day",
    calendarLoading: "Loading festival dates…", calendarUnavailable: "Festival dates could not load. You can still enter a date.",
    calendarNote: "Dates vary by region and tradition. * Estimated Islamic date, subject to local moon sighting.",
    calendarLimited: "Only some observances are available for this year.", noUpcomingFestivals: "No upcoming festivals this year",
    ramadanStart: "Start of Ramadan",
    sourceCalendar: "Holiday calendar", sourceRegional: "Additional observances",
    sourceFaith: { western: "Christian calendar in India", orthodox: "Orthodox calendar", islamic: "Islamic date estimates" },
    destinationPlaceholder: "City, area, or landmark", partyLegend: "Who’s coming?", planButton: "Plan my day",
    solo: "Solo", friends: "Friends", couple: "Couple", family: "Family",
    morning: "Morning", lunch: "Lunch", afternoon: "Afternoon", evening: "Evening",
    pauseScene: "Pause scene animation",
    explore: "Explore the day", timeOfDay: "Time of day", fullRoute: "See your full route",
    example: "Bengaluru sample", routePreview: "Your day route", loadingSample: "Loading sample stops…",
    preview: "Preview a sample route", listen: "Listen to your route", whatsapp: "Share to WhatsApp",
    routeWalk: "Santa’s route", routeStops: "Stops in visit order",
    pauseWalk: "Pause", playWalk: "Play route", replayWalk: "Replay",
    saveCard: "Save route card", footer: "Merry Shipmas 2026", contributors: "contributors",
    researching: "Finding nearby places for your date and checking their map locations.", ready: "Your route is below.",
    sample: "Sample route", route: "A day in", confirmed: "Confirmed for this date", checkHours: "Check opening hours",
    checkHolidayHours: "Check holiday hours", checkFestivalSchedule: "Check festival schedule",
    maps: "Google Maps", mapsPin: "Google Maps pin", source: "Source", approx: "Starting from your approximate city from IP location.",
    play: "Tap play to hear your route.", audioFailed: "Audio is unavailable. Your route is below.",
    saved: "Route card downloaded.", saveError: "The route card could not be saved.",
    errors: {
      invalid_location: "Try again or enter a destination.",
      invalid_date: "Choose a date for your outing.",
      past_date: "Choose today or a future date.",
      invalid_theme: "Choose a festival listed for this date or select Regular day.",
      say_city: "Enter a destination, for example “Kochi.”",
      no_sources: "I couldn’t find enough source information for that area. Try naming a nearby city.",
      no_mapped_stops: "I found places nearby, but couldn’t confirm their exact locations. Try another starting point in the area.",
      no_festival_stops: "I couldn’t verify places connected to this festival for your date. Try a nearby city or a different date.",
      not_configured: "Live planning needs API keys. You can preview a sample route in the meantime.",
      llm_busy: "The planner is handling unusually high demand. Try again in a moment.",
      search_unavailable: "Local search is temporarily unavailable. Try again shortly.",
      search_limit: "Live venue search has reached its usage limit.",
      fallback: "Your route didn’t load. Try again in a moment.",
    },
  },
  "hi-IN": {
    heroFirst: "आपका दिन,", heroSecond: "सुबह से शाम तक।",
    intro: "तारीख, शुरू करने की जगह और अपना समूह चुनें। सुबह से शाम तक घूमने की जगहें पाएँ।",
    plannerLabel: "दिन की योजना", destination: "गंतव्य",
    useLocation: "मौजूदा स्थान इस्तेमाल करें", locating: "आपका मौजूदा स्थान ढूँढ रहे हैं…",
    usingLocation: "आपके मौजूदा स्थान से प्लान बनेगा।", usingApproximate: "आपके अनुमानित शहर से प्लान बनेगा।",
    usingCoordinates: "स्थान मिल गया। प्लान बनाते समय आपका इलाका ढूँढेंगे।",
    enterLocation: "मौजूदा स्थान नहीं मिला। कोई गंतव्य लिखें।",
    visitDate: "प्लान की तारीख", planStyle: "प्लान का प्रकार", calendar: "भारतीय त्योहार कैलेंडर",
    chooseFestival: "त्योहार की तारीख चुनें", checkingDate: "तारीख जाँची जा रही है…", autoTheme: "तारीख के अनुसार", regular: "सामान्य दिन",
    calendarLoading: "त्योहारों की तारीखें लोड हो रही हैं…", calendarUnavailable: "त्योहारों की तारीखें नहीं मिलीं। आप तारीख चुन सकते हैं।",
    calendarNote: "तारीखें क्षेत्र और परंपरा के अनुसार बदल सकती हैं। * अनुमानित इस्लामी तारीख, स्थानीय चाँद दिखने पर निर्भर।",
    calendarLimited: "इस साल के लिए कुछ ही त्योहारों की तारीखें उपलब्ध हैं।", noUpcomingFestivals: "इस साल कोई आगामी त्योहार नहीं है",
    ramadanStart: "रमज़ान की शुरुआत",
    sourceCalendar: "अवकाश कैलेंडर", sourceRegional: "अन्य त्योहार",
    sourceFaith: { western: "भारत में ईसाई कैलेंडर", orthodox: "ऑर्थोडॉक्स कैलेंडर", islamic: "अनुमानित इस्लामी तारीखें" },
    destinationPlaceholder: "शहर, इलाका या मशहूर जगह", partyLegend: "कौन साथ आ रहा है?", planButton: "दिन का प्लान बनाएं",
    solo: "अकेले", friends: "दोस्त", couple: "साथी", family: "परिवार",
    morning: "सुबह", lunch: "दोपहर का खाना", afternoon: "दोपहर", evening: "शाम",
    pauseScene: "एनीमेशन रोकें",
    explore: "दिन की झलक", timeOfDay: "दिन का समय", fullRoute: "पूरा रूट देखें",
    example: "बेंगलुरु का नमूना", routePreview: "आपके दिन का रूट", loadingSample: "नमूना रूट लोड हो रहा है…",
    preview: "एक नमूना प्लान देखें",
    routeWalk: "सांता का रूट", routeStops: "घूमने की जगहें क्रम से",
    pauseWalk: "रोकें", playWalk: "रूट चलाएँ", replayWalk: "फिर चलाएँ",
    listen: "अपना प्लान सुनें", whatsapp: "WhatsApp पर शेयर करें", saveCard: "रूट कार्ड सेव करें",
    footer: "Merry Shipmas 2026", contributors: "योगदानकर्ता",
    researching: "आपकी तारीख के लिए पास की जगहें खोजकर उनकी मैप लोकेशन जाँच रहे हैं।",
    ready: "आपका प्लान नीचे है।", sample: "नमूना रूट", route: "दिन का प्लान", confirmed: "इस तारीख के लिए पुष्टि",
    checkHours: "खुलने का समय जाँचें", checkHolidayHours: "छुट्टी का समय जाँचें", checkFestivalSchedule: "त्योहार का समय जाँचें",
    maps: "Google Maps", mapsPin: "Google Maps पिन", source: "स्रोत", approx: "आईपी लोकेशन से मिले अनुमानित शहर के आधार पर।",
    play: "प्लान सुनने के लिए प्ले दबाएं।", audioFailed: "ऑडियो अभी उपलब्ध नहीं है। आपका प्लान नीचे है।",
    saved: "रूट कार्ड डाउनलोड हो गया।", saveError: "रूट कार्ड सेव नहीं हो सका।",
    errors: {
      invalid_location: "फिर कोशिश करें या अपना गंतव्य लिखें।",
      invalid_date: "अपने प्लान के लिए तारीख चुनें।",
      past_date: "आज या आने वाली कोई तारीख चुनें।",
      invalid_theme: "इस तारीख का कोई त्योहार या सामान्य दिन चुनें।",
      say_city: "जगह का नाम लिखें, जैसे “कोच्चि।”",
      no_sources: "इस इलाके के लिए पर्याप्त जानकारी नहीं मिली। पास के किसी शहर का नाम बोलें।",
      no_mapped_stops: "पास में जगहें मिलीं, लेकिन उनका सटीक स्थान नहीं मिला। इसी इलाके में कोई दूसरी शुरुआती जगह चुनें।",
      no_festival_stops: "इस तारीख पर त्योहार से जुड़ी जगहों की पुष्टि नहीं हो सकी। कोई पास का शहर या दूसरी तारीख चुनें।",
      not_configured: "लाइव प्लान के लिए API कुंजियाँ चाहिए। अभी आप नमूना रूट देख सकते हैं।",
      llm_busy: "अभी प्लान बनाने के बहुत सारे अनुरोध आ रहे हैं। थोड़ी देर बाद फिर कोशिश करें।",
      search_unavailable: "स्थानीय खोज अभी उपलब्ध नहीं है। थोड़ी देर बाद फिर कोशिश करें।",
      search_limit: "लाइव खोज की इस्तेमाल सीमा पूरी हो गई है।",
      fallback: "आपका प्लान लोड नहीं हुआ। थोड़ी देर बाद फिर कोशिश करें।",
    },
  },
};

const el = (id) => document.getElementById(id);
const audio = el("audio");
const planForm = el("plan-form");
const destinationInput = el("destination");
const visitDate = el("visit-date");
const theme = el("plan-theme");
const festivalJump = el("festival-jump");
const stage = el("route-stage");
const periodButtons = [...document.querySelectorAll(".day-parts button")];
const samples = new Map();
const sampleRequests = new Map();
const calendars = new Map();
const calendarRequests = new Map();
const selectedParty = () => planForm.querySelector("input[name='party']:checked").value;
const languageButtons = [...document.querySelectorAll("[data-lang]")];
let language = "en-IN";
try {
  const stored = localStorage.getItem("santaroute-language");
  if (Object.hasOwn(copy, stored)) language = stored;
} catch { /* The picker still works if storage is blocked. */ }

let plannerState = "idle";
let messageKey = "";
let currentPlan = null;
let openedSampleKey = "";
let stageShowsRoute = false;
let audioURL = "";
let audioMessage = "";
let shareMessage = "";
let manualLocation = false;
let detectedLocation = null;
let locationRequest = null;

const indiaDateFormat = new Intl.DateTimeFormat("en-IN", {
  timeZone: "Asia/Kolkata", year: "numeric", month: "2-digit", day: "2-digit",
});

function updateDateMinimum() {
  const { year, month, day } = Object.fromEntries(indiaDateFormat.formatToParts().map(({ type, value }) => [type, value]));
  const today = `${year}-${month}-${day}`;
  if (visitDate.min !== today) visitDate.min = today;
  return today;
}

visitDate.value = updateDateMinimum();

function planDateError() {
  const today = updateDateMinimum();
  const past = visitDate.value && visitDate.value < today;
  visitDate.setCustomValidity(past ? copy[language].errors.past_date : "");
  if (past) return "past_date";
  if (!visitDate.value || visitDate.validity.rangeOverflow) return "invalid_date";
  if (plannerState === "error" && ["past_date", "invalid_date"].includes(messageKey)) setPlannerStatus("idle");
  return "";
}

function allowPlanDate() {
  const error = planDateError();
  if (!error) return true;
  setPlannerStatus("error", error);
  visitDate.reportValidity();
  return false;
}

function dateLabel(value, weekday = true) {
  return new Intl.DateTimeFormat(language, {
    timeZone: "UTC", weekday: weekday ? "long" : undefined, day: "numeric", month: "long", year: "numeric",
  }).format(new Date(`${value}T00:00:00Z`));
}

function chosenDate() {
  const today = updateDateMinimum();
  return visitDate.value >= today && !visitDate.validity.rangeOverflow ? visitDate.value : today;
}

function dateEvents() {
  const value = chosenDate();
  return (calendars.get(Number(value.slice(0, 4)))?.events || []).filter((item) => item.date === value);
}

function chosenOccasion() {
  const events = dateEvents();
  return theme.value === "auto" ? events[0] : events.find((item) => item.id === theme.value);
}

function renderCalendar(requestedTheme = theme.value) {
  const value = chosenDate();
  const year = Number(value.slice(0, 4));
  const words = copy[language];
  const calendar = calendars.get(year);
  const events = dateEvents();
  const automaticStyle = events[0]?.[language] || (calendar ? words.regular
    : calendarRequests.has(year) ? words.checkingDate : words.autoTheme);
  const options = [
    new Option(automaticStyle, "auto"),
    ...events.slice(1).map((item) => new Option(item[language], item.id)),
  ];
  if (events.length) options.push(new Option(words.regular, "regular"));
  theme.replaceChildren(...options);
  theme.value = options.some((option) => option.value === requestedTheme) ? requestedTheme : "auto";
  theme.disabled = !events.length;

  const occasion = chosenOccasion();
  let heading = words.heroFirst;
  if (occasion) {
    heading = language === "hi-IN"
      ? (occasion.id === "christmas" ? "आपका क्रिसमस," : `${occasion[language]} की सैर,`)
      : `Your ${occasion[language]},`;
  }
  if (el("hero-first").textContent !== heading) el("hero-first").textContent = heading;
  el("hero-title").classList.toggle("is-long", heading.length > 20);
  const time = el("hero-date");
  time.textContent = dateLabel(value);
  time.dateTime = value;

  const upcoming = (calendar?.events || []).filter((item) => item.date >= visitDate.min && item.id !== "ramadan-ongoing");
  festivalJump.replaceChildren(new Option(calendar && !upcoming.length ? words.noUpcomingFestivals : words.chooseFestival, ""),
    ...upcoming.map((item) => new Option(
      `${item.id === "ramadan" ? words.ramadanStart : item[language]}${item.tentative ? "*" : ""} · ${dateLabel(item.date, false)}`,
      `${item.date}|${item.id}`,
    )));
  festivalJump.disabled = !upcoming.length;
  el("calendar-note").textContent = calendar
    ? [calendar.movable_dates ? "" : words.calendarLimited, calendar.faith_sources?.islamic ? words.calendarNote : ""]
      .filter(Boolean).join(" ")
    : calendarRequests.has(year) ? words.calendarLoading : words.calendarUnavailable;
  const sources = el("calendar-sources");
  sources.replaceChildren(
    ...(calendar?.sources || []).map((url, index) => makeLink(index === 0 ? words.sourceCalendar : words.sourceRegional, url)),
    ...Object.entries(calendar?.faith_sources || {}).map(([tradition, url]) => makeLink(words.sourceFaith[tradition], url)),
  );
  sources.hidden = !sources.childElementCount;
}

async function refreshCalendar() {
  const year = Number(chosenDate().slice(0, 4));
  if (!calendars.has(year) && !calendarRequests.has(year)) {
    const request = fetch(`/api/calendar?year=${year}`, { signal: AbortSignal.timeout(5000) })
      .then((response) => response.ok ? response.json() : null)
      .catch(() => null)
      .then((calendar) => { if (calendar) calendars.set(year, calendar); })
      .finally(() => calendarRequests.delete(year));
    calendarRequests.set(year, request);
  }
  renderCalendar();
  renderStage();
  await calendarRequests.get(year);
  if (year === Number(chosenDate().slice(0, 4))) {
    renderCalendar();
    renderStage();
  }
}

function setPlannerStatus(state, message = "") {
  plannerState = state;
  messageKey = message;
  const words = copy[language];
  const busy = state === "working";
  const error = state === "error";
  const status = error ? (words.errors[message] || words.errors.fallback) : (words[message] || "");
  el("hero").dataset.activity = state;
  el("planning-track").hidden = !busy;
  el("planner-status").textContent = status;
  el("planner-status").hidden = !status;
  el("planner-status").classList.toggle("is-error", error);
  el("plan-fields").disabled = busy;
  el("plan-button").disabled = busy;
  for (const button of [...languageButtons, el("preview")]) {
    button.disabled = busy;
  }
}

function translate() {
  document.documentElement.lang = language;
  for (const node of document.querySelectorAll("[data-copy]")) node.textContent = copy[language][node.dataset.copy];
  destinationInput.placeholder = copy[language].destinationPlaceholder;
  planDateError();
  for (const node of document.querySelectorAll("[data-label]")) node.setAttribute("aria-label", copy[language][node.dataset.label]);
  document.querySelector(".language").setAttribute("aria-label", language === "hi-IN" ? "भाषा" : "Language");
  for (const button of languageButtons) button.setAttribute("aria-pressed", String(button.dataset.lang === language));
  setPlannerStatus(plannerState, messageKey);
  renderLocation();
  if (currentPlan?.sample) currentPlan = samples.get(openedSampleKey)?.[language] || samplePlan(currentPlan.date);
  if (currentPlan) renderRoute(currentPlan);
  renderCalendar();
  renderStage();
}

for (const button of languageButtons) {
  button.addEventListener("click", () => {
    language = button.dataset.lang;
    try { localStorage.setItem("santaroute-language", language); } catch { /* Optional storage. */ }
    translate();
  });
}

async function getCoordinates() {
  if (!navigator.geolocation) return null;
  const timeout = 12000;
  let timer;
  const coords = await new Promise((resolve) => {
    timer = setTimeout(() => resolve(null), timeout);
    navigator.geolocation.getCurrentPosition(
      ({ coords }) => resolve(coords), () => resolve(null), { timeout, maximumAge: 0 },
    );
  }).catch(() => null).finally(() => clearTimeout(timer));
  return coords ? { latitude: coords.latitude.toFixed(3), longitude: coords.longitude.toFixed(3) } : null;
}

async function locationJson(url, timeout, options = {}) {
  try {
    const response = await fetch(url, { ...options, signal: AbortSignal.timeout(timeout), credentials: "omit" });
    return response.ok ? await response.json() : null;
  } catch {
    return null;
  }
}

function locationLabel(value) {
  return typeof value === "string" ? value.trim().slice(0, 100) : "";
}

function locationCity(label) {
  return /^(?:bangalore|bengaluru)(?: east(?: taluk)?| \(east\))?$/i.test(label) ? "Bengaluru" : label;
}

function gpsLocation(coordinates, cityLabel, areaLabel, countryLabel) {
  const city = locationCity(cityLabel);
  const localArea = locationLabel(areaLabel);
  const area = locationCity(localArea).toLowerCase() === city.toLowerCase() ? "" : localArea;
  const country = locationLabel(countryLabel);
  const label = [...new Set([area, city, country].filter(Boolean))].join(", ");
  return { fields: { ...coordinates, nearby_city: city, nearby_area: area, nearby_country: country }, label, method: "gps" };
}

async function getLocation() {
  const coordinates = await getCoordinates();
  if (coordinates) {
    const query = new URLSearchParams({ lat: coordinates.latitude, lon: coordinates.longitude, limit: "1", lang: "en" });
    const result = await locationJson(`https://photon.komoot.io/reverse?${query}`, 5000);
    const address = result?.features?.[0]?.properties || {};
    const settlement = ["city", "town", "village"].includes(address.type) ? address.name : "";
    const neighborhood = ["locality", "neighbourhood", "suburb", "quarter"].includes(address.type) ? address.name : "";
    const city = locationLabel(address.city || settlement || address.county);
    if (city) return gpsLocation(coordinates, city, address.locality || neighborhood || address.district, address.country);

    const backupQuery = new URLSearchParams({ ...coordinates, localityLanguage: "en" });
    const backup = await locationJson(`https://api.bigdatacloud.net/data/reverse-geocode-client?${backupQuery}`, 5000);
    const backupCity = locationLabel(backup?.city || backup?.locality);
    if (backupCity) return gpsLocation(coordinates, backupCity, backup.locality, backup.countryName);
  }
  const location = await locationJson("https://ipapi.co/json/", 4000);
  const city = locationCity(locationLabel(location?.city));
  const country = locationLabel(location?.country_name);
  if (city) return { fields: { ...coordinates, ip_city: city, ip_country: country },
    label: [city, country].filter(Boolean).join(", "), method: "ip" };
  return coordinates ? { fields: coordinates, label: "", method: "coordinates" } : null;
}

function enteredDestination() {
  const value = destinationInput.value.trim();
  return manualLocation || value !== (detectedLocation?.label || "") ? value : "";
}

function renderLocation() {
  const status = el("destination-status");
  const words = copy[language];
  el("use-location").disabled = Boolean(locationRequest) && !manualLocation;
  if (enteredDestination()) {
    status.textContent = "";
  } else if (locationRequest) {
    status.textContent = words.locating;
  } else if (detectedLocation?.method === "gps") {
    status.textContent = words.usingLocation;
  } else if (detectedLocation?.method === "ip") {
    status.textContent = words.usingApproximate;
  } else if (detectedLocation?.method === "coordinates") {
    status.textContent = words.usingCoordinates;
  } else {
    status.textContent = words.enterLocation;
  }
}

function resolveLocation(refresh = false) {
  if (locationRequest) return locationRequest;
  if (detectedLocation && !refresh) return Promise.resolve(detectedLocation.fields);
  locationRequest = getLocation().catch(() => null).then((location) => {
    const canFill = !manualLocation && !enteredDestination();
    detectedLocation = location;
    if (canFill) destinationInput.value = location?.label || "";
    return location?.fields || {};
  }).finally(() => {
    locationRequest = null;
    renderLocation();
  });
  renderLocation();
  return locationRequest;
}

function locateOnVisible() {
  if (document.visibilityState === "visible" && !manualLocation && detectedLocation?.method !== "gps") {
    resolveLocation(true);
  }
}

document.addEventListener("visibilitychange", locateOnVisible);

destinationInput.addEventListener("input", () => {
  manualLocation = true;
  renderLocation();
});
el("use-location").addEventListener("click", () => {
  manualLocation = false;
  destinationInput.value = detectedLocation?.label || "";
  resolveLocation(true);
  renderLocation();
});

function clearAudio() {
  audio.pause();
  audio.removeAttribute("src");
  audio.load();
  if (audioURL) URL.revokeObjectURL(audioURL);
  audioURL = "";
  el("listen").hidden = true;
  audioMessage = "";
}

function reportAudio(message) {
  audioMessage = message;
  el("audio-status").hidden = !message;
  el("audio-status").textContent = message ? copy[language][message] : "";
}

async function submitPlan(form, location) {
  setPlannerStatus("working", locationRequest && location ? "locating" : "researching");
  audio.pause();
  try {
    if (location) {
      const fields = await location;
      if (!fields.latitude && !fields.ip_city) throw new Error("say_city");
      for (const [key, value] of Object.entries(fields)) form.append(key, value);
    }
    setPlannerStatus("working", "researching");
    const response = await fetch("/api/plan", { method: "POST", body: form, signal: AbortSignal.timeout(165000) });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "fallback");

    currentPlan = { ...result.visual_plan, locationSource: result.location_source };
    if (result.location_source === "gps" && detectedLocation && !enteredDestination() && detectedLocation.method !== "gps") {
      detectedLocation = { ...detectedLocation, label: currentPlan.location, method: "gps" };
      destinationInput.value = currentPlan.location;
      renderLocation();
    }
    stageShowsRoute = true;
    stage.dataset.period = currentPlan.stops[0]?.period || "morning";
    renderStage();
    clearAudio();
    showRoute();
    if (result.audio_base64) {
      try {
        const bytes = Uint8Array.from(atob(result.audio_base64), (char) => char.charCodeAt(0));
        audioURL = URL.createObjectURL(new Blob([bytes], { type: result.audio_mime }));
        audio.src = audioURL;
        el("listen").hidden = false;
        audio.play().catch((error) => reportAudio(error.name === "NotAllowedError" ? "play" : "audioFailed"));
      } catch { reportAudio("audioFailed"); }
    } else if (result.audio_error) {
      reportAudio("audioFailed");
    }
  } catch (error) {
    setPlannerStatus("error", error.message);
    if (error.message === "say_city") destinationInput.focus();
  }
}

planForm.addEventListener("submit", (event) => {
  event.preventDefault();
  if (el("plan-fields").disabled) return;
  if (!allowPlanDate()) return;
  const destination = enteredDestination();
  const form = new FormData(planForm);
  if (destination) form.set("destination", destination);
  else form.delete("destination");
  form.set("date", visitDate.value);
  form.set("theme", theme.value);
  form.set("language", language);
  submitPlan(form, destination ? null : resolveLocation());
});

audio.addEventListener("playing", () => reportAudio(""));

function node(tag, className, text) {
  const element = document.createElement(tag);
  if (className) element.className = className;
  if (text) element.textContent = text;
  return element;
}

function makeLink(text, href) {
  const link = node("a", "", text);
  const url = new URL(href);
  if (["https:", "http:"].includes(url.protocol)) link.href = url.href;
  link.rel = "noopener noreferrer";
  link.target = "_blank";
  return link;
}

function routeTitle(plan) {
  const words = copy[language];
  const occasion = plan.occasion?.[language];
  if (occasion) return language === "hi-IN" ? `${plan.location} · ${occasion}` : `${occasion} in ${plan.location}`;
  return language === "hi-IN" ? `${plan.location} · ${words.route}` : `${words.route} ${plan.location}`;
}

function stopStatus(stop, plan) {
  const words = copy[language];
  if (stop.availability === "confirmed") return words.confirmed;
  if (stop.festival_stop) return words.checkFestivalSchedule;
  return plan.occasion ? words.checkHolidayHours : words.checkHours;
}

function renderRoute(plan, animateWalk = false) {
  const words = copy[language];
  el("result-date").textContent = [plan.sample ? words.sample : "", words[plan.party], dateLabel(plan.date)].filter(Boolean).join(" · ");
  el("result-title").textContent = routeTitle(plan);
  el("result-summary").textContent = plan.summary;
  el("stops").replaceChildren(...plan.stops.map((stop, index) => {
    const row = node("li");
    row.style.setProperty("--stop-index", index);
    if (stop.period) row.dataset.period = stop.period;
    const marker = node("span", "timeline-marker");
    marker.setAttribute("aria-hidden", "true");
    const content = node("div", "stop");
    const meta = node("div", "stop-meta");
    const time = node("time", "stop-time", stop.time);
    time.dateTime = stop.time;
    const status = node("span", `stop-status ${stop.availability}`, stopStatus(stop, plan));
    if (stop.evidence) status.title = stop.evidence;
    if (stop.period) meta.append(node("span", "stop-period", words[stop.period]));
    meta.append(time, status);
    const links = node("div", "stop-links");
    if (stop.maps_url) links.append(makeLink(stop.map_pin ? words.mapsPin : words.maps, stop.maps_url));
    if (stop.source_url) links.append(makeLink(words.source, stop.source_url));
    content.append(meta, node("h3", "", stop.name));
    if (stop.address) content.append(node("p", "address", stop.address));
    content.append(node("p", "", stop.highlight));
    if (links.childElementCount) content.append(links);
    row.append(marker, content);
    return row;
  }));
  renderRouteWalk(plan.stops, words, animateWalk);
  const note = [plan.locationSource === "ip" ? words.approx : "", plan.route_note].filter(Boolean).join(" ");
  el("route-note").textContent = note;
  el("route-note").hidden = !note;
  const items = plan.stops.map((stop) => [
    `${stop.time} · ${stop.name}`, stop.highlight, stopStatus(stop, plan), stop.maps_url,
  ].filter(Boolean).join("\n"));
  const share = ["SantaRoute", routeTitle(plan), el("result-date").textContent, ...items, plan.route_note].filter(Boolean).join("\n\n");
  el("whatsapp").href = `https://wa.me/?text=${encodeURIComponent(share)}`;
  reportAudio(audioMessage);
  reportShare(shareMessage);
}

function showRoute() {
  shareMessage = "";
  renderRoute(currentPlan, true);
  el("result").hidden = false;
  el("stops").setAttribute("data-reveal", "");
  setPlannerStatus("idle", "ready");
  el("result-title").focus({ preventScroll: true });
  el("result").scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "instant" : "smooth" });
}

function samplePlan(date) {
  const hindi = language === "hi-IN";
  const sampleStops = [
    ["09:30", "morning", "St. Mary's Basilica", "Shivaji Nagar", "Start in Shivaji Nagar and check the church’s visiting hours.", "शिवाजी नगर से शुरू करें और चर्च में जाने का समय जाँचें।",
      "https://www.google.com/maps/search/?api=1&query=St.+Mary%27s+Basilica%2C+Bengaluru&query_place_id=ChIJ8VNf1mMWrjsRwsMEl564ksQ"],
    ["12:15", "lunch", "Koshy's", "St. Mark’s Road", "Take a lunch break near St. Mark’s Road.", "सेंट मार्क्स रोड के पास दोपहर का खाना खाएँ।",
      "https://www.google.com/maps?cid=711043132304341258"],
    ["15:00", "afternoon", "Cubbon Park", "Kasturba Road", "Leave time for a relaxed walk around the park if gates are open.", "अगर पार्क खुला हो तो आराम से टहलने के लिए समय रखें।",
      "https://www.google.com/maps/search/?api=1&query=Sri+Chamarajendra+Park&query_place_id=ChIJL2fQ53MWrjsRuN9D6aalLMY"],
    ["18:00", "evening", "UB City", "Vittal Mallya Road", "Take an evening stroll and check what’s open for dinner.", "शाम को टहलें और रात के खाने के लिए खुली जगहें देखें।",
      "https://www.google.com/maps?cid=16228851599599001482"],
  ];
  return {
    sample: true, date, location: hindi ? "बेंगलुरु" : "Bengaluru",
    summary: hindi ? "बेंगलुरु के केंद्र में सुबह से शाम तक का एक उदाहरण।" : "An example day in central Bengaluru, from morning to evening.",
    route_note: hindi ? "समय उदाहरण के लिए हैं। जाने से पहले खुलने का समय जाँचें।" : "Times are illustrative. Check opening hours before visiting.",
    stops: sampleStops.map(([time, period, name, address, en, hi, mapsUrl]) => ({
      time, period, name, address, highlight: hindi ? hi : en, availability: "check_hours", maps_url: mapsUrl,
    })),
  };
}

function sampleKey() {
  return new URLSearchParams({ party: selectedParty(), date: chosenDate(), theme: theme.value }).toString();
}

async function loadSample(key) {
  if (samples.has(key)) return samples.get(key);
  if (!sampleRequests.has(key)) {
    const request = fetch(`/api/sample?${key}`, { signal: AbortSignal.timeout(5000) })
      .then((response) => response.ok ? response.json() : null)
      .catch(() => null)
      .then((locales) => {
        if (locales) samples.set(key, locales);
        return locales;
      })
      .finally(() => sampleRequests.delete(key));
    sampleRequests.set(key, request);
  }
  return sampleRequests.get(key);
}

function renderStage() {
  const words = copy[language];
  const party = selectedParty();
  const key = sampleKey();
  const loading = !stageShowsRoute && sampleRequests.has(key);
  const plan = stageShowsRoute ? currentPlan : samples.get(key)?.[language] || samplePlan(chosenDate());
  const occasion = stageShowsRoute ? plan.occasion : chosenOccasion();
  stage.dataset.occasion = occasion?.id || "regular";
  const available = new Set(plan.stops.map((stop) => stop.period));
  if (!available.has(stage.dataset.period)) stage.dataset.period = plan.stops[0]?.period || "morning";
  const stop = loading ? null : plan.stops.find((item) => item.period === stage.dataset.period) || plan.stops[0];
  const stageParty = plan.party || party;
  if (stage.dataset.party !== stageParty) stage.dataset.party = stageParty;
  el("stage-kicker").textContent = [stageShowsRoute ? words.routePreview : words.example,
    stageShowsRoute ? occasion?.[language] : "", words[plan.party]].filter(Boolean).join(" · ");
  el("stage-title").textContent = stageShowsRoute ? plan.location : words.explore;
  el("preview-label").textContent = words[stageShowsRoute ? "fullRoute" : "preview"];
  const time = el("stage-time");
  time.textContent = stop?.time || "";
  time.dateTime = stop?.time || "";
  el("stage-venue").textContent = loading ? words.loadingSample : stop?.name || "";
  el("stage-highlight").textContent = stop?.highlight || "";
  for (const button of periodButtons) {
    button.setAttribute("aria-pressed", String(button.dataset.period === stage.dataset.period));
    button.disabled = !available.has(button.dataset.period);
  }
}

async function refreshSample() {
  const key = sampleKey();
  const request = loadSample(key);
  renderStage();
  await request;
  if (!stageShowsRoute && sampleKey() === key) renderStage();
}

function refreshDateAfterFocus() {
  const previousMinimum = visitDate.min;
  planDateError();
  if (visitDate.min !== previousMinimum) refreshCalendar();
}

window.addEventListener("focus", refreshDateAfterFocus);
visitDate.addEventListener("focus", refreshDateAfterFocus);
festivalJump.addEventListener("focus", refreshDateAfterFocus);
visitDate.addEventListener("input", planDateError);

planForm.addEventListener("change", (event) => {
  if (event.target === visitDate) {
    const error = planDateError();
    if (error === "past_date") visitDate.reportValidity();
    if (error) return;
    theme.value = "auto";
    refreshCalendar();
  } else if (event.target === theme) {
    renderCalendar();
  } else if (event.target.name !== "party") {
    return;
  }
  stageShowsRoute = false;
  refreshSample();
});
festivalJump.addEventListener("change", () => {
  if (!festivalJump.value) return;
  const [date, occasion] = festivalJump.value.split("|");
  if (date < updateDateMinimum()) {
    refreshCalendar();
    return;
  }
  visitDate.value = date;
  planDateError();
  renderCalendar(occasion);
  stageShowsRoute = false;
  refreshSample();
});
for (const button of periodButtons) {
  button.addEventListener("click", () => {
    stage.dataset.period = button.dataset.period;
    renderStage();
  });
}
el("preview").addEventListener("click", async () => {
  if (stageShowsRoute) {
    showRoute();
    return;
  }
  if (!allowPlanDate()) return;
  const preview = el("preview");
  const key = sampleKey();
  const previousPlan = currentPlan;
  preview.disabled = true;
  const examples = await loadSample(key);
  if (plannerState === "working") return;
  preview.disabled = false;
  if (currentPlan !== previousPlan || sampleKey() !== key) return;
  clearAudio();
  openedSampleKey = key;
  currentPlan = examples?.[language] || samplePlan(chosenDate());
  showRoute();
});

function reportShare(message) {
  shareMessage = message;
  el("share-status").hidden = !message;
  el("share-status").textContent = message ? copy[language][message] : "";
}

function wrapText(context, text, width) {
  const words = text.trim().split(/\s+/);
  const lines = [];
  let line = "";
  for (const word of words) {
    const next = line ? `${line} ${word}` : word;
    if (line && context.measureText(next).width > width) {
      lines.push(line);
      line = word;
    } else {
      line = next;
    }
  }
  if (line) lines.push(line);
  return lines;
}

function createCard(plan) {
  const canvas = document.createElement("canvas");
  const context = canvas.getContext("2d");
  const width = 860;
  const font = '"Segoe UI", "Nirmala UI", sans-serif';
  const chunks = [];
  let y = 58;
  const add = (text, style, color, spacing, after = 0) => {
    context.font = style;
    for (const line of wrapText(context, text, width - 110)) {
      chunks.push({ line, y, style, color });
      y += spacing;
    }
    y += after;
  };
  add("✦  SantaRoute", `700 27px ${font}`, "#a33c2d", 41);
  add(el("result-date").textContent, `650 20px ${font}`, "#576659", 34);
  add(routeTitle(plan), '600 45px Georgia, "Nirmala UI", serif', "#203d31", 58, 4);
  add(plan.summary, `24px ${font}`, "#405649", 34, 28);
  for (const stop of plan.stops) {
    add(`${stop.time}  ·  ${stopStatus(stop, plan)}`, `650 21px ${font}`, "#a33c2d", 31);
    add(stop.name, `700 29px ${font}`, "#203d31", 38);
    add([stop.address, stop.highlight].filter(Boolean).join("  ·  "), `23px ${font}`, "#405649", 34, 24);
  }
  if (plan.route_note) add(plan.route_note, `22px ${font}`, "#405649", 32);
  canvas.width = width;
  canvas.height = y + 18;
  context.fillStyle = "#fff8e9";
  context.fillRect(0, 0, width, canvas.height);
  context.strokeStyle = "#d3b98d";
  context.lineWidth = 2;
  context.strokeRect(18, 18, width - 36, canvas.height - 36);
  context.textBaseline = "top";
  for (const { line, y, style, color } of chunks) {
    context.font = style;
    context.fillStyle = color;
    context.fillText(line, 53, y, width - 106);
  }
  return new Promise((resolve) => canvas.toBlob(resolve, "image/png"));
}

el("save-card").addEventListener("click", async () => {
  const button = el("save-card");
  const plan = currentPlan;
  button.disabled = true;
  try {
    const image = await createCard(plan);
    if (!image) throw new Error("No PNG");
    const url = URL.createObjectURL(image);
    const download = node("a");
    download.href = url;
    download.download = `SantaRoute-${plan.date}.png`;
    document.body.append(download);
    download.click();
    download.remove();
    setTimeout(() => URL.revokeObjectURL(url), 60000);
    reportShare("saved");
  } catch { reportShare("saveError"); }
  finally { button.disabled = false; }
});

locateOnVisible();
translate();
refreshCalendar();
refreshSample();
