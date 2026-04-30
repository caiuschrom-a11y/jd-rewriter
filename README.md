# jd-rewriter

Rewrite job descriptions for inclusivity, brevity, applicant appeal.
Removes biased language ("rockstar", "ninja"), pre-disqualifiers, and
boilerplate.

## Pricing
- $9/JD one-shot
- $99/mo unlimited (in-house recruiters)
- $499/mo agency tier (up to 25 client orgs)

## Run

```powershell
cd C:\openclaw-products\jd-rewriter
python -m venv .venv
.\.venv\Scripts\activate
pip install -e .

jdrewrite fix old-jd.md --level senior --voice "warm, technical, mission-driven" --out new-jd.md
```
