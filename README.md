# SantaRoute

![tag:innovationlab](https://img.shields.io/badge/innovationlab-3D8BD3)
![tag:hackathon](https://img.shields.io/badge/hackathon-5F43F1)

SantaRoute is a bilingual day planner. Start from your current location or enter a city, area, or landmark, choose a date, pick **Solo**, **Friends**, **Couple**, or **Family**, and select **Plan my day**. SantaRoute plans morning, lunch, afternoon, and evening with source links, audio playback, a downloadable route card, and WhatsApp sharing. The same planner serves text requests in Agentverse and ASI:One.

The date picker starts at today's date in India and accepts today and future dates. **Plan style** automatically displays the observance for the selected date or **Regular day** for an ordinary date. You can choose another observance when dates overlap or switch to a regular outing. Open **Indian festival calendar** to jump to an upcoming observance. The calendar includes published national and regional dates for 2026 and 2027, plus recurring Western Christian, selected Orthodox Christian, and Islamic dates from 1900 to 2099. Christian dates can vary by church. Islamic dates carry an asterisk because local moon sighting can shift them. Ramadan planning applies throughout the month, and the night observances appear on the civil date when the evening begins. [Indian holiday calendar](https://www.iirs.gov.in/holidaycalender/) · [Catholic calendar for India](https://www.archdioceseofhyderabad.org/downloads/ordo/Archdiocese-Hyderabad--ORDO-TCBC-2025-26.pdf) · [Orthodox Paschal calendar](https://www.oca.org/fs/paschal-cycle) · [Islamic date projections](https://aa.usno.navy.mil/faq/islamic)

**Santa’s route** animates the itinerary in visit order. Pause or replay it, or select a marker to highlight its stop. Use the stop’s Google Maps link for directions. With reduced motion enabled, the timeline offers the same stop markers as a static view.

## Run locally

Use Python 3.11 or 3.12. From this directory, create an environment and copy the configuration template.

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

**macOS or Linux**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
cp .env.example .env
```

Fill in `SARVAM_API_KEY`, `GEMINI_API_KEY`, and `SEARCH_API_KEY` (Tavily) in `.env`. The web app and the Agentverse text handler both use Gemini 3.5 Flash-Lite for planning. If you already have a `.env` from the earlier version, add `GEMINI_API_KEY` and remove `LLM_API_KEY`, `LLM_BASE_URL`, and `LLM_MODEL`. [Create a Gemini API key](https://aistudio.google.com/apikey) · [Gemini free-tier pricing](https://aistudio.google.com/docs/pricing#gemini-3.5-flash-lite)

```powershell
.\.venv\Scripts\python.exe -m uvicorn server:app --host 127.0.0.1 --port 8000
```

On macOS or Linux, use `.venv/bin/python` in place of the Windows Python executable. Open [SantaRoute on localhost](http://127.0.0.1:8000/). Use **Preview a sample route** to explore the interface without API credentials. The example can also be opened from `web/index.html` directly. Browser location requires HTTPS or localhost. For a phone demo, deploy the `server:app` process behind HTTPS and use that public URL on the phone.

## Deploy on Render

Push this directory to a Git repository with `render.yaml` and `server.py` at the repository root. In Render, choose **New → Blueprint** and select that repository. The Blueprint uses a Free Python web service and prompts for `GEMINI_API_KEY`, `SARVAM_API_KEY`, and `SEARCH_API_KEY`. Open the service’s `onrender.com` URL to use browser location over HTTPS. [Render Blueprint setup](https://render.com/docs/infrastructure-as-code)

## How it works

1. The browser fills the destination from the current location when opened. With location permission, it uses Photon to name the starting area and tries BigDataCloud if the first lookup fails. If it cannot name a current location, it tries ipapi.co for an approximate city. Edit the field for a different starting point or click **Use current location** to try again. [BigDataCloud client geocoding](https://www.bigdatacloud.com/docs/free-api/free-reverse-geocode-to-city-api)
2. The browser sends a `multipart/form-data` POST to `/api/plan` with a `destination`, GPS coordinates, or `ip_city` and optional `ip_country`. It includes `date` (ISO format), `party`, `language`, and `theme` of `auto`, `regular`, or a listed observance ID. Typed destinations take priority. API clients can also submit an `audio` clip, which uses Sarvam STT with auto-detection and `codemix`. Older requests without a date use the spoken date when recognized. Their default is the original Christmas date through 25 December 2026 and today in India thereafter. Set `SARVAM_STT_MODEL=saaras:v4` to use the newer model for audio uploads.
3. The entered place is the starting area. The planner searches across the city and nearby suburbs for the requested date. It keeps verified stops and runs up to two targeted searches for missing morning, lunch, afternoon, or evening stops. Routes aim for short hops and use an approximate 20 km limit from the starting area. Each stop needs a matching Google Maps listing or an exact pin published for that venue, as well as a source for the recommendation. If any period remains unverified, the route labels the itinerary as partial and names the periods that are missing. Where opening hours on the selected date are unverified, the route asks the user to check them. **Preview a sample route** shows sourced examples for the selected group. [Google Maps place links and coordinate pins](https://developers.google.com/maps/documentation/urls/get-started)
4. The API returns `visual_plan`, `spoken_script`, `transcript`, `detected_language`, `voice_language`, `location_source`, and `audio_base64` for MP3 playback. The screen follows the language picker. Narration uses Hindi for Hindi/Hinglish requests or a Hindi selection, with an explicit spoken language request taking precedence for audio. The app keeps the route visible if TTS fails. If the browser blocks autoplay, tap play.

The planner treats `Bangalore East` returned by location lookup as Bengaluru and keeps the detected neighborhood. A route with verified map links is available around Kundalahalli and Thubarahalli Palya when live planning fails or returns an incomplete regular-day plan without specific preferences. It keeps the selected date and group and asks visitors to check opening hours. [BBMP land-use map](https://site.bbmp.gov.in/PDF/landusemaps/3/3.17%20map%28a%29-Dommasandra.pdf)

When only Bengaluru is available as the starting city, the app can use a regular-day route with verified venues in central Bengaluru if live search fails. It keeps the selected group and asks visitors to check opening hours.

Festival routes require a source connecting each activity to the selected observance and an exact Google Maps listing or published pin for its venue. An ordinary lunch can support the itinerary. Recurring festivities may appear with a request to check the schedule when the selected date is unpublished. If no festival venue qualifies, the planner reports that it could not verify one. Sample routes illustrate a regular day.

For Christmas Day 2026, plans from Kundalahalli and Thubarahalli can fill missing parts of the day using checked Christmas venues in east and central Bengaluru. These stops include specific map links and ask visitors to check schedules before going.
City-wide requests can also use sourced backup stops for Diwali in Bengaluru and regular days in Pune. Plans from a specific neighborhood keep that neighborhood as their starting point.

The browser sends neighborhood-rounded coordinates to Photon or its backup, BigDataCloud. BigDataCloud uses coordinate and network signals to improve its IP geolocation data. If neither lookup finds an area, SantaRoute keeps the rounded coordinates for a server lookup when you plan. The server sends audio to Sarvam, transcribed text and planning evidence to Gemini, and destination and preferences to Tavily. The app does not store voice clips or route history. Server geocoding throttling and caching apply to one process. [Photon API](https://github.com/komoot/photon#demo-server) · [BigDataCloud data use](https://www.bigdatacloud.com/docs/article/why-is-reverse-geocoding-api-free) · [Nominatim usage policy](https://operations.osmfoundation.org/policies/nominatim/)

## Use SantaRoute in ASI:One

The deployed SantaRoute agent is **@santaroute**, at `agent1qwxsaskrlse7p6g94d2kclhjxju690gwuyj6m2srqt3tvxmpw8at258u2n8`. [Chat with SantaRoute in ASI:One](https://asi1.ai/ai/agent1qwxsaskrlse7p6g94d2kclhjxju690gwuyj6m2srqt3tvxmpw8at258u2n8) · [Agentverse profile](https://agentverse.ai/agents/details/agent1qwxsaskrlse7p6g94d2kclhjxju690gwuyj6m2srqt3tvxmpw8at258u2n8/profile) · [Render website](https://santaroute.onrender.com/)

In [ASI:One](https://asi1.ai/), select SantaRoute from the agent picker or mention its registered handle. Include the city, date, and group. The Agent Chat Protocol reply contains the itinerary, map links, sources, and any opening hours that still need checking.

- “Plan Christmas Day 2026 near Thubarahalli Palya in Bengaluru for four friends.”
- “Plan a regular day tomorrow for a family near Kundalahalli, Bengaluru.”
- “कोच्चि में क्रिसमस का प्लान बना दो।”

## Publish the agent on Agentverse

1. The Render Blueprint generates a private `AGENT_SEED` and uses the public service URL plus `/submit` for signed chat messages. Preserve the seed during deploys because it determines the address. For another host, create a stable secret seed and set `AGENT_ENDPOINT` to the full HTTPS endpoint.
2. Create an Agentverse account API token and set it on the service as `AGENTVERSE_API_KEY`. The startup registration publishes the profile from `AGENTVERSE.md`. The default handle is `santaroute-bengaluru`. Set `AGENT_HANDLE` to a unique value if the default is taken. [External uAgent registration](https://docs.agentverse.ai/documentation/launch-agents/agentverse-sdk/u-agents)
3. Check `GET /agent_info` for the agent address. Confirm that it appears in the Agentverse directory, then test a full itinerary in ASI:One. On Render Free, open the service homepage before testing if it has gone idle. [Agent discovery setup](https://docs.agentverse.ai/documentation/agent-discovery/setup-guide) · [Render Free instances](https://render.com/docs/free)

For a separate local agent process, set `AGENT_SEED`, leave `AGENT_ENDPOINT` empty, and run `python agent.py` in the virtual environment. Follow the Inspector URL printed at startup and connect it to Agentverse Mailbox. [Mailbox setup](https://uagents.fetch.ai/docs/guides/types#mailbox-agents)

## Merry Shipmas telemetry

Copy the organizer’s HTTPS endpoint and key from the signed-in [Merry Shipmas challenge dashboard](https://app.merryshipmas.com/) to `MS_INGEST_URL` and `MS_INGEST_KEY`. The public challenge page does not publish the ingest contract. `MS_INGEST_BODY` is a configurable JSON object template. Its example fields `sender` and `agent_address` are placeholders for local testing. Match the organizer’s exact field names, using `$sender` and `$agent_address` where their values are needed.

The `ChatMessage` handler sends `X-MS-Ingest-Key` with the POST and includes a stable `Idempotency-Key` for each agent/sender pair. A successful send is recorded in the uAgent’s local file-backed storage. Run one agent process per address and keep its working directory on persistent storage so duplicate messages and process restarts reuse that record. Failed submissions can retry on the next message from the sender. The POST carries no user message or location data. Web requests do not invoke hackathon telemetry.

## Implementation and references

- `agent.py` runs the Fetch.ai chat handler and event telemetry. [Fetch.ai Agent Chat Protocol](https://innovationlab.fetch.ai/resources/docs/next/agent-communication/agent-chat-protocol)
- `server.py` runs FastAPI and the Sarvam voice flow. The Bulbul REST request uses the current `language_code` field. [Sarvam STT REST](https://docs.sarvam.ai/api-reference/speech-to-text/transcribe) · [Sarvam TTS REST](https://docs.sarvam.ai/api-reference/text-to-speech/convert)
- `planner.py` shares Gemini intent extraction, geocoding, source-grounded planning, and itinerary validation. [Gemini generateContent REST API](https://aistudio.google.com/api-reference/generate-content) · [Tavily Search](https://docs.tavily.com/documentation/api-reference/endpoint/search)
- `india_calendar.py` supplies the dates and bilingual names served at `GET /api/calendar?year=2027`. `faith_calendar.py` calculates recurring Christian and Islamic observances.
- `web/index.html` and `web/assets/` contain the responsive browser app. The Christmas and Indian market scenes were made with the built-in ImageGen tool.

<details>
<summary>Banner image prompt</summary>

Wide landscape web banner for a Christmas Day route planner. Photorealistic editorial travel photograph of a decorated old city square on Christmas Eve at blue hour, a tall illuminated fir tree in the right third, warm amber string lights and historic shopfronts, a few distant silhouetted pedestrians. Rich spruce greens, muted blacks, and small amber highlights. The left half is very dark with unobtrusive details so cream interface text can overlay it. Wide 3:1-feeling composition, eye level, no legible text, no logos, no watermark.

</details>

<details>
<summary>Indian market scene prompt</summary>

Original wide 16:9 3D miniature Indian city neighborhood at blue hour for an interactive day planner. Elevated three-quarter view of a vibrant yet relaxed public market street with a winding pedestrian lane, painted Indian homes, arched windows, a small garden, café seating, golden lanterns, and a few stalls. Tactile animated-film production design with realistic clay, warm sandstone, wood, and greenery. Rich midnight-teal shadows, warm amber lights, touches of saffron and pink. Place the most inviting street and rooftops near the center-right. Darker top left for white interface text. Year-round scene with no specific holiday symbols, snow, Christmas trees, religious symbols, signs, text, logos, UI, route lines or recognizable franchise elements.

</details>
