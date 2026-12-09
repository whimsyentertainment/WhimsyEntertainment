# Insurance website update

The December 2026 update adds professional general liability insurance messaging to all 15 public HTML pages, including the homepage, About, Services, Gallery, Contact and all service-area pages. Booking is handled on `contact.html`; the FAQ is part of `services.html`, so neither was duplicated into a new page.

## Confirmed scope

The business owner supplied $1,000,000 per occurrence / $2,000,000 aggregate limits, COI availability on request, and fire, circus, sideshow and family entertainment classifications. The owner separately confirmed fire spinning, fire eating and fire breathing and stated that coverage is good through 2027. This is owner attestation, not independent verification from an insurer. Exact effective and expiration dates were not supplied and are not published. Confirm coverage for the selected acts, performers and event during booking. No policy number or private document belongs in this repository.

## Implementation

- Homepage shield/check badge, clearer title hierarchy and stronger contrast over the existing fire portrait.
- Full-width performance backgrounds on Home and Services use Whimsy clips Cyberpunk Flow Dragon and Christmas Circus Showcase. Each visible section plays muted and loops behind its text. The pause button stops motion. Reduced-motion preferences and unavailable embeds use existing local photographs. The full gallery still offers ordinary video players.
- Booking confidence copy near CTAs, contextual fire-insurance notes and insurance messaging in every footer.
- Contact coverage panel, optional COI request checkbox, associated form labels and accessible status/error announcements. The existing form endpoint, field names, validation and submission JavaScript are preserved.
- Two insurance/COI questions added to the existing Services FAQ and its JSON-LD. Existing business entities gain an insurance description using standard `description` properties; no insurance certification or blanket coverage guarantee is invented.
- Relevant SEO titles/descriptions, Open Graph text, canonical links and sitemap modification dates.
- All existing image/video references, executable scripts, service copy, service-area links and contact methods retained. The gallery and existing embedded media are unchanged.

## Reusable components

Edit `partials/insurance-badge.html` or `partials/insurance-footer.html`, then run:

```sh
python scripts/sync-insurance.py
python scripts/sync-insurance.py --check
python scripts/check-site.py
git diff --check
```

Fragments are materialized in the HTML for immediate display and indexing; visitors do not depend on JavaScript to see insurance information. CSS is in the insurance trust system section of `css/style.css`; the vector badge is `img/insurance-shield.svg`.

## Review and validation

Static checks cover all 15 pages, local links and anchor targets, JSON-LD syntax, one H1 per page, unique IDs, form label associations and preservation of original media and executable scripts. Browser checks cover each page at 320, 390, 768 and 1440 CSS pixels, with no horizontal overflow or broken loaded images. Mobile navigation and the coverage, FAQ and booking shortcuts were exercised.

The existing contact handler was tested against a local mock for required-field validation, success, error recovery and transmission of the COI checkbox. No test inquiry was sent to Web3Forms or the business. This does not verify live email delivery. Before-and-after screenshots and the interactive comparison gallery are supplied separately with the review handoff. Automatic PDF delivery is not active: the owner chose private hosting and sending from whimsyentertainment1@gmail.com, but the approved PDF and that account's access are still required. A separate Gmail/Drive automation draft is supplied in the handoff; the site does not promise immediate automated delivery.

## Publication and profiles

This branch is for pull-request review. Merging into the GitHub Pages source branch may publish the changes; do not merge until the owner has reviewed the website and coverage wording.

No Whimsy business-profile management connection was available, so no external profiles were edited. Ready-to-paste descriptions and announcements are supplied separately for Google Business Profile, Facebook, Instagram, Yelp, GigSalad, The Bash and Nextdoor. Website-linked profiles are Facebook and Instagram. GigSalad and Nextdoor were independently located. Exact Google, Yelp and The Bash profile URLs require owner confirmation.

Recheck public insurance wording at renewal or whenever coverage changes. Provide COIs directly to organizers or venues rather than publishing insurance documents on the site.
