---
name: local-seo
disable-model-invocation: true
description: >-
  Improves how a local business shows up in map results and nearby searches:
  a complete Google Business Profile, one consistent name, address and phone
  across directories, LocalBusiness structured data, honest service and
  location pages, reviews as a ranking input, and monthly tracking of calls,
  direction requests and local queries. Use when the owner asks why they are
  not on the map, or how to rank in their town.
---

# Local SEO

Local results reward businesses that are clearly real, clearly relevant to
the search and well regarded nearby. Google describes its local ranking as
relevance, distance and prominence. Distance cannot be changed, so the work is
accurate data everywhere, pages that match what people search for, and a
steady flow of genuine reviews.

**Ground rules.** Everything published must be true: the real business name,
a real address, real hours, real photos, real reviews. No keyword-stuffed
names, no fake or virtual-office locations, no bought or invented reviews and
no claims ("licensed", "award-winning", "number one") without proof. Platform
rules and advertising law differ by country and state; ask for the
jurisdiction and flag regulated trades for the owner to check. The agent
prepares listing text, page copy and fix lists; the owner publishes from
their own accounts and completes verification themselves. Figures come from
the owner's profile, Search Console and analytics exports, never invented.
Do not publish customer names, photos or job addresses without consent.

## When to use

- "Why don't I show up on Google Maps?", "how do I rank for plumber in my town?".
- Setting up or cleaning a Google Business Profile, Bing Places or Apple Business Connect listing.
- The business moved, rebranded, changed its phone number or has duplicate listings.
- Planning service pages or location pages for a multi-location or service-area business.
- Building a monthly local visibility report.

## When not to use

- A technical crawl, indexing or Core Web Vitals audit: `seo-audit`.
- Asking for and replying to reviews in detail: `reviews-and-reputation`.
- A blog or editorial content engine: `content-marketing`.
- Local search ads and paid map placements: `paid-advertising`.
- The overall plan and channel choice: `small-business-marketing`.
- An online-only store with no local customers: `ecommerce`.

## Workflow

1. **Establish the facts.** Ask for: business model (storefront customers visit, service-area business that travels to customers, or both), the exact trading name as on signage, address, main phone, website, hours including holidays, the three to five services that matter most, the towns actually served, and the country. Search the main queries and note who appears in the map results.

   **Check:** The owner confirmed each fact, and the name matches signage and paperwork exactly.

2. **Write the canonical record.** Save one source-of-truth file with name, address in one fixed format, phone, website URL, hours, primary and secondary categories, a short description and the service list. Every listing and page is copied from this record.

   **Check:** One file exists, the owner approved it, and it contains no marketing keywords in the name field.

3. **Complete the business profile.** Draft every field from the canonical record using the field table below. The owner claims and verifies the profile (video, phone, email or postcard, as the platform offers). Tag the website link so visits can be measured:

   ```text
   https://www.example.com/?utm_source=google&utm_medium=organic&utm_campaign=business-profile
   ```

   Repeat for Bing Places and Apple Business Connect.

   **Check:** Each profile matches the canonical record character for character, the primary category is the most specific true one, and a service-area business that customers do not visit hides its address.

4. **Make citations consistent.** List where the business appears: major maps and directories, social profiles, industry directories and the local chamber or trade body. Record each in a sheet (`site, url, name, address, phone, status, fix`). The owner corrects mismatches and requests removal or merging of duplicates and old addresses.

   **Check:** Every listed citation matches the canonical record or has a dated fix request; no duplicate profile remains unreported.

5. **Align the website.** Put the name, address, phone and hours on the contact page and footer as text, with click-to-call. Add LocalBusiness structured data using the most specific type (pattern below). Give each core service its own page with a title like "Service in Town | Business". Build location pages only for real premises or areas genuinely served, each with content unique to that place: local jobs, staff, directions, parking, local questions.

   **Check:** The structured data passes Google's Rich Results Test or the Schema Markup Validator, its values equal the profile, and no two location pages differ only by the town name.

6. **Build prominence honestly.** Reviews count through their number, rating and recency, and replies show the business is active: set up the ask-everyone routine in `reviews-and-reputation`. Earn local links from real relationships: suppliers, trade bodies, sponsorships, local press, neighbouring businesses. Post updates and answer profile questions when there is something true to say.

   **Check:** Reviews are arriving steadily from real customers, and each new link comes from a real relationship the owner can name.

7. **Track monthly.** Record the measures in the tracking table from the profile's performance report, Search Console and analytics. Check rankings from several points across the service area, because results change with the searcher's location. Keep a dated change log so movements can be tied to actions.

   **Check:** The report shows this month against last month and the same month last year from exports, with every action dated.

