"""Small browser UI for the GrowwCG Weekly Pulse prototype."""

PAGE_STYLE = """
<style>
:root{color-scheme:light;--ink:#17221e;--muted:#65716b;--line:#dce4df;--paper:#f5f8f6;--card:#fff;--green:#147d52;--green-soft:#e5f3eb;--amber:#99610b;--amber-soft:#fff5df;--red:#a43b37}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}a{color:var(--green)}a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible{outline:3px solid #6aa889;outline-offset:2px}.skip{position:absolute;left:-10000px;top:auto}.skip:focus{left:1rem;top:1rem;background:#fff;padding:.7rem;z-index:5}.topbar{background:#fff;border-bottom:1px solid var(--line);position:sticky;top:0;z-index:2}.nav{max-width:1180px;margin:auto;min-height:68px;padding:0 24px;display:flex;align-items:center;justify-content:space-between;gap:20px}.brand{font-size:1.2rem;font-weight:750;letter-spacing:-.04em;text-decoration:none;color:var(--ink)}.navlinks{display:flex;gap:20px;align-items:center}.navlinks a{text-decoration:none;color:var(--muted);font-size:.92rem}.navlinks a[aria-current=page]{color:var(--ink);font-weight:700}.wrap{max-width:1180px;margin:0 auto;padding:42px 24px 70px}.eyebrow{text-transform:uppercase;letter-spacing:.13em;color:var(--green);font-size:.72rem;font-weight:750}.hero{max-width:830px;margin-bottom:28px}.hero h1{font-size:clamp(2rem,4vw,3.4rem);line-height:1.08;letter-spacing:-.055em;margin:.45rem 0 1rem}.hero p{color:var(--muted);font-size:1.04rem;max-width:740px}.notice{border:1px solid #ead8ad;background:var(--amber-soft);color:#61450d;padding:12px 15px;border-radius:10px;font-size:.88rem;margin:20px 0}.grid{display:grid;gap:16px}.metrics{grid-template-columns:repeat(4,minmax(0,1fr));margin:24px 0}.card,.metric{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px}.metric span{display:block;color:var(--muted);font-size:.84rem}.metric strong{display:block;font-size:1.75rem;letter-spacing:-.04em;margin-top:3px}.layout{grid-template-columns:minmax(0,1.35fr) minmax(280px,.8fr);align-items:start}.card h2{margin:0 0 7px;font-size:1.2rem;letter-spacing:-.025em}.sub{color:var(--muted);font-size:.9rem;margin:0 0 18px}.issue{border-top:1px solid var(--line);padding:15px 0}.issue:first-child{border-top:0}.issue-head{display:flex;justify-content:space-between;gap:12px;align-items:center;font-weight:650}.issue-count{font-variant-numeric:tabular-nums;white-space:nowrap}.bar{height:7px;background:#edf1ee;border-radius:99px;margin:10px 0 7px;overflow:hidden}.bar i{display:block;height:100%;background:var(--green);border-radius:99px}.minor{font-size:.82rem;color:var(--muted)}.chip{display:inline-flex;align-items:center;border-radius:99px;padding:4px 9px;background:var(--green-soft);color:#235e43;font-size:.75rem;font-weight:650}.fee-list{list-style:none;padding:0;margin:0}.fee-list li{display:flex;justify-content:space-between;gap:16px;padding:11px 0;border-bottom:1px solid var(--line)}.fee-list li:last-child{border-bottom:0}.draft{width:100%;min-height:170px;border:1px solid var(--line);border-radius:9px;padding:12px;background:#fbfdfb;color:var(--ink);font:inherit;resize:vertical}.actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px}.button{border:1px solid var(--line);border-radius:8px;padding:9px 14px;background:#fff;color:var(--ink);font:inherit;font-weight:650;cursor:pointer}.button.primary{background:var(--green);color:white;border-color:var(--green)}.status{min-height:1.5em;margin:12px 0 0;font-size:.88rem;color:var(--green);font-weight:650}.pipeline{grid-template-columns:repeat(5,minmax(0,1fr));margin-top:16px}.step{border-top:2px solid #bad8c8;padding-top:12px}.step strong{display:block}.step span{font-size:.82rem;color:var(--muted)}.toolbar{display:grid;grid-template-columns:1fr 1fr 2fr auto;gap:10px;margin:20px 0}.field label{display:block;font-size:.8rem;color:var(--muted);margin:0 0 5px}.field input,.field select{width:100%;height:42px;border:1px solid var(--line);border-radius:8px;padding:0 10px;background:#fff;color:var(--ink);font:inherit}.review-list{display:grid;gap:11px}.review{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px}.review-meta{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-bottom:9px}.review-meta strong{font-size:.87rem}.review p{margin:0 0 10px;overflow-wrap:anywhere}.review-footer{display:flex;justify-content:space-between;gap:12px;font-size:.8rem;color:var(--muted)}.pagination{display:flex;align-items:center;justify-content:center;gap:14px;margin:20px 0}.empty{padding:30px;text-align:center;color:var(--muted)}.workflow{display:grid;gap:12px;counter-reset:phase}.workflow article{display:grid;grid-template-columns:48px 1fr;gap:12px;padding:17px;background:#fff;border:1px solid var(--line);border-radius:12px}.workflow article:before{counter-increment:phase;content:counter(phase);display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--green-soft);color:var(--green);font-weight:750}.workflow h2{margin:0 0 5px;font-size:1rem}.workflow p{margin:0;color:var(--muted);font-size:.92rem}.footer{border-top:1px solid var(--line);background:#fff;padding:19px 24px;color:var(--muted);font-size:.82rem}.footer-inner{max-width:1180px;margin:auto;display:flex;justify-content:space-between;gap:15px;flex-wrap:wrap}
@media(max-width:850px){.metrics{grid-template-columns:repeat(2,minmax(0,1fr))}.layout{grid-template-columns:1fr}.pipeline{grid-template-columns:repeat(2,minmax(0,1fr))}.toolbar{grid-template-columns:1fr 1fr}.toolbar .search{grid-column:span 2}}@media(max-width:540px){.nav{padding:0 16px;align-items:flex-start;flex-direction:column;justify-content:center;gap:5px}.navlinks{gap:14px;overflow:auto;max-width:100%;padding-bottom:8px}.wrap{padding:30px 16px 48px}.metrics{gap:9px}.metric,.card{padding:15px}.metric strong{font-size:1.45rem}.toolbar{grid-template-columns:1fr}.toolbar .search{grid-column:auto}.review-footer{flex-direction:column;gap:4px}}
.platform-grid{grid-template-columns:repeat(2,minmax(0,1fr));margin-top:14px}.platform-card{border:1px solid var(--line);border-radius:11px;padding:15px;background:#fbfdfb}.platform-card h3{margin:0 0 4px;font-size:1rem}.platform-stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin:12px 0}.platform-stat{padding:9px;border-radius:8px;background:#fff}.platform-stat span{display:block;color:var(--muted);font-size:.72rem}.platform-stat strong{font-variant-numeric:tabular-nums}.platform-issue{border-top:1px solid var(--line);padding:9px 0}.platform-issue:first-child{border-top:0}.platform-issue strong{display:block;font-size:.86rem}.platform-issue span{font-size:.77rem;color:var(--muted)}@media(max-width:700px){.platform-grid{grid-template-columns:1fr}}
</style>
"""

