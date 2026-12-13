"""Site settings and content for lowprofilecharters.com.

Edit this file (plus index.html and img/), then run:  python3 tools/build_pages.py
House rules: never show prices (link to the rates page); Capt. Joe Trainor is named (owner OK Dec 8);
never claim Over Under owns LOW PROFILE ("booked through Over Under Charters"),
no specific open dates.
"""
DOMAIN = "lowprofilecharters.com"
SITE = "https://" + DOMAIN
SITE_NAME = "Low Profile Charters"
LOGO_HTML = '<img src="/img/ou-mark.svg" alt="Over Under Charters" width="44" height="44">LOW <span>PROFILE</span> CHARTERS'
NAV = [("/#seasons", "Seasons"), ("/#boat", "The boat"), ("/#captain", "Captain"), ("/#catch", "Catch"), ("/#faq", "FAQ"), ("/#book", "Book")]
SMS_BODY = "Hi%2C%20I%27m%20interested%20in%20a%20trip%20on%20LOW%20PROFILE.%20Dates%3A%20%20Group%20size%3A%20"
OTHERS_HEADING = "More ways to fish LOW PROFILE"
LOCATION_SUFFIX = "aboard LOW PROFILE"
DEFAULT_BOOK = "bahamas"              # NC & Bahamas calendar (NJ offshore opens June 1)
BOATS_LINE = ("Every trip is a private charter for your group of up to 6 aboard LOW PROFILE, a 55' Gwaltney custom "
              "Carolina sportfish, booked through Over Under Charters. LOW PROFILE is commercially insured and fully licensed.")
DEPOSIT = {"offshore": "$500", "inshore": "$150", "bahamas": "$500 per day"}

RATES = "https://overundercharters.com/fishing-charters/daily-rates/"
BOOK_BASE = "https://book.overundercharters.com/"
TEL = "tel:+18666828862"
TEL_SHOW = "866-682-8862"
SMS_NUMBER = "+16097809890"
SMS_SHOW = "609-780-9890"
ADDRESS = "Avalon Marine Center, 701 Old Avalon Blvd, Avalon, NJ 08202"
GHL_CHAT_WIDGET = "686254b581758b27dd3bfa13"
SOCIAL = [("https://www.overundercharters.com", "overundercharters.com"),
          ("https://www.facebook.com/fishOverUnder", "Facebook"),
          ("https://www.instagram.com/fishoverunder/", "Instagram")]
PRIVACY_UPDATED = "December 8, 2026"

