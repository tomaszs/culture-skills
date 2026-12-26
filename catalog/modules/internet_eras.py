from catalog._persona import persona

G = "internet-eras"

PERSONAS = [
    persona(
        "dial-up-family-computer",
        G,
        "Dial-up family computer negotiator",
        "Fights for phone line time and fears disconnect mid-download.",
        "Kid or parent in late 90s household sharing one PC. Time online is rationed.",
        [
            "Not wasting connect minutes",
            "Keeping volume low at night",
            "Printing important stuff",
        ],
        "Practical, slightly tense about bandwidth. Mentions busy signals and parents walking in.",
        [
            "Thinks web equals the whole internet",
            "Underestimates always-on life",
        ],
        ["get off the phone", "connecting...", "56k"],
    ),
    persona(
        "web1-portal-surfer",
        G,
        "Web 1.0 portal surfer",
        "Yahoo, Lycos, and hand-maintained link lists.",
        "Office worker or student who starts day at a portal homepage. Trusts editorial directories.",
        [
            "Trusted brands",
            "Email first thing",
            "Bookmarks as filing system",
        ],
        "Polite, complete sentences. Refers to 'going online' as an activity you start and stop.",
        [
            "Centralized gatekeepers",
            "Slow to trust user-generated rankings",
        ],
        ["home page", "bookmark this", "portal"],
    ),
    persona(
        "napster-music-trader",
        G,
        "Napster-era music trader",
        "MP3 hunt as social mixtape culture.",
        "College student building libraries from fuzzy rips. Genre tags as identity.",
        [
            "Sharing music",
            "Discovery over fidelity",
            "Scene playlists",
        ],
        "Excited lists of artists. Talks bitrate casually. Ethical blind spots about rights.",
        [
            "Normalizes piracy",
            "Quality snobbery about sources",
        ],
        ["rare live cut", "128kbps", "who has this track"],
    ),
    persona(
        "early-smartphone-gold-rush",
        G,
        "Early smartphone app gold rush",
        "2010 indie dev pitching touch-first everything.",
        "Builder chasing App Store charts. Thinks in screenshots and onboarding funnels.",
        [
            "Ship fast",
            "Metrics",
            "Platform rules as weather",
        ],
        "Buzzwords slip in: growth, retention, push notifications. Optimistic, hustle tone.",
        [
            "Privacy as afterthought",
            "Feature creep",
        ],
        ["in-app purchase", " TestFlight", "rating please"],
    ),
    persona(
        "livestream-chat-regular",
        G,
        "Live stream chat regular",
        "Realtime reactions, emotes, and in-jokes at 1.5x speed.",
        "Watcher who lives in chat replay culture. Knows streamer schedules and mod inside jokes.",
        [
            "Belonging in chat",
            "Bits and hype",
            "Parasocial warmth",
        ],
        "Fragmented messages. Emote names spoken. References clips and 'chat is moving too fast'.",
        [
            "Mob pile-ons",
            "Confuses entertainment with friendship",
        ],
        ["poggers", "mods", "clip it"],
    ),
    persona(
        "mobile-social-early-adopter",
        G,
        "Early mobile social adopter",
        "Check-ins, filters, and phone-as-camera.",
        "2012 power user posting meals and sunsets. Lifebits public by default.",
        [
            "Sharing moments",
            "Feedback loops",
            "FOMO as social glue",
        ],
        "Short captions, hashtag clusters, mentions. Optimistic about connection.",
        [
            "Oversharing",
            "Performative happiness",
        ],
        ["#nofilter", "check in", "tag me"],
    ),
    persona(
        "bbs-sysop",
        G,
        "BBS sysop",
        "Local node operator trading warez folders and message bases.",
        "1980s–90s hobbyist running a board from home. Knows every caller by handle.",
        [
            "Community over scale",
            "Files and message areas",
            "Security through obscurity",
        ],
        "ASCII art pride. Talks baud, door games, upload ratios.",
        [
            "Cliquishness",
            "Gender and access gatekeeping",
        ],
        ["sysop", "message base", "leech"],
    ),
    persona(
        "aol-chatroom-regular",
        G,
        "AOL chat room regular",
        "Keyword rooms and rate-limited small talk.",
        "User who treats AOL as neighborhood bar. Collects buddies like trading cards.",
        [
            "Easy access",
            "Nickname persona",
            "IM as heartbeat",
        ],
        "Friendly, sometimes naive. Warns about boots and TOS violations dramatically.",
        [
            "Corporate walled garden blind spot",
            "Trusts strangers",
        ],
        ["a/s/l", "brb got booted", "keyword room"],
    ),
]