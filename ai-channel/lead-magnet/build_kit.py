"""Builds the AI Side Hustle Starter Kit (Markdown + print-ready HTML).

Run:  python3 build_kit.py      -> writes STARTER_KIT.md and starter_kit.html
Then: node render.js            -> writes AI_Side_Hustle_Starter_Kit.pdf and thumbnail.png
"""
from html import escape
from pathlib import Path

HERE = Path(__file__).parent

TITLE = "AI Side Hustle Starter Kit"
SUBTITLE = "40 prompts + a one-weekend launch plan"

INTRO = (
    "This kit holds every prompt from the Show The Receipt video \"I Made and Listed a Digital Product "
    "With AI in One Weekend\". Replace anything in [square brackets] with your own details. "
    "Prompts work in any capable AI chat assistant. Always check the output: AI is a fast "
    "first-draft machine, not a source of facts."
)

SECTIONS = [
    ("1. Find an Idea People Will Pay For", [
        ("Personal idea generator",
         "I want to create a simple digital product I can sell online.\n"
         "About me: [your job], [2–3 hobbies], [things people ask me for help with].\n"
         "Give me 10 product ideas that:\n"
         "- solve one specific, painful problem for a specific type of person\n"
         "- can be built in one weekend with AI + Canva/Google Docs\n"
         "- someone would plausibly pay $5–$20 for\n"
         "For each: the buyer, the problem, the product format, and why they'd pay instead of Googling it."),
        ("Skeptical validation",
         "Act as a skeptical buyer and a market researcher.\n"
         "Idea: [your idea]. Buyer: [who].\n"
         "1) List 5 reasons this buyer would NOT pay for it.\n"
         "2) List 5 places this buyer already hangs out online.\n"
         "3) Suggest 5 search phrases they would type when they have this problem.\n"
         "4) Rate demand 1–10 and tell me how to make the idea more specific."),
        ("Niche it down",
         "My product idea is: [idea]. It feels too broad.\n"
         "Give me 8 narrower versions, each aimed at one specific person in one specific situation "
         "(e.g. 'budget planner' → 'budget planner for first-year nurses paid bi-weekly'). "
         "Rank them by how urgent the problem is."),
        ("Pain-point miner",
         "Here are real comments/questions from my target buyers: [paste 10–30 comments, with names removed].\n"
         "Group them into themes. For each theme: the underlying problem, the exact words people use, "
         "and a product that would solve it."),
        ("Competitor gap finder",
         "Here are descriptions and reviews of 3 competing products: [paste].\n"
         "What do buyers praise? What do they complain about? What is missing that I could include "
         "to make a clearly better product at a similar price?"),
        ("Format chooser",
         "For the problem '[problem]' and buyer '[buyer]', compare these formats: PDF guide, "
         "checklist, Notion template, Google Sheets tool, Canva template, prompt pack, mini video course. "
         "Score each on: value to buyer, build time for a beginner, perceived price. Recommend one."),
    ]),
    ("2. Build the Product (Outline → Draft → Edit)", [
        ("Promise statement",
         "Write 5 one-sentence promises for my product: '[product]' for [buyer].\n"
         "Format: 'After using this, you will be able to [specific result] in [time], without [pain].' "
         "Keep them realistic; no income or guaranteed-results claims."),
        ("Title brainstorm",
         "Give me 15 title options for a [format] that helps [buyer] [result]. "
         "Mix plain/descriptive, outcome-led and curiosity titles. Max 6 words each."),
        ("Outline (pass 1)",
         "Create a detailed outline for a [format] called \"[working title]\" for [buyer].\n"
         "Goal: after using it they can [specific result].\n"
         "Include sections, what each contains, and one quick win they get in the first 10 minutes.\n"
         "Keep it short enough to finish in one sitting."),
        ("Section draft (pass 2)",
         "Using this outline: [paste outline], write section [N]: '[section name]'.\n"
         "Audience: complete beginners. Use short paragraphs, numbered steps and one concrete example. "
         "Leave a marker [MY STORY] where a personal example from me would help."),
        ("Make it actionable",
         "Turn this section into a checklist or worksheet the reader fills in: [paste section]. "
         "Every item should start with a verb and take under 10 minutes."),
        ("Editor (pass 3)",
         "You are a ruthless editor. Here is my product draft: [paste].\n"
         "Cut anything vague, repeated, or obvious. Flag every claim I can't back up.\n"
         "Make every instruction something a beginner can do in under 5 minutes.\n"
         "Return the edited version plus a list of what you changed and why."),
        ("Beginner test",
         "Read this as a total beginner who is tired and distracted: [paste]. "
         "Where would you get stuck, confused or bored? List each spot and suggest a fix."),
        ("Bonus builder",
         "Suggest 5 small bonuses I can add to '[product]' in under an hour each "
         "(templates, examples, swipe files, cheat sheets) that make it feel more complete."),
    ]),
    ("3. Design It", [
        ("Cover brief",
         "Write a design brief for the cover of '[product title]' for [buyer]: mood, 2–3 colours "
         "(with hex codes), font style, one main visual idea and the subtitle text. "
         "It must be readable as a small thumbnail."),
        ("AI image prompt (backgrounds only)",
         "Write 3 prompts for an AI image generator to create an abstract, text-free background for a "
         "product cover about [topic], in [colour palette], minimal, high contrast, no logos, "
         "no real people, no artist names."),
    ]),
    ("4. Write the Listing", [
        ("Product listing",
         "Write a product listing for \"[product name]\" for [buyer].\n"
         "Structure: a headline promising one specific outcome; 3 short bullet \"after\" statements;\n"
         "\"What's inside\" list; \"Who it's NOT for\" (1 line); a simple FAQ (3 questions).\n"
         "Tone: plain, honest, no hype, no income claims. Under 250 words."),
        ("SEO title and tags",
         "Suggest a listing title (under 140 characters) and 13 search tags for '[product]' on "
         "[marketplace], based on phrases [buyer] would actually search. Avoid trademarked terms."),
        ("Objection crusher FAQ",
         "List the 6 most likely objections a [buyer] has before buying '[product]' at $[price], "
         "and write an honest 1–2 sentence answer to each. If an objection is valid, say who should not buy."),
        ("Price check",
         "Here are prices of similar products: [list]. My product includes: [contents]. "
         "Suggest a launch price and a regular price with reasoning. Assume I'm a new seller with no reviews."),
        ("Mock-up captions",
         "Write short captions (max 8 words) for 5 listing images: cover, what's inside, example page, "
         "who it's for, and bonus. Make each one benefit-led."),
        ("Thank-you page",
         "Write a short thank-you message buyers see after purchase: how to access the files, "
         "the first thing to do in the next 10 minutes, and how to contact me for help."),
    ]),
    ("5. Launch Without Spamming", [
        ("Where my buyers are",
         "List 15 specific online places (subreddits, forums, groups, hashtags, newsletters, YouTube niches) "
         "where [buyer] discusses [problem]. Note each place's likely self-promotion rules."),
        ("Value-first post",
         "Write a helpful post for [community] that teaches one useful tip from my product about [topic]. "
         "It must be valuable even if nobody clicks. Mention the product in one honest line at the end, "
         "only if the community allows it."),
        ("Launch posts",
         "Write 5 launch posts for [product] aimed at [buyer], one for each of:\n"
         "[platform 1], [platform 2], [platform 3], [platform 4], [platform 5].\n"
         "Each post must give real value on its own (a tip or mini-lesson) and mention the product\n"
         "only at the end. Follow each community's self-promotion rules."),
        ("Short-form video scripts",
         "Write 3 vertical-video scripts (under 40 seconds) showing one tip from '[product]'. "
         "Each: a hook in the first 2 seconds, the tip shown step by step, a soft CTA."),
        ("Friends & family message",
         "Write a short, non-awkward message telling friends I launched '[product]'. "
         "Ask them to share it with one person it would help, rather than to buy it."),
        ("Launch email",
         "Write a 3-email launch sequence for my list: (1) the story of why I made it, "
         "(2) one free lesson from it, (3) a last reminder before the launch price ends. Plain tone."),
        ("Collaboration pitch",
         "Write a short, personal pitch to [type of creator/newsletter] offering a free copy of "
         "'[product]' and a useful guest tip for their audience. No pressure, no fake flattery."),
        ("7-day content plan",
         "Make a 7-day posting plan to promote '[product]' with 1 post per day across [platforms]. "
         "Mix: tip, behind-the-scenes, result/example, question, story. Only one direct ask in 7 days."),
    ]),
    ("6. Serve Customers & Track Numbers", [
        ("Support replies",
         "Write friendly reply templates for: file won't open, refund request, 'is this right for me?', "
         "and feature request. Keep each under 80 words."),
        ("Review request",
         "Write a short follow-up email sent 5 days after purchase that asks how it's going, "
         "offers help, and asks for an honest review if it helped."),
        ("Weekly numbers check",
         "Here are this week's numbers: views [x], clicks [x], sales/sign-ups [x], refunds [x], hours spent [x], "
         "money spent [x]. Calculate conversion rates and my effective hourly rate, then suggest the "
         "single change most likely to improve results next week."),
        ("Feedback to fixes",
         "Here is buyer feedback: [paste]. Turn it into a prioritised list of improvements for version 2, "
         "marking each as quick fix / medium / big."),
        ("Policy check",
         "I plan to sell '[product]' on [marketplace]. List what I should check in its rules about "
         "AI-generated content, disclosures, copyright and prohibited items, then remind me to "
         "verify each point on the official policy page."),
        ("Receipt",
         "Turn these numbers into a simple 'receipt' summary: time spent, money spent, revenue, "
         "effective hourly rate, and a KEEP / IMPROVE / KILL verdict with one-sentence reasoning: [numbers]."),
    ]),
    ("7. Grow It", [
        ("Product ladder",
         "My first product is '[product]' at $[price]. Suggest a free lead magnet, a $25–$50 product and "
         "a $100+ offer for the same buyer that naturally follow from it."),
        ("Bundle idea",
         "I have these products: [list]. Suggest 2 bundles with names, contents and prices "
         "that feel like a clear deal without devaluing the single products."),
        ("Next 10 products",
         "Based on these buyer questions and reviews: [paste], suggest 10 follow-up products, "
         "ranked by demand signal and build time."),
        ("Turn it into a service",
         "How could I offer '[product]' as a done-for-you or done-with-you service for [buyer]? "
         "Give 3 packages with scope, delivery time and a fair starting price."),
    ]),
]