NAV = """
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><header class="nav">
  <a class="brand" href="/" aria-label="GrowwCG home">GrowwCG</a>
  <nav class="navlinks" aria-label="Main navigation">
    <a href="/" data-nav="pulse">Pulse</a>
    <a href="/reviews" data-nav="reviews">Reviews</a>
    <a href="/about" data-nav="about">How it works</a>
    <a href="/faq">M4 FAQ</a>
  </nav>
</header></div>
"""

FOOTER = """
<footer class="footer"><div class="footer-inner">
  <span>GrowwCG is an independent prototype; it is not affiliated with Groww.</span>
  <span>Local snapshot only · No reviews are sent to an AI service.</span>
</div></footer>
"""


def _page(title: str, current: str, content: str, script: str = "") -> str:
    nav = NAV.replace(f'data-nav="{current}"', f'data-nav="{current}" aria-current="page"')
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Independent review signals and weekly pulse prototype.">
<title>{title} · GrowwCG</title>{PAGE_STYLE}</head><body>{nav}
<main id="main" class="wrap">{content}</main>{FOOTER}<script>{script}</script></body></html>"""


PULSE_PAGE = _page(
    "Weekly Pulse",
    "pulse",
    """
<section class="hero">
  <div class="eyebrow">Customer feedback · Review snapshot</div>
  <h1>A weekly read on what customers are saying.</h1>
  <p>Explore recurring signals in the supplied public app-store review snapshot, then review an editable pulse draft before sharing.</p>
  <div id="coverage" class="chip" aria-live="polite">Loading snapshot…</div>
