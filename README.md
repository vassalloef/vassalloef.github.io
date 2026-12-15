My personal website

## Local development

Run `sh scripts/preview.sh` and open `http://localhost:1313/`. The unlisted,
English-only reading list is at `/papers/`.
Run `sh scripts/build.sh` to build and validate production output. Hugo is
located by the existing helper; no npm install is needed.

## Family tree

The unlisted family tree is at `/family/` and `/es/family/`. Shared people and
parent links live in `data/family.json`. Exact dates use `birthDate` and
`deathDate` in `YYYY`, `YYYY-MM`, or `YYYY-MM-DD` form. The earlier `birthYear`
and `deathYear` fields are still supported. Cards show years; hover, focus, or
tap an underlined year for its full available date. A single unknown endpoint
shows `?`; if both are unknown the date line is omitted. There is no fixed
generation limit, and distant generations use Roman numerals.

Rodolfo's 46 profiles were transcribed from FamilySearch on December 13, 2026.
`docs/familysearch-rodolfo-vassallo.txt` contains the complete text tree,
profile links, and discrepancies needing review. The corresponding `.jsonl`
file preserves the original values, including estimates and branches excluded
from display. The text also appends every original profile, including those
excluded from the selected tree. The `-edits.json` file records the family's subsequent decisions:
end the Rodino line at Bernardino (excluding Francesco and his ancestors),
remove incomplete parent couples, normalize names and accents, and fill missing
birth countries from the family's information. It adds no unverified towns.
Its `personOverrides` also applies the family's dated corrections to birth
dates and places; `correctionNotes` preserves their provenance without changing
the original FamilySearch transcription.
These are the site's contributed tree facts, not independent verification of
historical documents.

After editing that transcription, run `python3 scripts/import_familysearch.py`
to regenerate the text tree and Rodolfo's website records. This works offline
and does not modify FamilySearch. Use
`python3 scripts/import_familysearch.py --check` to check synchronization, and
`python3 scripts/family.test.py` for the
date parsing and ancestor graph regression checks.

The maternal review uses `docs/familysearch-maternal.jsonl` (70 profiles) and
`docs/familysearch-maternal-original.json` (the 42 original family records).
`docs/familysearch-maternal.txt` contains the selected tree, discrepancies,
all original family data, and all transcribed profiles, including incomplete
names, approximate dates, duplicate parent couples, and rejected links.
`docs/familysearch-maternal-edits.json` maps profiles to existing people and
records explicit choices. Conflicting family dates are preserved; blank source
fields do not erase family knowledge. The family supplied Spain for missing
countries in the Galician branches and Italy for the remaining new ancestors;
these initial overrides add no towns
and do not alter the original transcription.
The 2026-12-15 documentary supplement is preserved verbatim in
`docs/silvia-zampa-research-2026-12-15.json` and `.md`, and included in the text
archive. It corrects Delfina to 20 July 1890 – 20 June 1981, Empedrado,
Corrientes; Pedro Van de Voorde and María Matilde d’Haenens now have Belgian
flags. Explicit `personOverrides` take precedence over the original snapshot.
The estimated birth years 1855/1857 remain in the research archive. That first supplement left four grandparents archived while Virginie and
Coleta had no confirmed surname. The later Belgian supplement resolves both
couples and adds 12 displayed ancestors. The complete-couple rule still excludes
Herman Van Nevel / Marie Anne and the reviewed Gyssels parents. All proposals,
including those excluded, remain archived verbatim in
`docs/belgian-branch-research-2026-12-15.json` and `.md`.
`additionalPeople` supplies stable local IDs for documented ancestors without
FamilySearch profile IDs. Pedro now has the exact birth 5 March 1855 in
Hansbeke; María Mathilda D’haenens has 30 January 1857 in Nevele, subsequently confirmed
by the family.
The 26 admitted bilingual facts replace only two superseded facts and retain
earlier Argentine notes. Estimated years and unverified death/place readings
stay in the archive. New birth markers cover Hansbeke, Ursel, and Nevele. The 53
bilingual facts retain source references in the supplement and prefix
context/inference in card notes, preserving earlier personal notes.

The impossible Codutti parent link and the disputed Metica parent link are
excluded from display. Research files are outside Hugo's published content.

