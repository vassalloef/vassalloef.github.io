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
these overrides add no towns
and do not alter the original transcription.
The impossible Codutti parent link and the disputed Metica parent link are
excluded from display. Research files are outside Hugo's published content.

Run `python3 scripts/import_maternal_familysearch.py` to regenerate the maternal
text and website data, or add `--check` to verify synchronization. Both importers
work offline, leave FamilySearch untouched, and preserve the other branches.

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