</section>
<div class="notice">Prototype limits: this page uses a local keyword-based analysis, not AI agents or live review collection. Counts are triage signals—not verified causes or representative customer sentiment. Draft approval is session-only; nothing is published or saved.</div>
<section class="grid metrics" aria-label="Review snapshot summary">
  <div class="metric"><span>Reviews in snapshot</span><strong id="metric-total">—</strong></div>
  <div class="metric"><span>Used in theme counts</span><strong id="metric-analyzed">—</strong></div>
  <div class="metric"><span>1–2★ reviews</span><strong id="metric-low">—</strong></div>
  <div class="metric"><span>Store sources</span><strong id="metric-platforms">—</strong></div>
</section>
<section class="card" aria-labelledby="platform-heading">
  <h2 id="platform-heading">Android and iOS, side by side</h2>
  <p class="sub">Both segments use the same snapshot window and inclusion rules. Rates use each platform’s own denominator; sample sizes are shown for context.</p>
  <div id="platform-segments" class="grid platform-grid" aria-live="polite"><p class="sub">Loading platform comparison…</p></div>
</section>
<div class="grid layout">
  <section class="card">
    <h2>Signals to review</h2>
    <p class="sub">Themes among low-rated reviews. Low ratings are a triage signal, not proof of cause.</p>
    <div id="issues" aria-live="polite"><p class="sub">Loading themes…</p></div>
  </section>
  <section class="card">
    <h2>Fee mentions</h2>
    <p class="sub">Keyword matches in included reviews. Mention counts do not establish confusion or an incorrect charge.</p>
    <ul class="fee-list" id="fees"><li>Loading fee mentions…</li></ul>
    <p class="minor">Verify any fee explanation against an official Groww page before publication.</p>
  </section>
</div>
<section class="card" style="margin-top:16px">
  <h2>Pulse draft</h2>
  <p class="sub">Generated deterministically from the counts above. Edit and inspect it before marking a decision.</p>
  <label for="draft" class="minor">Editable draft</label>
  <textarea class="draft" id="draft" aria-describedby="draft-note" disabled></textarea>
  <p id="draft-note" class="minor">No external document or email is created by these controls.</p>
  <div class="actions"><button class="button primary" id="approve" type="button" disabled>Approve draft</button><button class="button" id="reject" type="button" disabled>Request changes</button></div>
  <p class="status" id="approval-status" role="status" aria-live="polite"></p>
</section>
<section class="card" style="margin-top:16px">
  <h2>How this run works</h2>
  <p class="sub">The prototype mirrors the reference workflow layout while showing the real implementation status.</p>
  <div class="grid pipeline">
    <div class="step"><strong>Load snapshot</strong><span>Local CSV · code</span></div>
    <div class="step"><strong>Find themes</strong><span>Keyword rules · code</span></div>
    <div class="step"><strong>Write pulse</strong><span>Count-based template</span></div>
    <div class="step"><strong>Human review</strong><span>Browser session only</span></div>
    <div class="step"><strong>Publish</strong><span>Not connected</span></div>
  </div>
</section>
""",
    r"""
