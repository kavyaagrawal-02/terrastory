# Terrastory

Website for **Terrastory**, a map studio. *Every place has a story. We map it.*

Live: https://kavyaagrawal-02.github.io/terrastory/

## How the site is organised

- `index.html`: home page with the "Who is this for?" doors
- Ten audience pages, each listing every service with full details:
  `gifts.html`, `weddings.html`, `hotels.html`, `travel.html`, `real-estate.html`,
  `farms.html`, `research.html`, `ngos.html`, `business.html`, `media.html`
- `services.html`: all services in one place, with search and filters
- `enquire.html`: enquiry form (service is pre-filled from any "Enquire about this" button)
- `privacy.html`, `terms.html`, `404.html`
- Old addresses (`resorts.html`, `land.html`, `professionals.html`, `contact.html`) forward to the new pages

## Turning on enquiries and contact links

Open `script.js`, click the pencil icon, and fill in the box at the top:

```js
email: "",         // where enquiries go
formEndpoint: "",  // optional Formspree link, sends without opening email
whatsapp: "",      // optional, e.g. "919876543210"
instagram: "",     // optional
linkedin: ""       // optional
```

Anything left as `""` stays hidden on the site.

## Changing services or prices

All services, descriptions and prices live in `_build/data.py`. After editing it, the pages are
rebuilt with `python3 _build/gen.py .` (ask Claude to do this).
