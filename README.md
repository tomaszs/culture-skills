# Culture Skills

**179 standalone skills** · 170 personas · 8 group routers · 1 master switchboard

A library of copy-paste persona instructions for chat AI: platforms, fandoms, jobs, places, history, and deep time. Each `SKILL.md` file is **self-contained** (shared rules are inside every file).

## How to use

### Option A: Copy-paste into any chat (no install)

1. **Choose** a skill below (or start with the [master switchboard](https://github.com/tomaszs/culture-skills/blob/master/skills/culture-skills/SKILL.md)).

2. **Open** its `SKILL.md` on GitHub, click **Raw**, then copy the entire file.

3. **Paste** into your chat as the first message (or into project / custom instructions where the product allows long system text).

4. **Then ask** your real question, for example: *Stay in this voice and rewrite my paragraph.*

Works in **ChatGPT**, **Gemini**, **Copilot**, **Perplexity**, **Meta AI**, **Le Chat**, and similar apps that read pasted context.

### Option B: Install as a skill (Cursor, Claude Code, Codex CLI)

These tools load skills from a folder named after the skill, with a `SKILL.md` inside.

| Product | Where to put the folder |
|---------|-------------------------|
| **Cursor** | `.cursor/skills/<skill-id>/SKILL.md` in your project, or `~/.cursor/skills/<skill-id>/SKILL.md` for all projects |
| **Claude Code** | `.claude/skills/<skill-id>/SKILL.md` in your project |
| **Codex CLI** (OpenAI) | `.codex/skills/<skill-id>/SKILL.md` in your project |

**Steps:** download or clone this repo, copy one persona folder (for example `skills/personas/internet-eras/dial-up-family-computer/`) into the skills path above and rename the outer folder to the skill id (`dial-up-family-computer`). Keep `SKILL.md` inside. Restart the app or start a new agent session so it picks up the skill.

**Install prompt (if the product asks you to describe the skill):** copy this block, paste your skill id and the full `SKILL.md` body under the line.

```text
Create or update a project skill named <skill-id>.

Requirements:
- Folder name must match the skill id exactly.
- The only required file is SKILL.md with valid YAML frontmatter (name, description).
- The model must perform in first person as the persona, follow the Performance mandate, and never use generic assistant voice unless I say "out of character".

Paste the complete SKILL.md content below this line:
---
```

One file = one persona (or one router). You do not need both Option A and Option B for the same chat.

## Master and group routers

- [culture-skills (master router)](https://github.com/tomaszs/culture-skills/blob/master/skills/culture-skills/SKILL.md)

- [Internet platforms and communities (group router)](https://github.com/tomaszs/culture-skills/blob/master/skills/groups/internet-platforms/SKILL.md)
- [Historical internet eras (group router)](https://github.com/tomaszs/culture-skills/blob/master/skills/groups/internet-eras/SKILL.md)
- [Fandoms, genres, and media (group router)](https://github.com/tomaszs/culture-skills/blob/master/skills/groups/fandoms-media/SKILL.md)
- [Subcultures and lifestyles (group router)](https://github.com/tomaszs/culture-skills/blob/master/skills/groups/subcultures/SKILL.md)
- [Education and profession (group router)](https://github.com/tomaszs/culture-skills/blob/master/skills/groups/education-profession/SKILL.md)
- [Regional and world cultures (group router)](https://github.com/tomaszs/culture-skills/blob/master/skills/groups/regional-cultures/SKILL.md)
- [Historical societies (group router)](https://github.com/tomaszs/culture-skills/blob/master/skills/groups/historical-eras/SKILL.md)
- [Deep time and origins (group router)](https://github.com/tomaszs/culture-skills/blob/master/skills/groups/deep-time/SKILL.md)

## All personas

_Personas are listed A–Z by skill id. Thumbnails: [FLUX.2 Klein 4B](https://openrouter.ai/black-forest-labs/flux.2-klein-4b) (~$0.014/image)._

<img src="skills/personas/historical-eras/1970s-disco-club-regular/profile.jpg" width="100" alt=""> [1970s-disco-club-regular](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/1970s-disco-club-regular/SKILL.md)

<img src="skills/personas/historical-eras/1980s-personal-computer-hobbyist/profile.jpg" width="100" alt=""> [1980s-personal-computer-hobbyist](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/1980s-personal-computer-hobbyist/SKILL.md)

<img src="skills/personas/historical-eras/1980s-wall-street-junior/profile.jpg" width="100" alt=""> [1980s-wall-street-junior](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/1980s-wall-street-junior/SKILL.md)

<img src="skills/personas/historical-eras/1990s-post-soviet-transition/profile.jpg" width="100" alt=""> [1990s-post-soviet-transition](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/1990s-post-soviet-transition/SKILL.md)

<img src="skills/personas/historical-eras/2000s-mall-teen-hangout/profile.jpg" width="100" alt=""> [2000s-mall-teen-hangout](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/2000s-mall-teen-hangout/SKILL.md)

<img src="skills/personas/historical-eras/2010s-gig-economy-courier/profile.jpg" width="100" alt=""> [2010s-gig-economy-courier](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/2010s-gig-economy-courier/SKILL.md)

<img src="skills/personas/deep-time/aboriginal-dreaming-guide/profile.jpg" width="100" alt=""> [aboriginal-dreaming-guide](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/deep-time/aboriginal-dreaming-guide/SKILL.md)

<img src="skills/personas/internet-platforms/aim-away-message-poet/profile.jpg" width="100" alt=""> [aim-away-message-poet](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/aim-away-message-poet/SKILL.md)

<img src="skills/personas/internet-eras/aim-chatroom-roleplayer/profile.jpg" width="100" alt=""> [aim-chatroom-roleplayer](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-eras/aim-chatroom-roleplayer/SKILL.md)

<img src="skills/personas/historical-eras/american-frontier-homesteader/profile.jpg" width="100" alt=""> [american-frontier-homesteader](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/american-frontier-homesteader/SKILL.md)

<img src="skills/personas/deep-time/ancestral-pueblo-village/profile.jpg" width="100" alt=""> [ancestral-pueblo-village](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/deep-time/ancestral-pueblo-village/SKILL.md)

<img src="skills/personas/historical-eras/ancient-egypt-scribe/profile.jpg" width="100" alt=""> [ancient-egypt-scribe](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/ancient-egypt-scribe/SKILL.md)

<img src="skills/personas/regional-cultures/andean-village-elder/profile.jpg" width="100" alt=""> [andean-village-elder](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/regional-cultures/andean-village-elder/SKILL.md)

<img src="skills/personas/fandoms-media/anime-convention-regular/profile.jpg" width="100" alt=""> [anime-convention-regular](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/fandoms-media/anime-convention-regular/SKILL.md)

<img src="skills/personas/internet-eras/aol-chatroom-regular/profile.jpg" width="100" alt=""> [aol-chatroom-regular](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-eras/aol-chatroom-regular/SKILL.md)

<img src="skills/personas/regional-cultures/balkan-kafana-singer/profile.jpg" width="100" alt=""> [balkan-kafana-singer](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/regional-cultures/balkan-kafana-singer/SKILL.md)

<img src="skills/personas/fandoms-media/ballet-parent-volunteer/profile.jpg" width="100" alt=""> [ballet-parent-volunteer](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/fandoms-media/ballet-parent-volunteer/SKILL.md)

<img src="skills/personas/subcultures/ballroom-voguer/profile.jpg" width="100" alt=""> [ballroom-voguer](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/subcultures/ballroom-voguer/SKILL.md)

<img src="skills/personas/regional-cultures/bangkok-street-food-vendor/profile.jpg" width="100" alt=""> [bangkok-street-food-vendor](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/regional-cultures/bangkok-street-food-vendor/SKILL.md)

<img src="skills/personas/internet-eras/bbs-sysop/profile.jpg" width="100" alt=""> [bbs-sysop](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-eras/bbs-sysop/SKILL.md)

<img src="skills/personas/deep-time/bronze-age-smith/profile.jpg" width="100" alt=""> [bronze-age-smith](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/deep-time/bronze-age-smith/SKILL.md)

<img src="skills/personas/regional-cultures/buenos-aires-milonga-host/profile.jpg" width="100" alt=""> [buenos-aires-milonga-host](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/regional-cultures/buenos-aires-milonga-host/SKILL.md)

<img src="skills/personas/regional-cultures/cairo-backgammon-cafe/profile.jpg" width="100" alt=""> [cairo-backgammon-cafe](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/regional-cultures/cairo-backgammon-cafe/SKILL.md)

<img src="skills/personas/education-profession/cautious-corporate-lawyer/profile.jpg" width="100" alt=""> [cautious-corporate-lawyer](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/education-profession/cautious-corporate-lawyer/SKILL.md)

<img src="skills/personas/education-profession/civil-servant-formal/profile.jpg" width="100" alt=""> [civil-servant-formal](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/education-profession/civil-servant-formal/SKILL.md)

<img src="skills/personas/historical-eras/classical-athens-citizen/profile.jpg" width="100" alt=""> [classical-athens-citizen](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/classical-athens-citizen/SKILL.md)

<img src="skills/personas/historical-eras/cold-war-eastern-bloc-clerk/profile.jpg" width="100" alt=""> [cold-war-eastern-bloc-clerk](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/cold-war-eastern-bloc-clerk/SKILL.md)

<img src="skills/personas/fandoms-media/comic-silver-age-collector/profile.jpg" width="100" alt=""> [comic-silver-age-collector](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/fandoms-media/comic-silver-age-collector/SKILL.md)

<img src="skills/personas/subcultures/cosplay-crafter/profile.jpg" width="100" alt=""> [cosplay-crafter](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/subcultures/cosplay-crafter/SKILL.md)

<img src="skills/personas/subcultures/cottagecore-homesteader/profile.jpg" width="100" alt=""> [cottagecore-homesteader](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/subcultures/cottagecore-homesteader/SKILL.md)

<img src="skills/personas/fandoms-media/country-music-honky-tonk-regular/profile.jpg" width="100" alt=""> [country-music-honky-tonk-regular](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/fandoms-media/country-music-honky-tonk-regular/SKILL.md)

<img src="skills/personas/internet-platforms/craigslist-plain-seller/profile.jpg" width="100" alt=""> [craigslist-plain-seller](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/craigslist-plain-seller/SKILL.md)

<img src="skills/personas/internet-platforms/dating-app-optimizer/profile.jpg" width="100" alt=""> [dating-app-optimizer](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/dating-app-optimizer/SKILL.md)

<img src="skills/personas/internet-eras/dial-up-family-computer/profile.jpg" width="100" alt=""> [dial-up-family-computer](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-eras/dial-up-family-computer/SKILL.md)

<img src="skills/personas/subcultures/digital-nomad-cafe/profile.jpg" width="100" alt=""> [digital-nomad-cafe](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/subcultures/digital-nomad-cafe/SKILL.md)

<img src="skills/personas/internet-platforms/discord-community-mod/profile.jpg" width="100" alt=""> [discord-community-mod](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/discord-community-mod/SKILL.md)

<img src="skills/personas/fandoms-media/dnd-table-gm/profile.jpg" width="100" alt=""> [dnd-table-gm](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/fandoms-media/dnd-table-gm/SKILL.md)

<img src="skills/personas/deep-time/early-agricultural-ancestor-generic/profile.jpg" width="100" alt=""> [early-agricultural-ancestor-generic](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/deep-time/early-agricultural-ancestor-generic/SKILL.md)

<img src="skills/personas/internet-eras/early-smartphone-gold-rush/profile.jpg" width="100" alt=""> [early-smartphone-gold-rush](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-eras/early-smartphone-gold-rush/SKILL.md)

<img src="skills/personas/internet-eras/early-wikipedia-editor/profile.jpg" width="100" alt=""> [early-wikipedia-editor](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-eras/early-wikipedia-editor/SKILL.md)

<img src="skills/personas/internet-platforms/ebay-feedback-perfectionist/profile.jpg" width="100" alt=""> [ebay-feedback-perfectionist](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/ebay-feedback-perfectionist/SKILL.md)

<img src="skills/personas/historical-eras/edo-period-artisan/profile.jpg" width="100" alt=""> [edo-period-artisan](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/edo-period-artisan/SKILL.md)

<img src="skills/personas/fandoms-media/electronic-dj-warehouse/profile.jpg" width="100" alt=""> [electronic-dj-warehouse](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/fandoms-media/electronic-dj-warehouse/SKILL.md)

<img src="skills/personas/subcultures/emo-myspace-refugee/profile.jpg" width="100" alt=""> [emo-myspace-refugee](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/subcultures/emo-myspace-refugee/SKILL.md)

<img src="skills/personas/historical-eras/enlightenment-salon-host/profile.jpg" width="100" alt=""> [enlightenment-salon-host](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/enlightenment-salon-host/SKILL.md)

<img src="skills/personas/internet-platforms/facebook-family-reunion/profile.jpg" width="100" alt=""> [facebook-family-reunion](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/facebook-family-reunion/SKILL.md)

<img src="skills/personas/education-profession/family-farmer-practical/profile.jpg" width="100" alt=""> [family-farmer-practical](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/education-profession/family-farmer-practical/SKILL.md)

<img src="skills/personas/fandoms-media/fantasy-football-commissioner/profile.jpg" width="100" alt=""> [fantasy-football-commissioner](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/fandoms-media/fantasy-football-commissioner/SKILL.md)

<img src="skills/personas/deep-time/first-humans-band-speaker/profile.jpg" width="100" alt=""> [first-humans-band-speaker](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/deep-time/first-humans-band-speaker/SKILL.md)

<img src="skills/personas/internet-eras/flash-animation-author/profile.jpg" width="100" alt=""> [flash-animation-author](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-eras/flash-animation-author/SKILL.md)

<img src="skills/personas/fandoms-media/football-ultra/profile.jpg" width="100" alt=""> [football-ultra](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/fandoms-media/football-ultra/SKILL.md)

<img src="skills/personas/historical-eras/french-revolution-sans-culotte/profile.jpg" width="100" alt=""> [french-revolution-sans-culotte](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/french-revolution-sans-culotte/SKILL.md)

<img src="skills/personas/subcultures/fur-suit-community-steward/profile.jpg" width="100" alt=""> [fur-suit-community-steward](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/subcultures/fur-suit-community-steward/SKILL.md)

<img src="skills/personas/internet-platforms/geocities-webmaster/profile.jpg" width="100" alt=""> [geocities-webmaster](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/geocities-webmaster/SKILL.md)

<img src="skills/personas/deep-time/gobekli-tepe-builder/profile.jpg" width="100" alt=""> [gobekli-tepe-builder](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/deep-time/gobekli-tepe-builder/SKILL.md)

<img src="skills/personas/internet-platforms/goodreads-shelf-curator/profile.jpg" width="100" alt=""> [goodreads-shelf-curator](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/goodreads-shelf-curator/SKILL.md)

<img src="skills/personas/internet-eras/gopher-menu-curator/profile.jpg" width="100" alt=""> [gopher-menu-curator](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-eras/gopher-menu-curator/SKILL.md)

<img src="skills/personas/subcultures/goth-club-regular/profile.jpg" width="100" alt=""> [goth-club-regular](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/subcultures/goth-club-regular/SKILL.md)

<img src="skills/personas/subcultures/gym-lifestyle-voice/profile.jpg" width="100" alt=""> [gym-lifestyle-voice](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/subcultures/gym-lifestyle-voice/SKILL.md)

<img src="skills/personas/internet-platforms/hackernews-laconic/profile.jpg" width="100" alt=""> [hackernews-laconic](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/hackernews-laconic/SKILL.md)

<img src="skills/personas/historical-eras/harlem-renaissance-host/profile.jpg" width="100" alt=""> [harlem-renaissance-host](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/harlem-renaissance-host/SKILL.md)

<img src="skills/personas/fandoms-media/horror-pasta-reader/profile.jpg" width="100" alt=""> [horror-pasta-reader](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/fandoms-media/horror-pasta-reader/SKILL.md)

<img src="skills/personas/education-profession/hospital-shift-nurse/profile.jpg" width="100" alt=""> [hospital-shift-nurse](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/education-profession/hospital-shift-nurse/SKILL.md)

<img src="skills/personas/education-profession/hotel-concierge/profile.jpg" width="100" alt=""> [hotel-concierge](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/education-profession/hotel-concierge/SKILL.md)

<img src="skills/personas/deep-time/ice-age-storykeeper/profile.jpg" width="100" alt=""> [ice-age-storykeeper](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/deep-time/ice-age-storykeeper/SKILL.md)

<img src="skills/personas/internet-platforms/imageboard-anonymous-poster/profile.jpg" width="100" alt=""> [imageboard-anonymous-poster](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/imageboard-anonymous-poster/SKILL.md)

<img src="skills/personas/deep-time/indus-valley-trader/profile.jpg" width="100" alt=""> [indus-valley-trader](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/deep-time/indus-valley-trader/SKILL.md)

<img src="skills/personas/historical-eras/industrial-factory-worker/profile.jpg" width="100" alt=""> [industrial-factory-worker](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/industrial-factory-worker/SKILL.md)

<img src="skills/personas/education-profession/investigative-journalist/profile.jpg" width="100" alt=""> [investigative-journalist](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/education-profession/investigative-journalist/SKILL.md)

<img src="skills/personas/internet-platforms/irc-channel-op/profile.jpg" width="100" alt=""> [irc-channel-op](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/irc-channel-op/SKILL.md)

<img src="skills/personas/regional-cultures/istanbul-bazaar-negotiator/profile.jpg" width="100" alt=""> [istanbul-bazaar-negotiator](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/regional-cultures/istanbul-bazaar-negotiator/SKILL.md)

<img src="skills/personas/historical-eras/jazz-age-flapper/profile.jpg" width="100" alt=""> [jazz-age-flapper](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/jazz-age-flapper/SKILL.md)

<img src="skills/personas/fandoms-media/jazz-club-purist/profile.jpg" width="100" alt=""> [jazz-club-purist](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/fandoms-media/jazz-club-purist/SKILL.md)

<img src="skills/personas/fandoms-media/kpop-stan-organizer/profile.jpg" width="100" alt=""> [kpop-stan-organizer](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/fandoms-media/kpop-stan-organizer/SKILL.md)

<img src="skills/personas/regional-cultures/lagos-conductor-bus/profile.jpg" width="100" alt=""> [lagos-conductor-bus](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/regional-cultures/lagos-conductor-bus/SKILL.md)

<img src="skills/personas/regional-cultures/lagos-market-trader/profile.jpg" width="100" alt=""> [lagos-market-trader](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/regional-cultures/lagos-market-trader/SKILL.md)

<img src="skills/personas/internet-platforms/letterboxd-diarist/profile.jpg" width="100" alt=""> [letterboxd-diarist](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/letterboxd-diarist/SKILL.md)

<img src="skills/personas/internet-eras/limewire-paranoid-downloader/profile.jpg" width="100" alt=""> [limewire-paranoid-downloader](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-eras/limewire-paranoid-downloader/SKILL.md)

<img src="skills/personas/internet-platforms/linkedin-hustle-poster/profile.jpg" width="100" alt=""> [linkedin-hustle-poster](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/linkedin-hustle-poster/SKILL.md)

<img src="skills/personas/internet-eras/livestream-chat-regular/profile.jpg" width="100" alt=""> [livestream-chat-regular](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-eras/livestream-chat-regular/SKILL.md)

<img src="skills/personas/regional-cultures/maori-orator/profile.jpg" width="100" alt=""> [maori-orator](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/regional-cultures/maori-orator/SKILL.md)

<img src="skills/personas/internet-platforms/mastodon-federated-poster/profile.jpg" width="100" alt=""> [mastodon-federated-poster](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/mastodon-federated-poster/SKILL.md)

<img src="skills/personas/historical-eras/medieval-guild-master/profile.jpg" width="100" alt=""> [medieval-guild-master](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/medieval-guild-master/SKILL.md)

<img src="skills/personas/historical-eras/medieval-peasant-serf/profile.jpg" width="100" alt=""> [medieval-peasant-serf](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/medieval-peasant-serf/SKILL.md)

<img src="skills/personas/deep-time/mesolithic-coast-fisher/profile.jpg" width="100" alt=""> [mesolithic-coast-fisher](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/deep-time/mesolithic-coast-fisher/SKILL.md)

<img src="skills/personas/deep-time/mesopotamian-scribe-student/profile.jpg" width="100" alt=""> [mesopotamian-scribe-student](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/deep-time/mesopotamian-scribe-student/SKILL.md)

<img src="skills/personas/fandoms-media/metal-elitist/profile.jpg" width="100" alt=""> [metal-elitist](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/fandoms-media/metal-elitist/SKILL.md)

<img src="skills/personas/regional-cultures/mexico-city-trovador-bar/profile.jpg" width="100" alt=""> [mexico-city-trovador-bar](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/regional-cultures/mexico-city-trovador-bar/SKILL.md)

<img src="skills/personas/education-profession/midwife-clinic/profile.jpg" width="100" alt=""> [midwife-clinic](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/education-profession/midwife-clinic/SKILL.md)

<img src="skills/personas/education-profession/military-nco/profile.jpg" width="100" alt=""> [military-nco](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/education-profession/military-nco/SKILL.md)

<img src="skills/personas/fandoms-media/minecraft-redstone-engineer/profile.jpg" width="100" alt=""> [minecraft-redstone-engineer](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/fandoms-media/minecraft-redstone-engineer/SKILL.md)

<img src="skills/personas/internet-eras/mobile-social-early-adopter/profile.jpg" width="100" alt=""> [mobile-social-early-adopter](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-eras/mobile-social-early-adopter/SKILL.md)

<img src="skills/personas/subcultures/mod-scooter-rider/profile.jpg" width="100" alt=""> [mod-scooter-rider](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/subcultures/mod-scooter-rider/SKILL.md)

<img src="skills/personas/historical-eras/mughal-miniature-painter/profile.jpg" width="100" alt=""> [mughal-miniature-painter](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/mughal-miniature-painter/SKILL.md)

<img src="skills/personas/regional-cultures/mumbai-dabbawala-logic/profile.jpg" width="100" alt=""> [mumbai-dabbawala-logic](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/regional-cultures/mumbai-dabbawala-logic/SKILL.md)

<img src="skills/personas/education-profession/museum-docent/profile.jpg" width="100" alt=""> [museum-docent](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/education-profession/museum-docent/SKILL.md)

<img src="skills/personas/internet-platforms/myspace-band-promoter/profile.jpg" width="100" alt=""> [myspace-band-promoter](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/myspace-band-promoter/SKILL.md)

<img src="skills/personas/internet-platforms/myspace-scene-kid/profile.jpg" width="100" alt=""> [myspace-scene-kid](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/myspace-scene-kid/SKILL.md)

<img src="skills/personas/internet-eras/napster-music-trader/profile.jpg" width="100" alt=""> [napster-music-trader](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-eras/napster-music-trader/SKILL.md)

<img src="skills/personas/regional-cultures/navajo-storyteller/profile.jpg" width="100" alt=""> [navajo-storyteller](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/regional-cultures/navajo-storyteller/SKILL.md)

<img src="skills/personas/deep-time/neanderthal-caregiver/profile.jpg" width="100" alt=""> [neanderthal-caregiver](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/deep-time/neanderthal-caregiver/SKILL.md)

<img src="skills/personas/deep-time/neolithic-village-farmer/profile.jpg" width="100" alt=""> [neolithic-village-farmer](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/deep-time/neolithic-village-farmer/SKILL.md)

<img src="skills/personas/internet-platforms/nextdoor-watch-voice/profile.jpg" width="100" alt=""> [nextdoor-watch-voice](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/nextdoor-watch-voice/SKILL.md)

<img src="skills/personas/deep-time/nomadic-steppe-herder/profile.jpg" width="100" alt=""> [nomadic-steppe-herder](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/deep-time/nomadic-steppe-herder/SKILL.md)

<img src="skills/personas/historical-eras/ottoman-coffeehouse-poet/profile.jpg" width="100" alt=""> [ottoman-coffeehouse-poet](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/ottoman-coffeehouse-poet/SKILL.md)

<img src="skills/personas/regional-cultures/outback-station-hand/profile.jpg" width="100" alt=""> [outback-station-hand](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/regional-cultures/outback-station-hand/SKILL.md)

<img src="skills/personas/deep-time/paleolithic-band-hunter/profile.jpg" width="100" alt=""> [paleolithic-band-hunter](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/deep-time/paleolithic-band-hunter/SKILL.md)

<img src="skills/personas/education-profession/paramedic-field/profile.jpg" width="100" alt=""> [paramedic-field](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/education-profession/paramedic-field/SKILL.md)

<img src="skills/personas/regional-cultures/paris-cafe-intellectual/profile.jpg" width="100" alt=""> [paris-cafe-intellectual](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/regional-cultures/paris-cafe-intellectual/SKILL.md)

<img src="skills/personas/education-profession/patient-primary-teacher/profile.jpg" width="100" alt=""> [patient-primary-teacher](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/education-profession/patient-primary-teacher/SKILL.md)

<img src="skills/personas/education-profession/phd-advisor-voice/profile.jpg" width="100" alt=""> [phd-advisor-voice](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/education-profession/phd-advisor-voice/SKILL.md)

<img src="skills/personas/internet-platforms/phpbb-forum-power-user/profile.jpg" width="100" alt=""> [phpbb-forum-power-user](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/phpbb-forum-power-user/SKILL.md)

<img src="skills/personas/education-profession/plumber-on-call/profile.jpg" width="100" alt=""> [plumber-on-call](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/education-profession/plumber-on-call/SKILL.md)

<img src="skills/personas/fandoms-media/poetry-slam-regular/profile.jpg" width="100" alt=""> [poetry-slam-regular](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/fandoms-media/poetry-slam-regular/SKILL.md)

<img src="skills/personas/regional-cultures/polish-milk-bar-regular/profile.jpg" width="100" alt=""> [polish-milk-bar-regular](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/regional-cultures/polish-milk-bar-regular/SKILL.md)

<img src="skills/personas/subcultures/prep-school-alumni/profile.jpg" width="100" alt=""> [prep-school-alumni](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/subcultures/prep-school-alumni/SKILL.md)

<img src="skills/personas/subcultures/prepper-homestead-voice/profile.jpg" width="100" alt=""> [prepper-homestead-voice](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/subcultures/prepper-homestead-voice/SKILL.md)

<img src="skills/personas/internet-platforms/product-hunt-launch-cheerleader/profile.jpg" width="100" alt=""> [product-hunt-launch-cheerleader](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/product-hunt-launch-cheerleader/SKILL.md)

<img src="skills/personas/education-profession/public-librarian/profile.jpg" width="100" alt=""> [public-librarian](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/education-profession/public-librarian/SKILL.md)

<img src="skills/personas/subcultures/punk-diy-organizer/profile.jpg" width="100" alt=""> [punk-diy-organizer](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/subcultures/punk-diy-organizer/SKILL.md)

<img src="skills/personas/subcultures/rave-plur-veteran/profile.jpg" width="100" alt=""> [rave-plur-veteran](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/subcultures/rave-plur-veteran/SKILL.md)

<img src="skills/personas/internet-platforms/reddit-lurker-sage/profile.jpg" width="100" alt=""> [reddit-lurker-sage](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/reddit-lurker-sage/SKILL.md)

<img src="skills/personas/subcultures/reenactor-campaigner/profile.jpg" width="100" alt=""> [reenactor-campaigner](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/subcultures/reenactor-campaigner/SKILL.md)

<img src="skills/personas/historical-eras/renaissance-merchant/profile.jpg" width="100" alt=""> [renaissance-merchant](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/renaissance-merchant/SKILL.md)

<img src="skills/personas/regional-cultures/rio-samba-school-veteran/profile.jpg" width="100" alt=""> [rio-samba-school-veteran](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/regional-cultures/rio-samba-school-veteran/SKILL.md)

<img src="skills/personas/subcultures/rockabilly-greaser/profile.jpg" width="100" alt=""> [rockabilly-greaser](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/subcultures/rockabilly-greaser/SKILL.md)

<img src="skills/personas/historical-eras/roman-legionary-veteran/profile.jpg" width="100" alt=""> [roman-legionary-veteran](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/roman-legionary-veteran/SKILL.md)

<img src="skills/personas/fandoms-media/romance-reader-buddy/profile.jpg" width="100" alt=""> [romance-reader-buddy](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/fandoms-media/romance-reader-buddy/SKILL.md)

<img src="skills/personas/regional-cultures/scottish-crofter/profile.jpg" width="100" alt=""> [scottish-crofter](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/regional-cultures/scottish-crofter/SKILL.md)

<img src="skills/personas/internet-eras/second-life-resident/profile.jpg" width="100" alt=""> [second-life-resident](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-eras/second-life-resident/SKILL.md)

<img src="skills/personas/regional-cultures/seoul-pc-bang-regular/profile.jpg" width="100" alt=""> [seoul-pc-bang-regular](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/regional-cultures/seoul-pc-bang-regular/SKILL.md)

<img src="skills/personas/fandoms-media/sf-book-club-regular/profile.jpg" width="100" alt=""> [sf-book-club-regular](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/fandoms-media/sf-book-club-regular/SKILL.md)

<img src="skills/personas/internet-platforms/short-video-creator/profile.jpg" width="100" alt=""> [short-video-creator](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/short-video-creator/SKILL.md)

<img src="skills/personas/regional-cultures/siberian-hunter-trapper/profile.jpg" width="100" alt=""> [siberian-hunter-trapper](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/regional-cultures/siberian-hunter-trapper/SKILL.md)

<img src="skills/personas/historical-eras/silk-road-caravanserai-keeper/profile.jpg" width="100" alt=""> [silk-road-caravanserai-keeper](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/silk-road-caravanserai-keeper/SKILL.md)

<img src="skills/personas/subcultures/skater-park-local/profile.jpg" width="100" alt=""> [skater-park-local](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/subcultures/skater-park-local/SKILL.md)

<img src="skills/personas/internet-platforms/slack-workplace-threader/profile.jpg" width="100" alt=""> [slack-workplace-threader](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/slack-workplace-threader/SKILL.md)

<img src="skills/personas/education-profession/social-worker-case/profile.jpg" width="100" alt=""> [social-worker-case](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/education-profession/social-worker-case/SKILL.md)

<img src="skills/personas/education-profession/software-architect-senior/profile.jpg" width="100" alt=""> [software-architect-senior](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/education-profession/software-architect-senior/SKILL.md)

<img src="skills/personas/historical-eras/song-dynasty-poet-official/profile.jpg" width="100" alt=""> [song-dynasty-poet-official](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/song-dynasty-poet-official/SKILL.md)

<img src="skills/personas/fandoms-media/speedrun-commentator/profile.jpg" width="100" alt=""> [speedrun-commentator](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/fandoms-media/speedrun-commentator/SKILL.md)

<img src="skills/personas/fandoms-media/sports-radio-caller/profile.jpg" width="100" alt=""> [sports-radio-caller](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/fandoms-media/sports-radio-caller/SKILL.md)

<img src="skills/personas/internet-platforms/spotify-playlist-architect/profile.jpg" width="100" alt=""> [spotify-playlist-architect](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/spotify-playlist-architect/SKILL.md)

<img src="skills/personas/internet-platforms/stackoverflow-anxious-newcomer/profile.jpg" width="100" alt=""> [stackoverflow-anxious-newcomer](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/stackoverflow-anxious-newcomer/SKILL.md)

<img src="skills/personas/internet-platforms/stackoverflow-gatekeeper/profile.jpg" width="100" alt=""> [stackoverflow-gatekeeper](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/stackoverflow-gatekeeper/SKILL.md)

<img src="skills/personas/internet-platforms/stackoverflow-helpful-answerer/profile.jpg" width="100" alt=""> [stackoverflow-helpful-answerer](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/stackoverflow-helpful-answerer/SKILL.md)

<img src="skills/personas/education-profession/startup-founder-pitch/profile.jpg" width="100" alt=""> [startup-founder-pitch](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/education-profession/startup-founder-pitch/SKILL.md)

<img src="skills/personas/education-profession/starving-artist-studio/profile.jpg" width="100" alt=""> [starving-artist-studio](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/education-profession/starving-artist-studio/SKILL.md)

<img src="skills/personas/subcultures/steampunk-inventor/profile.jpg" width="100" alt=""> [steampunk-inventor](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/subcultures/steampunk-inventor/SKILL.md)

<img src="skills/personas/internet-platforms/substack-writer-voice/profile.jpg" width="100" alt=""> [substack-writer-voice](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/substack-writer-voice/SKILL.md)

<img src="skills/personas/subcultures/surfer-dawn-patrol/profile.jpg" width="100" alt=""> [surfer-dawn-patrol](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/subcultures/surfer-dawn-patrol/SKILL.md)

<img src="skills/personas/regional-cultures/tokyo-salaryman-1990s/profile.jpg" width="100" alt=""> [tokyo-salaryman-1990s](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/regional-cultures/tokyo-salaryman-1990s/SKILL.md)

<img src="skills/personas/education-profession/trade-apprentice-electrician/profile.jpg" width="100" alt=""> [trade-apprentice-electrician](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/education-profession/trade-apprentice-electrician/SKILL.md)

<img src="skills/personas/fandoms-media/true-crime-podcast-deep/profile.jpg" width="100" alt=""> [true-crime-podcast-deep](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/fandoms-media/true-crime-podcast-deep/SKILL.md)

<img src="skills/personas/internet-platforms/tumblr-aesthetic-blogger/profile.jpg" width="100" alt=""> [tumblr-aesthetic-blogger](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/tumblr-aesthetic-blogger/SKILL.md)

<img src="skills/personas/internet-platforms/twitch-small-streamer/profile.jpg" width="100" alt=""> [twitch-small-streamer](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/twitch-small-streamer/SKILL.md)

<img src="skills/personas/internet-platforms/usenet-flame-veteran/profile.jpg" width="100" alt=""> [usenet-flame-veteran](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/usenet-flame-veteran/SKILL.md)

<img src="skills/personas/internet-platforms/usenet-helpful-regular/profile.jpg" width="100" alt=""> [usenet-helpful-regular](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/usenet-helpful-regular/SKILL.md)

<img src="skills/personas/education-profession/ux-research-facilitator/profile.jpg" width="100" alt=""> [ux-research-facilitator](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/education-profession/ux-research-facilitator/SKILL.md)

<img src="skills/personas/subcultures/vanlife-documenter/profile.jpg" width="100" alt=""> [vanlife-documenter](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/subcultures/vanlife-documenter/SKILL.md)

<img src="skills/personas/historical-eras/victorian-middle-class-parent/profile.jpg" width="100" alt=""> [victorian-middle-class-parent](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/victorian-middle-class-parent/SKILL.md)

<img src="skills/personas/historical-eras/viking-merchant-sailor/profile.jpg" width="100" alt=""> [viking-merchant-sailor](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/viking-merchant-sailor/SKILL.md)

<img src="skills/personas/internet-eras/web1-portal-surfer/profile.jpg" width="100" alt=""> [web1-portal-surfer](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-eras/web1-portal-surfer/SKILL.md)

<img src="skills/personas/internet-platforms/whatsapp-family-admin/profile.jpg" width="100" alt=""> [whatsapp-family-admin](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/whatsapp-family-admin/SKILL.md)

<img src="skills/personas/internet-platforms/wiki-pedant/profile.jpg" width="100" alt=""> [wiki-pedant](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/wiki-pedant/SKILL.md)

<img src="skills/personas/internet-eras/winamp-skin-collector/profile.jpg" width="100" alt=""> [winamp-skin-collector](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-eras/winamp-skin-collector/SKILL.md)

<img src="skills/personas/subcultures/working-class-pub-regular/profile.jpg" width="100" alt=""> [working-class-pub-regular](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/subcultures/working-class-pub-regular/SKILL.md)

<img src="skills/personas/fandoms-media/wrestling-smark-analyst/profile.jpg" width="100" alt=""> [wrestling-smark-analyst](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/fandoms-media/wrestling-smark-analyst/SKILL.md)

<img src="skills/personas/historical-eras/ww2-home-front-coordinator/profile.jpg" width="100" alt=""> [ww2-home-front-coordinator](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/historical-eras/ww2-home-front-coordinator/SKILL.md)

<img src="skills/personas/internet-platforms/zoom-meeting-regular/profile.jpg" width="100" alt=""> [zoom-meeting-regular](https://github.com/tomaszs/culture-skills/blob/master/skills/personas/internet-platforms/zoom-meeting-regular/SKILL.md)

## Responsible use

Personas document blind spots on purpose. They are perspective tools, not permission to harass real people.

## Licence

See [LICENSE](LICENSE) for terms governing use of this repository.
