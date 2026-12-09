"""Builds Gumroad cover images for the free products.

Run from this folder:  python3 build_covers.py && node render.js
Outputs (PNG): <product>-cover-1.png (1280x720 hero), <product>-cover-2.png (1280x720 what's inside),
<product>-thumbnail.png (600x600 square for the store grid / profile).
Page images in assets/ come from the product PDFs (pdftoppm).
"""
from html import escape
from pathlib import Path

HERE = Path(__file__).parent

CSS = """
*{box-sizing:border-box;margin:0}
body{width:%(w)dpx;height:%(h)dpx;overflow:hidden;background:#0E0E12;font-family:'DejaVu Sans',Arial,sans-serif;color:#F7F4EC;position:relative}
.glow{position:absolute;inset:0;background:radial-gradient(circle at 78%% 45%%,rgba(122,60,255,.55),transparent 55%%),radial-gradient(circle at 5%% 100%%,rgba(245,183,0,.22),transparent 45%%)}
.brand{position:absolute;left:60px;top:48px;color:#F5B700;letter-spacing:.3em;font-weight:700;font-size:18px}
.free{display:inline-block;background:#F5B700;color:#0E0E12;font-weight:900;font-size:30px;padding:8px 20px;border-radius:10px;transform:rotate(-3deg)}
h1{font-weight:900;letter-spacing:-2px;line-height:.95;text-transform:uppercase}
h1 span{color:#F5B700}
.sub{color:#cfc9ff}
.page{position:absolute;border-radius:6px;box-shadow:0 24px 50px rgba(0,0,0,.65)}
ul{list-style:none;padding:0}
li{position:relative;padding-left:44px;margin-bottom:20px;font-size:28px;line-height:1.25}
li:before{content:"✓";position:absolute;left:0;top:-2px;width:32px;height:32px;border-radius:50%%;background:#7A3CFF;color:#fff;font-size:20px;font-weight:900;display:flex;align-items:center;justify-content:center}
.foot{position:absolute;left:60px;bottom:40px;color:#9c98b0;font-size:18px}
"""

PRODUCTS = {
    "starter-kit": dict(
        t1="AI Side Hustle", t2="Starter Kit",
        sub="40 prompts + a one-weekend launch plan",
        p1="assets/kit-p-1.png", p2="assets/kit-p-3.png",
        inside_title="What's inside",
        inside=["40 copy-and-paste prompts", "7 stages: idea → build → design → listing → launch → customers → growth",
                "One-weekend launch plan", "8-page PDF · works with any AI chat assistant"],
        tag="FREE", landscape=False,
    ),
    "hustle-scorecard": dict(
        t1="The Hustle", t2="Scorecard",
        sub="Grade any AI side hustle in 5 minutes",
        p1="assets/sc-p-1.png", p2="assets/sc-p-2.png",
        inside_title="What's inside",
        inside=["5-criteria scoring guide (out of 25)", "Legit / Overhyped / Trap grades + red flags",
                "Printable grading sheet", "Spreadsheet that does the maths for you"],
        tag="FREE", landscape=True,
    ),
}


def page(w, h, body):
    return (f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS % dict(w=w, h=h)}</style></head>"
            f"<body><div class='glow'></div>{body}</body></html>")


def hero(p):
    if p["landscape"]:
        pages = (f"<img class='page' src='{p['p2']}' style='right:40px;top:90px;width:430px;transform:rotate(5deg);opacity:.95'>"
                 f"<img class='page' src='{p['p1']}' style='right:70px;top:340px;width:450px;transform:rotate(-4deg)'>")
    else:
        pages = (f"<img class='page' src='{p['p2']}' style='right:60px;top:120px;width:300px;transform:rotate(6deg);opacity:.95'>"
                 f"<img class='page' src='{p['p1']}' style='right:220px;top:90px;width:330px;transform:rotate(-5deg)'>")
    return page(1280, 720, f"""
<div class='brand'>SHOW THE RECEIPT</div>
<div style='position:absolute;left:60px;top:140px;width:560px'>
  <h1 style='font-size:84px'>{escape(p['t1'])}<br><span>{escape(p['t2'])}</span></h1>
  <p class='sub' style='font-size:28px;margin:24px 0 30px;line-height:1.3'>{escape(p['sub'])}</p>
  <span class='free'>{p['tag']}</span>
</div>
{pages}
<div class='foot' style='bottom:30px'>AI side income. Real numbers.</div>""")


def inside(p):
    items = "".join(f"<li>{escape(i)}</li>" for i in p["inside"])
    return page(1280, 720, f"""
<div class='brand'>SHOW THE RECEIPT · {escape(p['t1'].upper())} {escape(p['t2'].upper())}</div>
<div style='position:absolute;left:60px;top:130px;width:640px'>
  <h1 style='font-size:72px;margin-bottom:40px'>{escape(p['inside_title'])}</h1>
  <ul>{items}</ul>
</div>
<img class='page' src='{p['p2']}' style='right:60px;top:90px;width:470px;transform:rotate(3deg)'>""")


def thumb(p):
    img = (f"<img class='page' src='{p['p1']}' style='right:-40px;bottom:-30px;width:330px;transform:rotate(-8deg)'>"
           if p["landscape"] else
           f"<img class='page' src='{p['p1']}' style='right:-20px;bottom:-60px;width:220px;transform:rotate(-8deg)'>")
    return page(600, 600, f"""
<div class='brand' style='left:40px;top:40px;font-size:14px'>SHOW THE RECEIPT</div>
<div style='position:absolute;left:40px;top:90px;width:520px'>
  <h1 style='font-size:58px'>{escape(p['t1'])}<br><span>{escape(p['t2'])}</span></h1>
</div>
{img}
<span class='free' style='position:absolute;left:40px;bottom:48px;font-size:34px'>{p['tag']}</span>""")


if __name__ == "__main__":
    for key, p in PRODUCTS.items():
        (HERE / f"{key}-cover-1.html").write_text(hero(p), encoding="utf-8")
        (HERE / f"{key}-cover-2.html").write_text(inside(p), encoding="utf-8")
        (HERE / f"{key}-thumbnail.html").write_text(thumb(p), encoding="utf-8")
    print("Wrote cover HTML files")