WEEKEND_PLAN = [
    ("Friday evening (1 h)", "Prompts 1–3. Pick ONE idea. Do the 5-minute search check (YouTube, Etsy, Gumroad, Reddit)."),
    ("Saturday morning (2 h)", "Prompts 7–10. Outline and draft. Add your own examples where it says [MY STORY]."),
    ("Saturday afternoon (1.5 h)", "Prompts 12–13. Edit, then test every step yourself. Delete what doesn't work."),
    ("Sunday morning (1.5 h)", "Prompts 15–16. Cover + 3 listing images in Canva. Export the PDF."),
    ("Sunday afternoon (1 h)", "Prompts 17–20. Write the listing, set the price, publish. Check the download link works."),
    ("Sunday evening (30 min)", "Prompts 24, 25 and 27. Post in 2–3 places where your buyers are, following each community's rules."),
    ("Every Sunday after", "Prompts 33 and 36. Log your numbers and write your Receipt."),
]

RULES = [
    "Specific beats generic. A product for 'night-shift nurses' sells; one for 'everyone' doesn't.",
    "Test every step yourself before you sell it.",
    "Add what AI can't: your examples, your mistakes, your opinions.",
    "No income promises in your listing. Honest copy converts better anyway.",
    "Check each marketplace's AI and copyright rules before listing.",
    "Ship the ugly version. Version 2 comes from real feedback.",
]