## Patterns

### Business profile fields

| Field | Guidance |
| :--- | :--- |
| Name | The real-world name only; no towns, services or slogans added |
| Primary category | The single most specific category that describes the whole business |
| Secondary categories | Only services actually offered; a few, not every near match |
| Address or service area | Storefront shows the address; service-area business lists areas served and hides a home address |
| Phone | A local number answered by the business; same as the website |
| Hours | Real opening hours, plus special hours for holidays |
| Services and products | Named as customers search for them, with honest descriptions and prices if stable |
| Description | What the business does, for whom and where, in plain words; no keyword lists |
| Photos | Real exterior, interior, team and work; current; no stock images |
| Links | Tagged website link; booking or menu link where relevant |
| Attributes | Accessibility, payment types and similar, only if true |

### LocalBusiness structured data

```json
{
  "@context": "https://schema.org",
  "@type": "Plumber",
  "name": "Example Plumbing Co",
  "url": "https://www.example.com/",
  "telephone": "+1-555-0100",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "100 Example Street",
    "addressLocality": "Springfield",
    "addressRegion": "IL",
    "postalCode": "62701",
    "addressCountry": "US"
  },
  "openingHoursSpecification": [{
    "@type": "OpeningHoursSpecification",
    "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
    "opens": "08:00",
    "closes": "17:00"
  }],
  "areaServed": "Springfield"
}
```

Place it in a `<script type="application/ld+json">` element on the contact or home page, one block per physical location on that location's page. Replace the type with the closest schema.org LocalBusiness subtype. Add review or rating markup only as the search engine's current guidelines allow; marking up your own collected reviews for stars is restricted.

### Location and service pages

| Situation | Page plan |
| :--- | :--- |
| One premises, one town | Strong home, contact and service pages; no town pages |
| Several real premises | One page per location with its own address, hours, team, photos and profile link |
| Service-area business | Service pages, plus area pages only where there is real local content |
| Tempted to generate a page for every suburb | Don't: near-identical "doorway" pages can be treated as spam |

### Tracking table

| Measure | Source | Why it matters |
| :--- | :--- | :--- |
| Calls, direction requests, website clicks, bookings | Business profile performance report | Actions, not just views |
| Search terms that showed the profile | Business profile performance report | Shows which services are being found |
| Clicks and impressions for local queries and pages | Search Console | Organic results beside the map |
| Visits and enquiries from the tagged profile link | Analytics | Ties the profile to leads |
| Review count, average rating, reviews in the last 90 days | Review platforms | Prominence and trust |
| Citations matching the canonical record | Citation sheet | Data hygiene |
| Map position from several points in the area | Manual checks or a rank-grid tool | Position varies street by street |

If call tracking is used, keep the real local number visible on the website as text and listed on the profile as an additional number, so the business's identity stays consistent.

## Anti-patterns

| Don't | Do instead | Why |
| :--- | :--- | :--- |
| Add keywords or towns to the business name | Use the real name; put services in categories and service fields | Violates profile guidelines and risks suspension |
| List a virtual office or a friend's address | List real staffed premises, or a service area | Fake locations are removed and can take the real listing with them |
| Create a second profile for the same business | Fix the existing one and report duplicates | Duplicates split reviews and confuse the data |
| Generate dozens of town pages with swapped names | Write pages only where there is real local substance | Doorway pages are a spam pattern |
| Buy reviews or ask only happy customers | Ask every customer the same way | Fake and filtered reviews breach platform rules and often the law |
| Put the address in an image | Use text and structured data | Search engines and screen readers cannot rely on images |
| Judge rankings from one search at the shop | Check from several locations and use the profile's own report | Local results depend on where the searcher stands |
| Change name, address or phone in one place only | Update the canonical record, then every listing | Inconsistent data undermines trust in all of it |

## Verification checklist

- [ ] The canonical record exists and the owner approved it.
- [ ] The profile is verified by the owner, complete, and identical to the record.
- [ ] The name is the real name; the address rule for the business model is followed.
- [ ] Citations match the record; duplicates and old listings are reported.
- [ ] Contact details are text on the site; structured data validates and matches.
- [ ] Each location or area page has unique, true local content.
- [ ] The review routine asks all customers and offers no incentives.
- [ ] Monthly tracking uses real exports and a dated change log.
- [ ] Every claim is provable, and the owner published every change.

## Related

- Agents: `marketing-strategist` (positioning and channel mix), `frontend-engineer` (site and structured-data changes).
- Knowledge: `reviews-and-reputation`, `small-business-marketing`, `seo-audit`, `content-marketing`, `paid-advertising`, `copywriting`.
