Reality Check Engine

Reality Check Engine traces a claim back to published sources and shows the exact wording it finds.

Enter a claim, and optionally add up to three article URLs you want included in the check. The app then builds an evidence trail, verifies every quotation against the saved page text, and shows a timeline of where the claim appears.

How it works
Six steps from claim to evidence
Step	What happens
1. Prepare the search	The app searches for the original claim. Gemini can also suggest a shorter query that corrects obvious typos or uses alternate names, while preserving the claim's meaning.
2. Build the evidence ledger	TinyFish finds and fetches public pages, including any article URLs you supply. The app saves the page text locally and records the source URL and publication date when available.
3. Trace citations	Gemini looks for links that could lead to a firsthand announcement, report, or statement. The app follows up to three relevant links found on the fetched pages.
4. Verify quotations	Gemini selects passages from the saved pages. Python checks that every displayed quote appears in the saved text and discards selections it cannot verify.
5. Compare the wording	Gemini labels each verified excerpt Matches, Rounded, Changed, Misquoted, or Unclear. The app also reports whether the evidence identifies a candidate original source.
6. Show the timeline	The results highlight the earliest dated match found and show each verified quote with its source link. The saved-page timeline also lists pages that produced no verified excerpt. You can download the report as JSON.
Understanding the results
Wording labels
Label	Meaning
Matches	The excerpt supports the claim as worded.
Rounded	The excerpt supports the claim, but numbers or details are rounded or simplified.
Changed	The excerpt differs from the claim in a meaningful detail.
Misquoted	The claim attributes wording to the source that the source does not contain.
Unclear	The excerpt is related, but the evidence is not enough to judge the wording.
Earliest dated match found

This is the earliest publication date among the retrieved pages that have a verified Matches or Rounded excerpt.

When the evidence cannot establish who first published the claim, the app displays No original source found.

Output
Every displayed quote is verified against the locally saved page text. Selections that cannot be verified are discarded.
Each verified quote is shown with its source link.
The saved-page timeline also lists pages that produced no verified excerpt.
The full report can be downloaded as JSON.
Limitations
The earliest dated match reflects only the pages the app retrieved. An earlier publication may exist outside those pages.
Publication dates are recorded only when the page provides them.
Citation tracing follows at most three relevant links found on the fetched pages.


<img width="1872" height="861" alt="image" src="https://github.com/user-attachments/assets/583ab684-7a64-45b2-9be0-24e7973d975d" />

<img width="1815" height="852" alt="image" src="https://github.com/user-attachments/assets/a7842bed-bde0-420c-bf06-3e8592c88876" />

<img width="1842" height="811" alt="image" src="https://github.com/user-attachments/assets/1d794755-d747-487d-ae0c-898663c05a4c" />

<img width="1825" height="853" alt="image" src="https://github.com/user-attachments/assets/c029a553-5417-43b2-84de-162ef46a93c4" />