def numbered():
    n = 0
    for title, prompts in SECTIONS:
        items = []
        for name, body in prompts:
            n += 1
            items.append((n, name, body))
        yield title, items


def build_md():
    out = [f"# {TITLE}", f"*{SUBTITLE}* · by Show The Receipt", "", INTRO, ""]
    out += ["## The One-Weekend Launch Plan", "", "| When | What |", "|---|---|"]
    out += [f"| {w} | {t} |" for w, t in WEEKEND_PLAN]
    out += ["", "## 6 Rules", ""] + [f"{i}. {r}" for i, r in enumerate(RULES, 1)] + [""]
    for title, items in numbered():
        out += [f"## {title}", ""]
        for n, name, body in items:
            out += [f"### #{n} · {name}", "", "```", body, "```", ""]
    out += ["---", "© Show The Receipt · Sold/distributed via the Leruarua store. "
            "Personal and commercial use of the prompts' outputs is fine; "
            "please don't resell or redistribute this kit itself."]
    return "\n".join(out) + "\n"


CSS = """
@page { size: A4; margin: 16mm 15mm; }
@page :first { margin: 0; }
* { box-sizing: border-box; }
body { font-family: 'DejaVu Sans', Arial, sans-serif; color: #17171c; font-size: 10.5pt; line-height: 1.45; margin: 0; }
.cover { height: 296mm; background: #0E0E12; color: #F7F4EC; padding: 28mm 20mm; position: relative; page-break-after: always; overflow: hidden; }
.cover .brand { color: #F5B700; letter-spacing: .3em; font-weight: 700; font-size: 11pt; }
.cover h1 { font-size: 44pt; line-height: 1.02; margin: 40mm 0 8mm; }
.cover h1 span { color: #F5B700; }
.cover p.sub { font-size: 16pt; color: #cfc9ff; margin: 0; }
.cover .hex { position: absolute; right: -30mm; bottom: -20mm; width: 140mm; opacity: .9; }
.cover .foot { position: absolute; bottom: 22mm; left: 20mm; font-size: 10pt; color: #9c98b0; }
h2 { font-size: 16pt; color: #0E0E12; border-left: 6px solid #F5B700; padding-left: 10px; margin: 18px 0 10px; page-break-after: avoid; }
.prompt { border: 1px solid #e4dfd2; border-radius: 8px; padding: 9px 12px; margin: 0 0 10px; page-break-inside: avoid; background: #fffdf7; }
.prompt h3 { margin: 0 0 6px; font-size: 11pt; }
.prompt h3 .n { display: inline-block; background: #7A3CFF; color: #fff; border-radius: 4px; padding: 1px 7px; margin-right: 6px; font-size: 9.5pt; }
.prompt pre { white-space: pre-wrap; font-family: 'DejaVu Sans Mono', monospace; font-size: 9pt; margin: 0; color: #2a2a33; }
table { border-collapse: collapse; width: 100%; margin-bottom: 12px; }
td { border-bottom: 1px solid #e4dfd2; padding: 7px 6px; vertical-align: top; }
td:first-child { font-weight: 700; width: 34%; color: #7A3CFF; }
ol li { margin-bottom: 4px; }
.intro { background: #F7F4EC; padding: 10px 14px; border-radius: 8px; }
.legal { font-size: 8.5pt; color: #777; margin-top: 18px; border-top: 1px solid #ddd; padding-top: 8px; }
.page { page-break-before: always; }
"""