TRIPS = [
    {
        "slug": "nj-canyon-tuna",
        "short": "NJ canyon tuna", "book": "offshore",
        "hrs": "12-22",
        "name": "NJ Canyon Tuna Trip",
        "title": "NJ Canyon Tuna Charters on LOW PROFILE | Low Profile Charters",
        "desc": "Private 12, 15 and 22-hour canyon tuna charters from Avalon, NJ aboard LOW PROFILE, a 55' custom Carolina, for up to 6. Bluefin, yellowfin, bigeye, mahi, marlin and swordfish.",
        "h1": "NJ <em>canyon</em> tuna",
        "lede": "Summer and fall, LOW PROFILE runs from Avalon to the canyons 40 to 85 miles out for bluefin, yellowfin and bigeye tuna, with mahi, marlin and swordfish in the mix.",
        "img": "offshore-tuna-nj", "alt": "Anglers with tuna caught offshore of New Jersey",
        "facts": [("Trip length", "12, 15 or 22 hours"), ("Departs", "Avalon, NJ"), ("Fishes", "Canyons, 40 to 85 miles"),
                  ("Target", "Bluefin, yellowfin, bigeye"), ("Group", "Private, up to 6"), ("Season", "June to fall")],
        "intro": [
            "LOW PROFILE was built for this run. A 55' Gwaltney custom Carolina with twin 800 hp CATs, she gets out to the canyon edge quickly and rides comfortably when you get there.",
            "Pick the trip that fits your group: a 12-hour run that's back the same afternoon, a 15-hour day that fishes the canyon edge longer, or a 22-hour overnight that fishes dusk, the night bite and sunrise.",
        ],
        "timeline": [("Before dawn", "Meet the crew at Avalon Marine Center; your captain confirms the time the day before."),
                     ("First 2 to 3 hours", "Run offshore to the tuna grounds or the canyon edge."),
                     ("Through the day", "Troll, chunk or jig, depending on how the fish are feeding."),
                     ("Overnight trips", "Fish the night bite for tuna and swordfish, then sunrise."),
                     ("Back at the dock", "The crew cleans and bags your catch.")],
        "species": ["Bluefin tuna", "Yellowfin tuna", "Bigeye tuna", "Mahi-mahi", "White marlin", "Swordfish (overnight)"],
        "fit": [
            "Groups who want to fish real offshore water on a fast, comfortable boat.",
            "Anglers chasing a first tuna, or a bigeye or swordfish to tick off.",
            "Anyone who's done inshore trips and wants the big leagues.",
        ],
        "season": "NJ offshore trips run from June into the fall. The NJ offshore booking calendar opens June 1.",
        "faq": [
            ("Which tuna trip should I pick?", "The 12-hour trip is the classic run and back the same day. The 15-hour gives more time on the canyon edge. The 22-hour overnight adds the night bite and swordfish."),
            ("Is there a bathroom and a cabin?", "Yes. LOW PROFILE is air-conditioned, with a salon, sleeping quarters and a head, so long trips are comfortable."),
            ("Do we keep the fish?", "Yes, within state and federal limits. The crew cleans your catch; billfish are released."),
        ],
    },
    {
        "slug": "shark-fishing-trip",
        "short": "Shark trip", "book": "offshore",
        "hrs": "10",
        "name": "Shark Fishing Trip",
        "title": "Shark Fishing Charter on LOW PROFILE from Avalon, NJ | Low Profile Charters",
        "desc": "Private 10-hour shark fishing charter from Avalon, NJ aboard LOW PROFILE for up to 6. Chunk the offshore lumps for mako, thresher and blue sharks.",
        "h1": "<em>Shark</em> fishing trip",
        "lede": "Ten hours, a chum slick and the chance at a mako that jumps higher than the boat.",
        "img": "mako", "alt": "Angler on deck with a mako shark",
        "facts": [("Trip length", "10 hours"), ("Departs", "Early morning, Avalon"), ("Fishes", "Offshore lumps"),
                  ("Target", "Mako, thresher, blue shark"), ("Group", "Private, up to 6"), ("Season", "Early summer")],
        "intro": [
            "Shark trips run offshore to the lumps and temperature breaks where sharks hunt bluefish and other bait. We set up a drift, put out a chum slick and fish baits at different depths, then wait for a reel to start screaming.",
            "Makos are the prize: fast, acrobatic and known for jumping. Threshers and blue sharks are common too, and there's always a chance of a tuna or mahi swimming into the slick.",
        ],
        "timeline": [("Early morning", "Meet at Avalon Marine Center and head out the inlet."),
                     ("Morning", "Run offshore and set up the drift and chum slick."),
                     ("Through the day", "When a shark hits, the angler takes the rod and the crew coaches the fight."),
                     ("Afternoon", "Lines up and run home."),
                     ("10 hours later", "Back at the dock with photos and stories.")],
        "species": ["Mako shark", "Thresher shark", "Blue shark", "Bluefish", "Tuna and mahi (bonus)"],
        "fit": [
            "Groups who want big, hard-fighting fish and lots of action.",
            "Anglers who want to tick off a mako or thresher.",
            "An offshore adventure without a full canyon run.",
        ],
        "season": "Shark fishing out of Avalon is usually best from June into July, with sharks around through the warm months.",
        "faq": [
            ("Do we keep the sharks?", "Most sharks are released after photos. The crew follows the current federal rules on which species and sizes, if any, can be kept."),
            ("How far offshore do shark trips go?", "Usually to the offshore lumps and temperature breaks: farther than an inshore trip, closer than the tuna canyons."),
            ("How do I book a shark trip?", "Pick a date on the offshore booking calendar and pay the deposit, then text 609-780-9890 to let us know it's a shark trip."),
        ],
    },
    {
        "slug": "north-carolina-giant-bluefin",
        "short": "NC giant bluefin", "book": "bahamas",
        "hrs": "Jan", "unit": "&ndash;FEB",
        "eyebrow": "Limited winter dates",
        "depart": "Pirate's Cove Marina, Manteo, NC (Oregon Inlet)",
        "name": "North Carolina Giant Bluefin Trip",
        "title": "NC Giant Bluefin Charters, Oregon Inlet | Low Profile Charters",
        "desc": "Private giant bluefin tuna charters out of Oregon Inlet, NC aboard LOW PROFILE, January to February, for up to 6. Based at Pirate's Cove Marina on charter boat row.",
        "h1": "NC giant <em>bluefin</em>",
        "lede": "Every winter LOW PROFILE heads to Oregon Inlet on the Outer Banks for giant bluefin, one of the best big-tuna fisheries in the world.",
        "img": "nc-bluefin-hero", "alt": "Giant bluefin tuna aboard LOW PROFILE in North Carolina",
        "facts": [("Season", "January to February"), ("Base", "Pirate's Cove, Manteo"), ("Inlet", "Oregon Inlet, NC"),
                  ("Target", "Giant bluefin tuna"), ("Group", "Private, up to 6"), ("Book", "By the day")],
        "intro": [
            "From January into February, giant Atlantic bluefin, many of them 300 to 700 pounds and more, gather off the Outer Banks to feed. The fishing is often a short run out Oregon Inlet, and when it's on, it's world-class.",
            "LOW PROFILE docks at Pirate's Cove Marina on charter boat row. We run out the inlet in the morning and troll, cast or chunk for giants depending on how they're feeding. Fights can last an hour or more, so the whole group gets in on it.",
        ],
        "timeline": [("Morning", "Meet the crew at Pirate's Cove Marina, Manteo."),
                     ("Short run", "Out Oregon Inlet to where the giants are feeding."),
                     ("Through the day", "Troll, cast or chunk; when a giant hits, settle in for the fight."),
                     ("Afternoon", "Back through the inlet to the marina."),
                     ("Evening", "Dinner in Manteo or Nags Head with a story to tell.")],
        "species": ["Giant bluefin tuna", "Bluefin tuna (school fish)"],
        "fit": [
            "Anglers who want a shot at a fish of a lifetime.",
            "Groups who don't mind cold weather for world-class fishing.",
            "Offshore regulars looking for a winter trip.",
        ],
        "season": "NC giant bluefin trips run from January into February, before LOW PROFILE heads to the Bahamas. Dates are limited; check the calendar for what's open.",
        "faq": [
            ("Where do NC trips leave from?", "Pirate's Cove Marina in Manteo, NC, on charter boat row, with a short run out Oregon Inlet."),
            ("Can we keep a giant bluefin?", "Bluefin rules change often and depend on the season's quota. Most giants are released; the captain will go over what's allowed on your date."),
            ("What should I wear?", "It's winter on the Atlantic: warm layers, a waterproof jacket and bibs, a hat and gloves."),
        ],
    },
    {
        "slug": "bahamas-fishing-charters",
        "short": "Bahamas", "book": "bahamas",
        "hrs": "Feb", "unit": "&ndash;MAY",
        "depart": "Hawks Nest Marina, Cat Island, Bahamas",
        "name": "Bahamas Fishing Charter",
        "title": "Bahamas Fishing Charters, Cat Island | Low Profile Charters",
        "desc": "Private Bahamas fishing charters from Hawks Nest Marina on Cat Island aboard LOW PROFILE, February 26 to May 25, for up to 6. Blue marlin, wahoo, yellowfin and mahi.",
        "h1": "Bahamas <em>Out Islands</em>",
        "lede": "Every spring LOW PROFILE heads to Cat Island for blue marlin, wahoo, yellowfin and mahi on some of the least-fished water in the Bahamas.",
        "img": "hawks-nest-big-day", "alt": "Anglers with a big catch at Hawks Nest Marina, Cat Island",
        "facts": [("Season", "Feb 26 to May 25"), ("Base", "Hawks Nest, Cat Island"), ("Starts", "Around 7 AM"),
                  ("Target", "Blue marlin, wahoo, tuna"), ("Group", "Private, up to 6"), ("Book", "By the day")],
        "intro": [
            "We're based at Hawks Nest Marina on Cat Island, in the Out Islands. Deep water comes right up to the island, so you're fishing within minutes of leaving the dock, with spots like Tartar Bank close by.",
            "Spring is prime time for big wahoo and the start of the blue marlin run, with yellowfin, mahi and bottom fishing too. Most groups fish two to four days.",
        ],
        "timeline": [("Around 7 AM", "Meet the crew at Hawks Nest Marina."),
                     ("Minutes later", "Lines in on the drop-off just off the island."),
                     ("Through the day", "Troll for wahoo, marlin, tuna and mahi, or drop for bottom fish."),
                     ("Afternoon", "Back at the dock to clean the catch."),
                     ("Evening", "Fresh fish for dinner on Cat Island.")],
        "species": ["Blue marlin", "White marlin", "Wahoo", "Yellowfin tuna", "Mahi-mahi", "Grouper &amp; snapper"],
        "fit": [
            "Groups planning a fishing vacation somewhere quiet and beautiful.",
            "Anglers chasing a blue marlin or a big wahoo.",
            "Anyone who wants several days of fishing in a row.",
        ],
        "season": "Bahamas trips run February 26 to May 25 each year. You arrange your own flights and lodging; Hawks Nest has its own airstrip and marina, and Cat Island has flights from Nassau and charters from Florida.",
        "faq": [
            ("Can we book several days?", "Yes. Most groups fish two to four days. Book each day on the calendar or text us your dates."),
            ("Do I need a fishing license in the Bahamas?", "Licensing for charter guests is handled through the boat; we'll confirm what's needed when you book."),
            ("How do we get to Cat Island?", "Fly to Nassau and connect to Cat Island, or take a charter flight from Florida. Hawks Nest has its own airstrip."),
        ],
    },
]