Run `python3 scripts/import_maternal_familysearch.py` to regenerate the maternal
text and website data, or add `--check` to verify synchronization. Both importers
work offline, leave FamilySearch untouched, and preserve the other branches.

Two birthplace maps follow the tree: Argentina/Uruguay and Spain/Italy/Belgium. They
include only displayed ancestors with a recorded locality, currently 65 people
in 32 places. `data/family_places.json` groups spelling and historical province
variants by locality, with reviewed coordinates and GeoNames source links.
`docs/family-map-geodata.json` records the geographic selection and homonym
decisions. Country-only records appear in the expandable directory and are never mapped
to a capital, country center, or inferred town. Belgium uses the same locality
points and clustering as the other countries, with no country shading or label.
The six older Belgian ancestors with no country supplied by the documents now
have Belgian flags at the family’s request; their towns remain unknown.
The old Natural Earth outline is retained only in the geographic research archive.
The original family records are unchanged.

Leaflet 1.9.4 is vendored in `static/vendor/leaflet/` with its BSD license.
Map backgrounds use standard OpenStreetMap tiles with visible attribution and
an origin-only Referer. Maps initialize as they approach the viewport, and
download only the tiles currently displayed. Coordinates are local, from the
GeoNames country dumps (CC BY 4.0); no geocoding requests or family names are
sent to an external service at runtime. Map backgrounds require a connection;
the expandable place directory remains available without tiles or JavaScript.
Wheel zoom is disabled so ordinary page scrolling stays predictable; use the
zoom controls, double click, keyboard, or touch gestures. Nearby localities
group by their distance in screen pixels; `+N` counts localities, not relatives.
Clicking a group zooms in. Individual points label cities when space permits
and show relatives on hover, focus, or tap.

Run `node --test scripts/family-maps.test.cjs` for the zoom grouping and label
checks. The production build also checks coordinate ranges, unique aliases,
and that both maps include exactly the appropriate people in both languages.

Personal card notes live in `data/family_notes.json`, keyed by the existing
person IDs, with Spanish (`es`) and optional English (`en`) text. They are
separate from FamilySearch records so re-imports cannot erase them. Only cards
with a note are focusable and open the note panel on hover, focus, or tap;
flags and dates retain their own details. Enter opens the panel for keyboard
reading, Escape closes it, and long notes scroll inside the panel. Both text
research archives also include the Spanish personal notes for their branch.

## Reading list

The page reads the public Zotero group **6771640**, configured in
`data/reading.json`. Save papers directly into that group using Zotero Connector
or Add Item by Identifier. Edit tags and remove papers in Zotero. Allow Zotero
to sync, then use **Refresh** on the reading page. A website rebuild is needed
only when changing its code or configuration, not when changing the library.

Use Zotero's **Public, Closed Membership** group type, allow anyone to read,
restrict editing to group admins, and keep **No group file storage** selected.
No passwords, API keys, scheduled jobs, or paid services are used by this page.
The public library can be read independently of the website; keep private notes
in your personal Zotero library.

The list shows the authors' original abstracts, with local KaTeX math rendering.
Imported arXiv category tags are mapped to category codes; other tags become
custom labels. Categories match **any** selection, while labels match **all**
selections. Categories expand on demand, and each paper's abstract is hidden
until its own Show abstract button is selected. Search, filters, sort order,
and individually opened abstracts are carried in the URL. Duplicate arXiv IDs (ignoring
version suffixes) are shown once with their combined labels and latest metadata.

API pagination is followed for libraries larger than 100 entries. Successful
snapshots are cached in the visitor's browser; refresh uses Zotero's library
version for conditional requests. If Zotero is unavailable, the last successful
copy is shown with a notice. The first visit requires an internet connection.

The reading page is excluded from navigation, page listings, and sitemaps, and
asks search engines not to index it. It has no language switch or Spanish route.
This is an unlisted public page, not authenticated access; anyone with the URL
can open it, and the underlying Zotero group is also public.

Run `node --test scripts/papers.test.mjs` for data, filtering, pagination, cache,
and rate-limit tests. Node is needed for these tests only, not for Hugo builds.
KaTeX 0.19.1 is vendored in `static/vendor/katex/`, with its MIT license and
upstream provenance. Category names follow Zotero's official arXiv translator.

Publication uses the existing GitHub Pages workflow after approval of the local
preview. The separate paper recommendation process is not part of this page.
