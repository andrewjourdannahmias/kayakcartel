# Kayak Cartel

## What the owner needs to know

The live website at https://kayakcartel.com/ is served through Cloudflare from a copy of this repository. Merging to `main` does not update the live site by itself; the served copy must be updated as well.
The preview and validation commands are for whoever makes website changes.

- Keep the domain registration renewed and account recovery details current.
- After changes, review the live site on a phone and computer and report broken links or missing inquiries promptly.
- The booking search is a preview. The dealer form prepares an email; the visitor must send it. Test delivery to join@kayakcartel.com, session@kayakcartel.com and sponsorship@kayakcartel.com.

Developer instructions: see [For developers](#for-developers) below.

**Every Shoreline. Every State. One Crew.**

**Website:** [kayakcartel.com](https://kayakcartel.com)
**Join the Crew:** join@kayakcartel.com
**Franchise information requests:** session@kayakcartel.com
**Sponsorship:** sponsorship@kayakcartel.com

Kayak Cartel is a concept for a national network of kayak, canoe, paddle board and rafting rental outfitters and dealers, connected by shared referrals, a single booking system, linked social channels and national sponsors.

## Files

| File | Purpose |
|---|---|
| `index.html` | The complete single-page website. All styles, scripts and artwork are contained in this one file. |
| `README.md` | This file. |
| `CNAME` | Created by GitHub Pages when the custom domain is set. Do not delete. |
| `robots.txt` | Instructions for search engine crawlers. |
| `sitemap.xml` | Sitemap submitted to search engines. |

## Hosting

Visitors reach the site through Cloudflare, which serves a separate copy of this repository's `main` branch. GitHub Pages also deploys `main` with the custom domain `kayakcartel.com`, but visitors are not served that copy. No build step is required.

---

## Legal Notice

*Last updated: November 1, 2026*

### Status of the project

Kayak Cartel is a business concept in development. It is not a registered corporation, limited liability company, partnership or other legal entity, and it is not registered to do business in any state.

This website and repository are for informational purposes only. No goods or services are sold, and no bookings, reservations, payments, memberships or sponsorships are accepted through this website or by its owner at this time. The booking search shown on the website is a non-functional preview.

### No franchise offer

Nothing on this website or in this repository is an offer to sell, or a solicitation of an offer to buy, a franchise, business opportunity or license. No franchise will be offered or sold until a Franchise Disclosure Document has been prepared as required by the Federal Trade Commission's Franchise Rule (16 C.F.R. Part 436), and until any registration, filing or exemption required by the laws of the state in which an offer would be made has been obtained. Messages sent to any Kayak Cartel email address are requests for information only. They are not applications, and they do not create any franchise, dealer, agency, partnership or other relationship.

### Ownership

The domain **kayakcartel.com** is registered to and held by **Andrew Jourdan Nahmias** (the "Owner").

The Owner reserves any rights held in the branding and original work listed below. Copyright covers protectable expression. Names and short phrases are listed only as brand identifiers.

- the name **Kayak Cartel** and the tagline **Every Shoreline. Every State. One Crew.**;
- the KC paddle badge logo and all other original artwork drawn for the site;
- the original text and illustrations explaining the network, referrals, bookings and sponsorships. The underlying business model is excluded from this copyright claim.
- the original site text, code and creative arrangement of visual elements.

### Trademarks

Kayak Cartel™ and Every Shoreline. Every State. One Crew.™ are unregistered trademarks claimed by the Owner. No trademark registration is asserted.

### Copyright

© 2026 Andrew Jourdan Nahmias. All rights reserved.

The [rights notice](LICENSE) permits ordinary website use and preserves rights under applicable law, GitHub’s terms, third-party licenses and existing agreements. For other uses of protected material, obtain written permission. Requests for permission may be sent to session@kayakcartel.com.

### Third-party material

The following are not owned by the Owner and are used under their own terms:

- **Fonts:** Alfa Slab One, Barlow and Barlow Condensed are self-hosted in `fonts/` (no requests to Google) and licensed under the SIL Open Font License 1.1; license texts are in `fonts/licenses/`.
- **Social media platforms:** Instagram, Facebook, TikTok and YouTube are trademarks of their respective owners. They are named only to describe the social channels the network plans to use.

### No affiliation or endorsement

No outfitter, dealer, manufacturer, brand or social media platform has agreed to join, sponsor or endorse Kayak Cartel. The sponsor categories shown on the website are open slots, not existing sponsors. No partnership, affiliation, sponsorship or endorsement is stated or implied.

### No warranty

This website and repository are provided "as is," without warranties of any kind. All features, programs and plans described are proposed and subject to change or cancellation.


## For developers

### Local preview

Use Python 3.12 or newer for the documented commands. This static site has no package installation or build step.
From the repository root, run:

```sh
python3 -m http.server 8000
```

Open http://localhost:8000/; stop the preview with Ctrl+C.
Fonts are served from `fonts/`, so the preview works offline.

### Validation and publishing


Canonical URL: https://kayakcartel.com/. Preserve CNAME. Run `python3 scripts/check_site.py` before submitting a pull request; GitHub Actions runs the same check for metadata, local links, sitemap, robots and preview disclosures.

The booking search is a preview. The dealer form prepares an email information request; nothing is sent until the visitor sends the email. Neither action creates a reservation, application or territory agreement.

Review mobile and desktop layouts and email links before publishing. Main requires pull requests and Site checks, and force pushes and deletion should remain blocked. Domain transfer lock, auto-renewal, DNSSEC, GitHub Pages domain verification and delivery to the three published mailboxes require separate verification.

## Protecting unpublished work

Keep unpublished plans, pricing, partner negotiations and other confidential details out of website files, commit history, issues and pull requests. Use access-controlled storage and agree on confidentiality terms before sharing sensitive details. A copyright notice does not make public information confidential.

After reviewing the hook, enable it in each fresh clone with `git config --local core.hooksPath .githooks`.
If you already use Git hooks, integrate `python3 scripts/check_private_material.py` into your existing pre-commit hook instead.
The check rejects common planning filenames, spreadsheets, Git bundles and an exact archived document even if renamed.
Review staged changes manually too. A renamed, edited copy can escape detection, and CI runs after submission.
