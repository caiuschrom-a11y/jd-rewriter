"""Rewrite a job description."""

from __future__ import annotations

import json
from dataclasses import dataclass

from openai import OpenAI
from tenacity import retry, stop_after_attempt, wait_exponential

DEFAULT_BASE_URL = "http://localhost:11434/v1"
DEFAULT_MODEL = "qwen3-30b"


@dataclass
class RewrittenJD:
    rewritten: str
    issues_fixed: list[str]      # what we removed/fixed
    flesch_reading_ease: float | None


PROMPT = """You rewrite job descriptions for inclusivity, brevity, applicant appeal.

Output STRICT JSON:
{
  "rewritten": "the new JD",
  "issues_fixed": ["specific things you fixed"],
  "flesch_reading_ease": float or null
}

What to fix:
- Gendered or biased language ("rockstar", "ninja", "guru", "aggressive")
- Pre-disqualifying lists ("must have 10+ years"; lower if irrelevant)
- Redundant boilerplate ("strong communication skills" appears in 99%)
- Salary range opacity (if present, keep it; if not, suggest adding)
- Acronyms without expansion
- Any "X+ years experience" with no rationale

What to keep:
- Real differentiators (specific tooling, specific outcomes)
- Compensation if disclosed
- Required certifications (compliance/regulatory)

Length: aim for 250-450 words.
"""


@retry(stop=stop_after_attempt(2), wait=wait_exponential(min=1, max=4))
def rewrite(*, jd_text: str, role_level: str = "mid",
             company_voice: str = "", client: OpenAI | None = None) -> RewrittenJD:
    c = client or OpenAI(base_url=DEFAULT_BASE_URL, api_key="lm-studio")
    user = f"""Role level: {role_level}
Company voice: {company_voice or '(neutral professional)'}

Original JD:
{jd_text[:8000]}"""

    resp = c.chat.completions.create(
        model=DEFAULT_MODEL,
        messages=[{"role": "system", "content": PROMPT}, {"role": "user", "content": user}],
        max_tokens=3000, temperature=0.3,
        response_format={"type": "json_object"},
    )
    text = (resp.choices[0].message.content or "").strip()
    if text.startswith("```"):
        text = text.strip("`").lstrip("json").strip()
    data = json.loads(text)
    return RewrittenJD(
        rewritten=str(data.get("rewritten", "")),
        issues_fixed=list(data.get("issues_fixed", []) or []),
        flesch_reading_ease=data.get("flesch_reading_ease"),
    )