const number = value => new Intl.NumberFormat().format(value || 0);
const escapeText = value => String(value ?? "");
function setText(id, value) { document.getElementById(id).textContent = escapeText(value); }
function makeIssue(item, max) {
  const row = document.createElement("div");
  row.className = "issue";
  const head = document.createElement("div");
  head.className = "issue-head";
  const name = document.createElement("span");
  name.textContent = item.theme;
  const count = document.createElement("span");
  count.className = "issue-count";
  count.textContent = `${number(item.negative_count)} low-rated`;
  head.append(name, count);
  const bar = document.createElement("div");
  bar.className = "bar";
  const fill = document.createElement("i");
  fill.style.width = `${Math.max(3, Math.round(item.negative_count / max * 100))}%`;
  bar.append(fill);
  const note = document.createElement("div");
  note.className = "minor";
  note.textContent = `1–2★ share in this theme: ${item.negative_share_pct}% · ${number(item.review_count)} reviews total`;
  row.append(head, bar, note);
  return row;
}
function makePlatformCard(segment) {
  const card = document.createElement("article");
  card.className = "platform-card";
  const heading = document.createElement("h3");
  heading.textContent = segment.label;
  const range = document.createElement("p");
  range.className = "minor";
  range.textContent = `${segment.date_range.from || "Date unavailable"} — ${segment.date_range.to || "Date unavailable"}`;
  const stats = document.createElement("div");
  stats.className = "platform-stats";
  for (const [label, value] of [
    ["Snapshot", number(segment.dataset_reviews)],
    ["Analyzed", number(segment.analyzed_reviews)],
    ["1–2★ of rated", `${segment.low_star_share_pct}%`]
  ]) {
    const stat = document.createElement("div");
    stat.className = "platform-stat";
    const title = document.createElement("span");
    const numberValue = document.createElement("strong");
    title.textContent = label;
    numberValue.textContent = value;
    stat.append(title, numberValue);
    stats.append(stat);
  }
  const issues = document.createElement("div");
  if (segment.top_issues.length) {
    segment.top_issues.forEach(item => {
      const row = document.createElement("div");
      row.className = "platform-issue";
      const title = document.createElement("strong");
      const detail = document.createElement("span");
      title.textContent = item.theme;
      detail.textContent = `${number(item.negative_count)} 1–2★ · ${item.share_pct}% of analyzed reviews`;
      row.append(title, detail);
      issues.append(row);
    });
  } else {
    issues.textContent = "No low-rated themes in the analyzed set.";
  }
  card.append(heading, range, stats, issues);
  return card;
}
function pulseDraft(data) {
  const range = data.date_range.from && data.date_range.to
    ? `${data.date_range.from} to ${data.date_range.to}` : "an undated period";
  const topics = data.top_issues.length
    ? data.top_issues.map(item => `${item.theme} (${number(item.negative_count)} low-rated mentions)`).join("; ")
    : "no recurring low-rated themes were found";
  return `GrowwCG review pulse — ${range}\n\nThe local snapshot contains ${number(data.dataset_reviews)} public review records. ${number(data.analyzed_reviews)} met the prototype's minimum length and non-generic criteria for theme analysis. Among 1–2★ reviews, the leading keyword-classified themes were: ${topics}.\n\nFee-related keyword matches are shown separately and do not establish that a fee was misunderstood or incorrectly charged. This first-pass analysis is not representative customer research; verify examples and any fee details with a human reviewer before sharing.`;
}
async function loadPulse() {
  const response = await fetch("/api/pulse", {headers: {Accept: "application/json"}});
  if (!response.ok) throw new Error("Could not load the review snapshot.");
  const data = await response.json();
  const range = data.date_range.from && data.date_range.to
    ? `${data.date_range.from} — ${data.date_range.to}` : "Date range unavailable";
  setText("coverage", `${range} · ${number(data.dataset_reviews)} records`);
  setText("metric-total", number(data.dataset_reviews));
  setText("metric-analyzed", number(data.analyzed_reviews));
  const low = (data.rating_counts["1"] || 0) + (data.rating_counts["2"] || 0);
  setText("metric-low", number(low));
  setText("metric-platforms", number(Object.keys(data.platform_counts).length));

  const platformSegments = document.getElementById("platform-segments");
  platformSegments.replaceChildren();
  Object.values(data.platform_segments).forEach(segment => {
    platformSegments.append(makePlatformCard(segment));
  });

  const issues = document.getElementById("issues");
  issues.replaceChildren();
  if (data.top_issues.length) {
    const max = Math.max(...data.top_issues.map(item => item.negative_count), 1);
    data.top_issues.forEach(item => issues.append(makeIssue(item, max)));
  } else {
    issues.textContent = "No low-rated review themes could be determined from this snapshot.";
  }
  const fees = document.getElementById("fees");
  fees.replaceChildren();
  if (data.fee_mentions.length) {
    data.fee_mentions.forEach(item => {
      const li = document.createElement("li");
      const label = document.createElement("span");
      const count = document.createElement("strong");
      label.textContent = item.label;
      count.textContent = number(item.count);
      li.append(label, count);
      fees.append(li);
    });
  } else {
    const li = document.createElement("li");
    li.textContent = "No matching fee keywords in included reviews.";
    fees.append(li);
  }
  const draft = document.getElementById("draft");
  draft.value = pulseDraft(data);
  draft.disabled = false;
  document.getElementById("approve").disabled = false;
  document.getElementById("reject").disabled = false;
}
document.getElementById("approve").addEventListener("click", () => {
  setText("approval-status", "Marked approved in this browser session only. Nothing was saved or sent.");
});
document.getElementById("reject").addEventListener("click", () => {
  setText("approval-status", "Changes requested in this browser session only. Nothing was saved or sent.");
});
loadPulse().catch(error => {
  setText("coverage", error.message);
  document.getElementById("issues").textContent = "Review data is unavailable.";
  document.getElementById("fees").textContent = "Review data is unavailable.";
});
""",
)


REVIEWS_PAGE = _page(
    "Reviews",
    "reviews",
    """
