"""
TalentLens AI – Gemini AI Analysis Module
Sends talent scores to Google Gemini API and returns rich AI-generated insights.
"""

import os
import json
from typing import Dict, Optional

import google.generativeai as genai


def _get_api_key() -> Optional[str]:
    """Retrieve the Gemini API key from environment variables."""
    key = os.getenv("GEMINI_API_KEY", "").strip()
    return key if key else None


def _build_prompt(scores: Dict[str, float], top_career: str) -> str:
    """
    Construct the Gemini prompt from talent scores.

    Args:
        scores:      Domain name → percentage score.
        top_career:  The highest-matching career title.

    Returns:
        Formatted prompt string.
    """
    score_lines = "\n".join(
        f"  - {domain}: {score:.1f}%" for domain, score in scores.items()
    )

    prompt = f"""
You are TalentLens AI, an expert career counsellor and personal development coach.

A user has completed the TalentLens talent assessment. Here are their scores:

{score_lines}

Their top career match is: **{top_career}**

Please provide a comprehensive, encouraging, and deeply personalised analysis in the following structured format.
Use rich Markdown with emojis. Be specific — reference the actual scores in your analysis.

---

## 🌟 Hidden Strengths

Identify 3–4 non-obvious strengths implied by the score pattern. Go beyond the obvious top score.
Explain *why* the combination of scores reveals these hidden strengths.

---

## 🧬 Personality Traits

Based on the scores, describe 4–5 dominant personality traits this person likely exhibits.
Include both cognitive and behavioural traits. Make it feel like a personalised personality reading.

---

## 📈 Areas of Improvement

Highlight 3 specific areas to develop, referencing the lower-scoring domains.
Provide **practical, actionable micro-habits** for each area (not generic advice).

---

## 💡 Motivational Insight

Write a powerful, personalised motivational paragraph (5–7 sentences) that speaks directly to this person's unique talent fingerprint.
Reference their specific strengths and the career path ahead. Make it inspiring and authentic.

---

## 🎯 One Bold Challenge

Give one specific 30-day challenge that will rapidly accelerate their growth based on their profile.

---
Keep the total response under 800 words. Be warm, professional, and specific.
"""
    return prompt.strip()


def get_ai_analysis(
    scores: Dict[str, float],
    top_career: str,
) -> str:
    """
    Send talent scores to Gemini and return the AI-generated analysis as Markdown.

    Args:
        scores:      Domain name → percentage score.
        top_career:  The highest-matching career title.

    Returns:
        Markdown string with the full AI analysis,
        or a fallback message if the API is unavailable.
    """
    api_key = _get_api_key()

    if not api_key:
        return _fallback_analysis(scores, top_career)

    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel(
            model_name="gemini-1.5-flash",
            generation_config=genai.GenerationConfig(
                temperature=0.8,
                top_p=0.95,
                max_output_tokens=1200,
            ),
        )
        prompt = _build_prompt(scores, top_career)
        response = model.generate_content(prompt)
        return response.text

    except Exception as exc:
        return (
            f"> ⚠️ **Gemini API Error:** {str(exc)}\n\n"
            + _fallback_analysis(scores, top_career)
        )


def _fallback_analysis(scores: Dict[str, float], top_career: str) -> str:
    """
    Return a rule-based analysis when Gemini API is unavailable.

    Args:
        scores:      Domain name → percentage score.
        top_career:  The highest-matching career title.

    Returns:
        Markdown string with a static but personalised analysis.
    """
    sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    top_domain, top_score = sorted_scores[0]
    second_domain, _ = sorted_scores[1]
    weak_domain, weak_score = sorted_scores[-1]

    return f"""
## 🌟 Hidden Strengths

Your talent fingerprint reveals a powerful combination of **{top_domain}** ({top_score:.0f}%) and
**{second_domain}** that is rarer than it appears. Most people develop one or the other — you show
both. This dual strength suggests you can both *conceive ideas* and *execute them systematically*,
a trait shared by the most successful innovators and leaders.

---

## 🧬 Personality Traits

Based on your score profile, you likely exhibit:

- **🔍 Inquisitive Mindset** – You naturally question assumptions and seek deeper understanding.
- **⚡ Results-Oriented** – You prefer action over prolonged deliberation.
- **🤝 Collaborative Instinct** – Your balance of scores suggests you work well in teams.
- **🎯 Goal-Focused** – Once committed to a direction, you pursue it with conviction.
- **🌱 Growth-Oriented** – Your willingness to self-assess shows intellectual humility.

---

## 📈 Areas of Improvement

**1. Strengthen {weak_domain} ({weak_score:.0f}%)**
> *Micro-habit:* Spend 15 minutes daily on targeted practice. For example, journal your thoughts
to build analytical habits, or join a speaking club to boost communication skills.

**2. Broaden Cross-Domain Thinking**
> *Micro-habit:* Each week, read one article from a discipline outside your comfort zone and
write one sentence connecting it to your primary strength.

**3. Build Consistent Learning Habits**
> *Micro-habit:* Block a 45-minute "deep work" session every morning before checking messages.
Compound consistency beats sporadic bursts of effort.

---

## 💡 Motivational Insight

Your talent profile paints the picture of someone at the beginning of an exciting journey. You have
a genuine foundation in **{top_domain}** that sets you apart — this is not just a score, it reflects
the way your mind naturally operates. The path toward **{top_career}** is well-aligned with who you
are today, and with intentional growth, you have everything needed to become exceptional in this field.
Embrace the process, trust your unique combination of strengths, and remember: every expert was once
exactly where you are now. The only thing between you and your potential is consistent, purposeful action.

---

## 🎯 One Bold Challenge

**30-Day Challenge:** Dedicate 30 minutes every day to a hands-on project in the **{top_career}** domain.
Build something small but real — a prototype, a mini-course, a blog post, or a side project.
Share your progress publicly (GitHub, LinkedIn, or a portfolio). By Day 30 you will have more
real-world experience and confidence than 90% of people who only plan.

---
> 💡 *Add your GEMINI_API_KEY to the `.env` file to unlock personalised AI-powered insights.*
"""
