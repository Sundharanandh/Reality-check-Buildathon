import json
import os

import streamlit as st
import requests
from dotenv import load_dotenv
from google.genai import errors as gemini_errors

from engine import Engine, NO_ORIGINAL, ROOT, safe_url, sample_report

load_dotenv(ROOT / ".env", override=True)

st.set_page_config(page_title="Reality Check Engine", layout="wide")
st.title("Reality Check Engine")
st.write("Trace a claim to its sources and compare it with the wording on each page.")

with st.form("claim_form"):
    claim = st.text_area("Claim", placeholder="Paste a statement to verify", max_chars=2000)
    links = st.text_area("Article URLs (optional)", placeholder="One public URL per line, up to 3", max_chars=6000)
    verify = st.form_submit_button("Verify claim", type="primary")
sample = st.button("Run sample")

if sample:
    st.session_state.report = sample_report()
    st.session_state.sample = True
if verify:
    st.session_state.pop("report", None)
    source_urls = list(dict.fromkeys(links.split()))
    if not claim.strip():
        st.warning("Enter a claim first.")
    elif len(source_urls) > 3 or any(not safe_url(url) for url in source_urls):
        st.warning("Enter up to three complete HTTP or HTTPS article URLs.")
    elif not all(os.getenv(key) for key in ("GEMINI_API_KEY", "TINYFISH_API_KEY")):
        st.error("Set GEMINI_API_KEY and TINYFISH_API_KEY in the local .env file to check a live claim.")
    else:
        with st.status("Checking the live web") as status:
            try:
                st.session_state.report = Engine().run(claim.strip(), st.write, source_urls=source_urls)
                st.session_state.sample = False
                status.update(label="Verification complete", state="complete")
            except Exception as error:
                status.update(label="Verification failed", state="error")
                response = getattr(error, "response", None)
                code = getattr(response, "status_code", None) or getattr(error, "code", None)
                detail = f" (HTTP {code})" if isinstance(code, int) else ""
                if code == 503 and isinstance(error, gemini_errors.ServerError):
                    st.error("Gemini is temporarily unavailable (HTTP 503) after three attempts. Try verifying again shortly.")
                elif code == 503 and isinstance(error, requests.HTTPError):
                    st.error("TinyFish is temporarily unavailable (HTTP 503). Try verifying again shortly.")
                else:
                    st.error(f"{type(error).__name__}{detail}. Check API access, model settings, and network.")

if report := st.session_state.get("report"):
    st.divider()
    if st.session_state.sample:
        st.caption("Offline sample using a saved NASA excerpt.")
    st.subheader("Claim checked")
    st.text(report["claim"])
    st.subheader("Earliest dated match found")
    earliest_sources = report.get("earliest_sources", [])
    if earliest_sources:
        st.text(earliest_sources[0]["published_date"])
        for source in earliest_sources:
            st.link_button(f"Open {source['title']}", source["url"])
    elif any(source["label"] in ("Matches", "Rounded") for source in report["evidence"]):
        st.write("The matching pages had no usable publication dates.")
    else:
        st.write("No matching passage was verified.")
    if undated := report.get("undated_matches", 0):
        st.caption(f"{undated} matching sources have an unknown publication date.")
    if report["original_url"]:
        st.link_button("Open candidate original source", report["original_url"])
    else:
        st.caption(f"{NO_ORIGINAL}. The evidence did not establish who first published the claim.")
    st.caption(
        f"{len(report['pages'])} pages saved · {len(report['evidence'])} verified excerpts · "
        f"{report['rejected']} proposed excerpts rejected"
    )
    if not report["evidence"]:
        st.write("No relevant excerpt could be verified against the saved pages.")
    if report["pages"] or report.get("unfetched_urls"):
        with st.expander("Saved page timeline"):
            st.caption("Only verified Matches and Rounded excerpts count toward the earliest dated match.")
            labels_by_snapshot = {}
            for source in report["evidence"]:
                labels_by_snapshot.setdefault(source["snapshot"], set()).add(source["label"])
            pages = sorted(
                report["pages"],
                key=lambda page: (not page["published_date"], page["published_date"]),
            )
            for page in pages:
                st.link_button(page.get("title") or page["url"], page["url"])
                labels = ", ".join(sorted(labels_by_snapshot.get(page["snapshot"], set())))
                st.caption(f"{page['published_date'] or 'Publication date unknown'} · {labels or 'No verified excerpt'}")
            if report.get("unfetched_urls"):
                st.write("Supplied URLs that did not return readable page text")
                for url in report["unfetched_urls"]:
                    st.text(url)
    for source in report["evidence"]:
        with st.container(border=True):
            st.text(source["title"])
            st.caption(source.get("published_date") or "Publication date unknown")
            st.write(source["label"])
            st.text(source["quote"])
            st.link_button("Open source", source["url"])
            if source["cites_url"]:
                st.link_button("Open cited source", source["cites_url"])
            st.caption(source["snapshot"])
    st.download_button(
        "Download evidence JSON", json.dumps(report, indent=2, ensure_ascii=False),
        file_name="evidence.json", mime="application/json",
    )