<section class="hero">
  <div class="eyebrow">Review explorer · Local snapshot</div>
  <h1>Read the source reviews.</h1>
  <p>Search and filter the supplied public app-store review snapshot. Common identifiers are redacted before review text is returned to the page.</p>
</section>
<div class="notice">Search terms stay in this browser request and are not saved. Do not enter personal or account identifiers. The review text is user-generated content and may be inaccurate or offensive.</div>
<form class="toolbar" id="filters">
  <div class="field"><label for="source">Store</label><select id="source"><option value="">All stores</option><option>Google Play</option><option>Apple App Store</option></select></div>
  <div class="field"><label for="rating">Rating</label><select id="rating"><option value="">All ratings</option><option value="1">1 star</option><option value="2">2 stars</option><option value="3">3 stars</option><option value="4">4 stars</option><option value="5">5 stars</option></select></div>
  <div class="field search"><label for="query">Search review text</label><input id="query" type="search" maxlength="80" autocomplete="off" placeholder="Search a phrase"></div>
  <div class="field"><label aria-hidden="true">&nbsp;</label><button class="button primary" type="submit">Search</button></div>
</form>
<p id="result-count" class="sub" aria-live="polite">Loading reviews…</p>
<div id="review-list" class="review-list" aria-live="polite"></div>
<div class="pagination"><button class="button" id="previous" type="button" disabled>Previous</button><span id="page-label" class="minor">Page 1</span><button class="button" id="next" type="button" disabled>Next</button></div>
""",
    r"""
