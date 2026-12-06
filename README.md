# Reality Check Engine

Run locally from PowerShell with Python 3.11 or newer.

    py -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1 --server.port 3000

Open http://localhost:3000 and choose **Run sample** for a saved NASA excerpt that demonstrates the **Rounded** flag.

For live claims, copy .env.example to .env and set GEMINI_API_KEY and TINYFISH_API_KEY. GEMINI_MODEL is optional. Choose **Verify claim** to search with the original claim and, when useful, a cleaned-up query proposed by Gemini. TinyFish fetches up to five results per query, with duplicate URLs removed, and follows up to three citation links proposed by Gemini. Evidence is checked against the original claim.

The app saves fetched Markdown under snapshots/ and displays excerpts copied from those saved files. Matching allows whitespace differences in proposals and preserves the saved whitespace in displayed quotes. The JSON export includes snapshot paths. Gemini assesses how each passage compares with the claim and proposes any candidate original source using the verified evidence. The app displays **No original source found** when the evidence falls short.
Results list dated evidence in publication order. The earliest dated match is based on publication dates returned by TinyFish. An undated match can precede a dated result, and pages outside the search may be earlier. The candidate original source requires evidence of firsthand publication or explicit attribution.

To guarantee a fetch attempt for a particular article, add up to three public URLs in the optional Article URLs field. The Saved page timeline lists retrieved pages by publication date and shows which supplied URLs did not return readable text.
