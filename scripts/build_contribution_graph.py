"""Render the public GitHub contribution calendar as a short animated card."""
from datetime import date, datetime, timedelta, timezone
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
WIDTH, HEIGHT = 1120, 486
PANEL = "#142C26"
BG = "#0C211B"
TEXT = "#EDF7F1"
MUTED = "#A6C4B6"
ACCENT = "#91F1C7"
CELLS = {
    "NONE": "#29423A",
    "FIRST_QUARTILE": "#265B48",
    "SECOND_QUARTILE": "#31785D",
    "THIRD_QUARTILE": "#4AA37D",
    "FOURTH_QUARTILE": "#91F1C7",
}


def font(size, bold=False):
    candidates = (
        ["DejaVuSans-Bold.ttf", "segoeuib.ttf", "Arial Bold.ttf"] if bold
        else ["DejaVuSans.ttf", "segoeui.ttf", "Arial.ttf"]
    )
    for name in candidates:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default(size=size)


def call_github(token, query, values):
    payload = json.dumps({"query": query, "variables": values}).encode()
    req = Request("https://api.github.com/graphql", data=payload, headers={
        "Authorization": "Bearer " + token, "Content-Type": "application/json",
        "User-Agent": "profile-calendar-refresh",
    })
    with urlopen(req, timeout=30) as stream:
        response = json.load(stream)
    if response.get("errors"):
        raise RuntimeError("GitHub calendar query failed: " + response["errors"][0]["message"])
    return response["data"]["user"]


def read_calendar(token, login):
    account = call_github(token, "query($login:String!){user(login:$login){createdAt}}", {"login": login})
    now = datetime.now(timezone.utc)
    first = max(date.fromisoformat(account["createdAt"][:10]), now.date()-timedelta(days=364))
    calendar = call_github(token, """
    query($login:String!, $start:DateTime!, $end:DateTime!) {
      user(login:$login) {
        contributionsCollection(from:$start,to:$end) {
          contributionCalendar {
            weeks { contributionDays { date contributionCount contributionLevel } }
          }
        }
      }
    }""", {"login": login, "start": str(first)+"T00:00:00Z", "end": now.isoformat()})
    days = [d for w in calendar["contributionsCollection"]["contributionCalendar"]["weeks"]
            for d in w["contributionDays"] if first <= date.fromisoformat(d["date"]) <= now.date()]
    expected = [str(first + timedelta(days=i)) for i in range((now.date()-first).days+1)]
    if [d["date"] for d in days] != expected:
        raise ValueError("GitHub returned a missing or duplicated calendar date")
    return days


def positions(days):
    first = date.fromisoformat(days[0]["date"])
    sunday = first - timedelta(days=(first.weekday()+1)%7)
    pairs = [divmod((date.fromisoformat(item["date"])-sunday).days,7) for item in days]
    return pairs, pairs[-1][0]+1


def streak(counts):
    longest = running = 0
    for count in counts:
        running = running + 1 if count else 0
        longest = max(longest, running)
    return longest


def draw_frame(days, shown, fonts):
    headline, large, label, small = fonts
    pairs, weeks = positions(days)
    image = Image.new("RGB",(WIDTH,HEIGHT),BG)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((14,14,WIDTH-15,HEIGHT-15), 22, fill=PANEL, outline="#467364", width=2)
    draw.text((42,31), "GitHub activity", fill=TEXT, font=headline)
    draw.text((42,79), f"{days[0]['date']}  to  {days[-1]['date']}", fill=MUTED, font=small)
    counts = [d["contributionCount"] for d in days]
    stats = ((f"{sum(counts):,}","contributions"), (str(sum(c>0 for c in counts)),"active days"),
             (str(streak(counts)),"best streak · days"))
    for (number,caption), x in zip(stats,(621,782,927),strict=True):
        draw.text((x,35),number,fill=ACCENT,font=large)
        draw.text((x,77),caption,fill=MUTED,font=small)
    draw.line((42,115,WIDTH-44,115),fill="#3C6253",width=1)
    step = min(36, 987/weeks)
    square = max(9, int(step)-4)
    grid_y = 155
    row_step = 20
    grid_x = 75
    months = set()
    for i,(day,(column,row)) in enumerate(zip(days,pairs,strict=True)):
        x = int(grid_x + column*step)
        y = grid_y + row*row_step
        month = day["date"][:7]
        if month not in months:
            months.add(month)
            draw.text((x,128), date.fromisoformat(day["date"]).strftime("%b"), font=small, fill=MUTED)
        color = CELLS[day["contributionLevel"]] if i < shown else "#213A31"
        draw.rounded_rectangle((x,y,x+square-1,y+15),3,fill=color)
    for y,day in [(grid_y+row_step,"Mon"),(grid_y+3*row_step,"Wed"),(grid_y+5*row_step,"Fri")]:
        draw.text((42,y+1),day,font=small,fill=MUTED)
    weekly = [0]*weeks
    for day,(column,_) in zip(days,pairs,strict=True):
        weekly[column] += day["contributionCount"]
    draw.text((42,315),"Weekly totals", fill=TEXT,font=label)
    chart_base = 425
    draw.line((grid_x,chart_base,WIDTH-46,chart_base),fill="#4D7565")
    max_total = max(max(weekly),1)
    visible_week = pairs[shown-1][0] if shown else -1
    for column,total in enumerate(weekly):
        if column <= visible_week and total:
            height = max(1, round(68*total/max_total))
            x = int(grid_x+column*step)
            draw.rounded_rectangle((x,chart_base-height,x+square-1,chart_base),2,fill="#4EB389")
    draw.text((42,448),"Source · GitHub contribution calendar",fill=MUTED,font=small)
    x = WIDTH-220
    draw.text((x-41,448),"Less",fill=MUTED,font=small)
    for i,color in enumerate(CELLS.values()):
        draw.rounded_rectangle((x+18*i,449,x+18*i+13,462),3,fill=color)
    draw.text((x+96,448),"More",fill=MUTED,font=small)
    return image


def save(days, output):
    if not days:
        raise ValueError("The calendar is empty")
    fonts = (font(31,True),font(32,True),font(18,True),font(13))
    reveals = sorted({round(i*len(days)/18) for i in range(1,19)})
    frames = [draw_frame(days,n,fonts).quantize(colors=128) for n in reveals]
    output.parent.mkdir(parents=True,exist_ok=True)
    frames[0].save(output,format="GIF",save_all=True,append_images=frames[1:],
                   duration=[90]*(len(frames)-1)+[4000],loop=0,disposal=2,optimize=True)
    with Image.open(output) as check:
        if check.size != (WIDTH,HEIGHT) or check.n_frames < 10:
            raise ValueError("Output is incomplete")
    print(f"Wrote {output} from {len(days)} calendar days")


def main():
    token = os.getenv("GITHUB_TOKEN") or os.getenv("GH_TOKEN")
    if not token:
        raise SystemExit("Set GITHUB_TOKEN to read the calendar")
    output = Path(os.environ["CALENDAR_OUTPUT"]) if "CALENDAR_OUTPUT" in os.environ else ROOT/"assets"/"contributions-v2.gif"
    save(read_calendar(token,os.getenv("GITHUB_USERNAME","vxxqv")),output)


if __name__ == "__main__":
    main()