let currentPage = 1;
let totalPages = 1;
const pageSize = 20;
const filters = document.getElementById("filters");
const searchButton = filters.querySelector('button[type="submit"]');
function safeStoreUrl(value) {
  try {
    const url = new URL(value);
    if (url.protocol === "https:" && ["play.google.com", "apps.apple.com"].includes(url.hostname)) return url.href;
  } catch (_) {}
  return "";
}
function makeReview(item) {
  const card = document.createElement("article");
  card.className = "review";
  const meta = document.createElement("div");
  meta.className = "review-meta";
  const rating = document.createElement("strong");
  rating.textContent = item.rating ? `${item.rating}★` : "Rating unavailable";
  const platform = document.createElement("span");
  platform.className = "chip";
  platform.textContent = item.platform;
  const theme = document.createElement("span");
  theme.className = "minor";
  theme.textContent = item.theme;
  meta.append(rating, platform, theme);
  const text = document.createElement("p");
  text.textContent = item.text || "(No review text)";
  const footer = document.createElement("div");
  footer.className = "review-footer";
  const date = document.createElement("span");
  date.textContent = item.date || "Date unavailable";
  const fee = document.createElement("span");
  fee.textContent = item.fee_mentions.length ? `Fee terms: ${item.fee_mentions.join(", ")}` : "";
  footer.append(date, fee);
  card.append(meta, text, footer);
  const href = safeStoreUrl(item.source_url);
  if (href) {
    const link = document.createElement("a");
    link.href = href;
    link.target = "_blank";
    link.rel = "noopener noreferrer";
    link.textContent = "Open app-store listing";
    link.className = "minor";
    card.append(link);
  }
  return card;
}
async function loadReviews() {
  searchButton.disabled = true;
  try {
    const response = await fetch("/api/reviews", {
      method: "POST",
      headers: {Accept: "application/json", "Content-Type": "application/json"},
      body: JSON.stringify({
        source: document.getElementById("source").value,
        rating: document.getElementById("rating").value || null,
        query: document.getElementById("query").value.trim(),
        page: currentPage,
        page_size: pageSize
      })
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || "Could not load reviews.");
    const list = document.getElementById("review-list");
    list.replaceChildren();
    data.items.forEach(item => list.append(makeReview(item)));
    if (!data.items.length) {
      const empty = document.createElement("p");
      empty.className = "empty";
      empty.textContent = "No reviews match these filters.";
      list.append(empty);
    }
    totalPages = Math.max(data.pages, 1);
    document.getElementById("result-count").textContent = `${new Intl.NumberFormat().format(data.total)} matching reviews`;
    document.getElementById("page-label").textContent = `Page ${data.page} of ${totalPages}`;
    document.getElementById("previous").disabled = data.page <= 1;
    document.getElementById("next").disabled = data.page >= totalPages;
  } catch (error) {
    document.getElementById("result-count").textContent = error.message;
    document.getElementById("review-list").replaceChildren();
  } finally {
    searchButton.disabled = false;
  }
}
filters.addEventListener("submit", event => { event.preventDefault(); currentPage = 1; loadReviews(); });
document.getElementById("previous").addEventListener("click", () => { if (currentPage > 1) { currentPage -= 1; loadReviews(); } });
document.getElementById("next").addEventListener("click", () => { if (currentPage < totalPages) { currentPage += 1; loadReviews(); } });
loadReviews();
""",
)


ABOUT_PAGE = _page(
    "How it works",
    "about",
    """
<section class="hero">
  <div class="eyebrow">Method and implementation status</div>
  <h1>From public reviews to a reviewable pulse.</h1>
  <p>GrowwCG is an independent prototype inspired by a human-reviewed weekly feedback workflow. The current build is intentionally honest about what is and is not automated.</p>
</section>
<div class="workflow">
  <article><div><h2>Load the supplied snapshot</h2><p>The app reads <code>data/groww_reviews.csv</code> locally. It does not collect new app-store reviews or crawl the web.</p></div></article>
  <article><div><h2>Screen and classify</h2><p>Reviews shorter than four words and exact generic praise are excluded from theme counts. Remaining text is classified with explicit keyword rules; the rules are not semantic clustering.</p></div></article>
  <article><div><h2>Count fee mentions</h2><p>Fee-related terms are counted as mentions only. They do not prove a user misunderstood a fee or that a charge was incorrect.</p></div></article>
  <article><div><h2>Draft a pulse</h2><p>A deterministic template turns aggregate counts into editable copy. No review text is sent to an LLM, and no LLM agent is connected in this prototype.</p></div></article>
  <article><div><h2>Human decision</h2><p>Approve and request-changes buttons demonstrate the review gate in the current browser session. They do not save or publish content.</p></div></article>
  <article><div><h2>Publishing integrations</h2><p>Google Docs, email, MCP, authentication, and persistent approvals are not configured. No email is sent and no external action is taken.</p></div></article>
</div>
<div class="notice">Review coverage and counts come from the checked-in sample snapshot. They are not live metrics; use the Pulse page to see the date range detected from the data.</div>
""",
)