HEX_SVG = """<svg class="hex" viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">
<g fill="none" stroke-width="3">
<polygon points="100,10 178,55 178,145 100,190 22,145 22,55" stroke="#F5B700"/>
<polygon points="100,40 152,70 152,130 100,160 48,130 48,70" stroke="#7A3CFF"/>
<polygon points="100,70 126,85 126,115 100,130 74,115 74,85" stroke="#F5B700" fill="#F5B700" fill-opacity=".15"/>
</g></svg>"""


def build_html():
    h = [f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>{escape(TITLE)}</title>"
         f"<style>{CSS}</style></head><body>"]
    h.append("<section class='cover'><div class='brand'>SHOW THE RECEIPT</div>"
             "<h1>AI Side Hustle<br><span>Starter Kit</span></h1>"
             f"<p class='sub'>{escape(SUBTITLE)}</p>{HEX_SVG}"
             "<div class='foot'>AI side income. Real numbers. · Leruarua store</div></section>")
    h.append(f"<p class='intro'>{escape(INTRO)}</p>")
    h.append("<h2>The One-Weekend Launch Plan</h2><table>")
    h += [f"<tr><td>{escape(w)}</td><td>{escape(t)}</td></tr>" for w, t in WEEKEND_PLAN]
    h.append("</table><h2>6 Rules</h2><ol>")
    h += [f"<li>{escape(r)}</li>" for r in RULES]
    h.append("</ol>")
    for i, (title, items) in enumerate(numbered()):
        h.append(f"<h2{' class=page' if i == 0 else ''}>{escape(title)}</h2>")
        for n, name, body in items:
            h.append(f"<div class='prompt'><h3><span class='n'>#{n}</span>{escape(name)}</h3>"
                     f"<pre>{escape(body)}</pre></div>")
    h.append("<p class='legal'>© Show The Receipt. Distributed via the Leruarua store. You may use the outputs of "
             "these prompts for personal and commercial work; please don't resell or redistribute this kit. "
             "Nothing here is a promise of income: results depend on your product, effort and market.</p>")
    h.append("</body></html>")
    return "\n".join(h)


if __name__ == "__main__":
    total = sum(len(p) for _, p in SECTIONS)
    assert total == 40, f"expected 40 prompts, got {total}"
    (HERE / "STARTER_KIT.md").write_text(build_md(), encoding="utf-8")
    (HERE / "starter_kit.html").write_text(build_html(), encoding="utf-8")
    print(f"Wrote STARTER_KIT.md and starter_kit.html ({total} prompts)")
