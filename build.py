"""Builds index.html for Dike Kingsley's portfolio from the data below.
Edit the lists, then run:  python3 build.py
"""
import html, json, pathlib

ROOT = pathlib.Path(__file__).parent
E = html.escape

PROFILE = {
    "name": "Dike Kingsley",
    "role": "Backend Software Engineer",
    "email": "kingsleydike318@gmail.com",
    "github": "https://github.com/Pure-coder007",
    "linkedin": "https://www.linkedin.com/in/kingsley-dike-9112b4253/",
    "cv": "assets/Dike-Kingsley-Resume.pdf",
}

# live=True shows the "Visit live site" button; set False while a site is offline.
FEATURED = [
    dict(slug="audioshelf", name="MyAudioShelf", url="https://myaudioshelf.com", live=True,
         kind="Audiobook store & listening platform",
         lead="A live audiobook store with guest checkout, a private listening library, author accounts and a staff publishing studio.",
         points=[
             "Stripe checkout with server-set prices and signed, idempotent webhooks: access is granted only for verified payments and revoked on refunds",
             "Private library with expiring audio links, streaming with seek, chapters, playback speed and saved progress",
             "Email queue with retries, so a payment never depends on the email provider being up",
             "194 automated tests covering checkout, refunds, access control and publishing",
         ],
         stack=["Python", "Flask", "PostgreSQL", "Stripe", "Bunny CDN", "pytest", "Docker", "PWA"],
         stat=("194", "automated tests")),
    dict(slug="superbo", name="Superbo", url="https://superbo.com.ng", live=True,
         kind="E-commerce platform · Superbo Media",
         lead="A full online store for power banks and gadgets: retail checkout, business buyers with quotes and invoices, pickup centres and a staff back office.",
         points=[
             "FastAPI backend with async SQLAlchemy, PostgreSQL and Redis, serving a Next.js storefront",
             "Paystack and Flutterwave payments verified on the server, plus Pay on Delivery in Lagos and Abuja",
             "140+ admin endpoints behind staff roles and two-step sign-in: orders, stock, serial numbers, SKUs and barcodes",
             "Business quotes, branded PDF invoices and order emails; runs on its own hardened server with Docker, Nginx and HTTPS",
         ],
         stack=["FastAPI", "Next.js", "PostgreSQL", "Redis", "Paystack", "Docker", "Nginx"],
         stat=("140+", "secured admin endpoints")),
    dict(slug="locatediscount", name="Locatediscount", url="https://locatediscount.ng", live=True,
         kind="Local deals marketplace",
         lead="Customers claim one-time discount codes from local businesses. Businesses pay a small fee only when a code is redeemed in store.",
         points=[
             "Prepaid wallet and ledger: redeem, charge and record happen in one database transaction, so nothing is billed twice",
             "Paystack top-ups with signed webhooks, exact amount checks and reconciliation of missed payments",
             "One-time QR codes with device limits and expiry, plus nearby-deal search by map distance",
             "Live customer and business chat over WebSockets; Docker Compose, Nginx and automatic SSL",
         ],
         stack=["Python", "Flask", "PostgreSQL", "WebSockets", "Paystack", "Docker", "Nginx"],
         stat=("66", "automated tests")),
    dict(slug="holypair", name="HolyPair", url="https://sacredunion-web.onrender.com", live=True,
         kind="Faith-based dating platform",
         lead="A dating platform for Christian singles with matching, real-time chat, calls and paid memberships.",
         points=[
             "Real-time chat over Django Channels and Redis with read receipts and voice notes",
             "Server side of voice and video calls between matched members",
             "Paid plans through Flutterwave with server-side payment verification",
             "Reporting, blocking and a moderation dashboard; members migrated from v1 with their existing passwords",
         ],
         stack=["Django", "Next.js", "Channels", "Redis", "PostgreSQL", "TypeScript", "Flutterwave"],
         stat=("3", "real-time channels: chat, voice, video")),
]

PROJECTS = [
    dict(slug="getsurepass", name="GetSurePass", url="https://getsurepass.com", live=True,
         kind="Exam preparation · EdTech",
         lead="Timed past-question tests in 17 subjects for Nigerian students. The timer runs on the server, and a Django REST API serves the mobile app from the same database.",
         stack=["Flask", "Django REST", "PostgreSQL", "Celery", "Redis", "Paystack"]),
    dict(slug="sabi", name="Sabi — AI for Business", url="https://naijahub.tech", live=True,
         kind="AI business adviser · Superbo Media",
         lead="An AI adviser for Nigerian small businesses: answers on pricing, customers and cash flow in naira. I run its backend and production servers.",
         stack=["Django", "Next.js", "Celery", "Redis", "PostgreSQL", "Linux"]),
    dict(slug="originals", name="NaijaHub Originals", url="https://naijahub.info", live=True,
         kind="Publishing platform · Superbo Media",
         lead="Stories on tech and life, told by Nigerians. I moved it to hardened servers with zero-downtime releases, HTTPS and background workers.",
         stack=["Django", "Next.js", "PostgreSQL", "Celery", "Nginx", "systemd"]),
    dict(slug="kimbela", name="Kimbela", url="https://kimbela.com", live=True,
         kind="Real-time social marketplace",
         lead="Social networking and marketplace with live messaging, profiles and business promotion. I architected the backend and run production.",
         stack=["Flask", "Socket.IO", "PostgreSQL", "Redis", "Docker", "Nginx"]),
    dict(slug="tppsom", name="Prophetic School Portal", url="https://prophetic-school.onrender.com", live=True,
         kind="School portal & admin system",
         lead="Registration, student numbers, timetables, ID cards and a fee workflow where the bursar reviews receipts and issues slips.",
         stack=["Flask", "SQLAlchemy 2", "PostgreSQL", "Cloudinary", "Resend"]),
    dict(slug="funky", name="Funky Universal Trading", url="https://funkytradeng.com", live=True,
         kind="Company website",
         lead="A fast, responsive company site with service windows and enquiry forms that open WhatsApp with the message already written.",
         stack=["HTML", "CSS", "JavaScript", "Nginx", "Ubuntu"]),
    dict(slug="chainsaw", name="Stop the Chainsaw", url="https://stopthechainsaw.com", live=False,
         kind="eBook store",
         lead="Pay-what-you-want eBook store with Paystack, automatic delivery by email, two-step admin sign-in, daily backups and 69-language translation.",
         stack=["Django 5.2", "Paystack", "Resend", "SQLite", "systemd"]),
    dict(slug="golammi", name="Golammi Worship Center", url="https://golammiworshipcenter.org", live=False,
         kind="Church website & CMS",
         lead="Sermons, live services, radio, giving and prayer requests, with an admin panel, role-based access and a finance dashboard.",
         stack=["Flask", "PostgreSQL", "Chart.js", "Docker"]),
    dict(slug="courtleaf", name="CourtLeaf", url="", live=False,
         kind="AI document search for law firms",
         lead="Law firms upload case records (PDF, Word, scans with OCR) and ask questions about them with the Claude API. Firm workspaces, 2FA and audit logs.",
         stack=["FastAPI", "PostgreSQL", "Redis", "Next.js", "Claude API", "OCR"]),
]

EXPERIENCE = [
    ("2026 — Now", "Backend Engineer", "Superbo Media Limited", "Remote",
     "Backend services in FastAPI and Django with PostgreSQL and Redis for the company's products: the Superbo store, Sabi and NaijaHub Originals, all with Next.js front ends. Payment, SMS, email and delivery integrations, design documents, CI with GitHub Actions, and the production servers."),
    ("2025", "Web Developer", "PWAN Real Estate", "Lagos · Contract",
     "Web applications and company websites for real-estate operations: REST APIs, enquiry systems, performance and security work, databases and deployments."),
    ("2023 — 2025", "Backend Software Developer", "Speedpay Technologies", "Lagos",
     "REST APIs in Flask and MySQL for payment processing and financial-provider integrations, query optimisation, AWS Lambda automation and API documentation."),
    ("2021 — 2022", "Junior Software Developer", "CodeWave", "Remote",
     "Backend features and API endpoints in Flask and MySQL, relational schema design, testing and code reviews."),
]

SKILLS = [
    ("Languages", ["Python", "SQL", "TypeScript", "JavaScript", "Bash"]),
    ("Backend", ["Django", "Django REST", "FastAPI", "Flask", "Channels", "Celery", "SQLAlchemy"]),
    ("Frontend", ["Next.js", "React", "TypeScript", "Tailwind CSS", "PWA"]),
    ("Data", ["PostgreSQL", "Redis", "MySQL", "SQLite", "Neon"]),
    ("Infrastructure", ["Docker", "Nginx", "Linux", "GitHub Actions", "DigitalOcean", "AWS Lambda", "Cloudflare"]),
    ("Payments", ["Stripe", "Paystack", "Flutterwave", "Webhooks", "Wallets & ledgers"]),
    ("Integrations", ["WebSockets", "Resend", "Cloudinary", "Bunny Storage", "Claude API", "SMS APIs"]),
    ("Security & quality", ["RBAC", "2FA", "CSP", "Rate limiting", "Audit logs", "pytest", "Locust"]),
]

PRINCIPLES = [
    ("Money is never guessed", "Prices are set on the server, webhooks are signed and idempotent, and every balance change is a ledger entry inside one transaction."),
    ("Secure by default", "Role-based access, two-step sign-in, rate limits, strict headers and least-privilege servers on every project."),
    ("Tested before it ships", "Automated tests around the parts that cost money or trust: checkout, refunds, access and publishing."),
    ("Written down", "Design documents, READMEs and runbooks, so the next engineer can run it without me."),
]


def chips(items, cls="chip"):
    return "".join(f'<li class="{cls}" style="--i:{n}">{E(i)}</li>' for n, i in enumerate(items))


def domain(url):
    return url.replace("https://", "").rstrip("/")


def frame(p, size=""):
    lazy = "eager" if size else "lazy"
    has_media = p["slug"] != "courtleaf"
    if has_media:
        media = (f'<img src="assets/work/{p["slug"]}.jpg" alt="{E(p["name"])} home page" loading="{lazy}" width="1200" height="750">'
                 f'<video muted loop playsinline preload="none" data-src="assets/work/{p["slug"]}.mp4" aria-hidden="true"></video>'
                 f'<span class="frame__hint" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M5 3.5v9l7-4.5z"/></svg>Preview</span>')
    else:
        media = ('<div class="frame__private"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3"/></svg>'
                 '<span>Private client build</span><small>Walkthrough available on request</small></div>')
    addr = domain(p["url"]) if p["url"] else "private.courtleaf.app"
    return (f'<div class="frame wipe {size}"><div class="frame__bar"><i></i><i></i><i></i>'
            f'<span class="frame__url">{E(addr)}</span></div><div class="frame__media">{media}</div></div>')


def link_btn(p, cls="btn btn--ghost btn--sm"):
    if p["live"] and p["url"]:
        return (f'<a class="{cls}" href="{p["url"]}" target="_blank" rel="noopener">Visit live site'
                f'<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M5 11 11 5M6 5h5v5"/></svg></a>')
    if p["slug"] == "courtleaf":
        return f'<a class="{cls}" href="#contact">Request a walkthrough</a>'
    return '<span class="status">Back online soon</span>'


def featured_html():
    out = []
    for i, p in enumerate(FEATURED, 1):
        out.append(f'''
      <article class="feature reveal{' feature--flip' if i % 2 == 0 else ''}">
        <a class="feature__media" href="{p["url"]}" target="_blank" rel="noopener" aria-label="Open {E(p["name"])}">{frame(p, "frame--lg")}</a>
        <div class="feature__body">
          <p class="eyebrow"><span class="num">0{i}</span>{E(p["kind"])}</p>
          <h3 class="feature__title">{E(p["name"])}</h3>
          <p class="feature__lead">{E(p["lead"])}</p>
          <ul class="ticks stagger">{"".join(f'<li style="--i:{n}">{E(x)}</li>' for n, x in enumerate(p["points"]))}</ul>
          <ul class="chips stagger">{chips(p["stack"])}</ul>
          <div class="feature__foot">{link_btn(p, "btn btn--gold btn--sm")}
            <p class="feature__stat"><strong data-count="{E(p["stat"][0])}">{E(p["stat"][0])}</strong>{E(p["stat"][1])}</p></div>
        </div>
      </article>''')
    return "".join(out)


def projects_html():
    out = []
    for i, p in enumerate(PROJECTS, len(FEATURED) + 1):
        out.append(f'''
        <article class="card reveal" style="--d:{(i % 3) * 90}ms">
          {frame(p)}
          <div class="card__body">
            <p class="eyebrow"><span class="num">{i:02d}</span>{E(p["kind"])}</p>
            <h3 class="card__title">{E(p["name"])}</h3>
            <p class="card__lead">{E(p["lead"])}</p>
            <ul class="chips chips--sm stagger">{chips(p["stack"])}</ul>
            <div class="card__foot">{link_btn(p)}</div>
          </div>
        </article>''')
    return "".join(out)


def experience_html():
    return "".join(f'''
        <li class="job reveal"><span class="job__dot" aria-hidden="true"></span>
          <p class="job__when">{E(w)}</p>
          <div><h3 class="job__role">{E(r)} <span>· {E(c)}</span></h3><p class="job__where">{E(l)}</p>
          <p class="job__desc">{E(d)}</p></div>
        </li>''' for w, r, c, l, d in EXPERIENCE)


def skills_html():
    return "".join(f'''
        <div class="skill reveal stagger"><h3>{E(t)}</h3><ul class="chips chips--sm">{chips(s)}</ul></div>''' for t, s in SKILLS)


def principles_html():
    return "".join(f'''
        <li class="principle reveal"><span class="principle__n">0{i}</span><h3>{E(t)}</h3><p>{E(d)}</p></li>'''
                   for i, (t, d) in enumerate(PRINCIPLES, 1))


ICON = {
    "mail": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/></svg>',
    "gh": '<svg viewBox="0 0 24 24" aria-hidden="true" class="fill"><path d="M12 2a10 10 0 0 0-3.16 19.49c.5.09.68-.22.68-.48v-1.7c-2.78.6-3.37-1.34-3.37-1.34-.45-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.6.07-.6 1 .07 1.53 1.03 1.53 1.03.9 1.52 2.34 1.08 2.91.83.09-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.64 0 0 .84-.27 2.75 1.02a9.6 9.6 0 0 1 5 0c1.91-1.3 2.75-1.02 2.75-1.02.55 1.37.2 2.39.1 2.64.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.68-4.57 4.93.36.31.68.92.68 1.85v2.74c0 .27.18.58.69.48A10 10 0 0 0 12 2Z"/></svg>',
    "in": '<svg viewBox="0 0 24 24" aria-hidden="true" class="fill"><path d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.34V9h3.42v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28ZM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13ZM7.12 20.45H3.56V9h3.56v11.45ZM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0Z"/></svg>',
    "dl": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11m0 0-4.5-4.5M12 15l4.5-4.5M5 19.5h14"/></svg>',
}

# (slug, name, brand colour). Brands whose logo is black use their white version on the dark page.
TICKER = [
    ("python", "Python", "#3776AB"), ("django", "Django", "#44B78B"), ("fastapi", "FastAPI", "#009688"),
    ("flask", "Flask", "#F5ECDB"), ("nextdotjs", "Next.js", "#F5ECDB"), ("react", "React", "#61DAFB"),
    ("typescript", "TypeScript", "#3178C6"), ("tailwindcss", "Tailwind CSS", "#06B6D4"),
    ("postgresql", "PostgreSQL", "#4169E1"), ("redis", "Redis", "#FF4438"), ("celery", "Celery", "#37814A"),
    ("sqlalchemy", "SQLAlchemy", "#D71F00"), ("socketdotio", "Socket.IO", "#F5ECDB"), ("docker", "Docker", "#2496ED"),
    ("nginx", "Nginx", "#009639"), ("linux", "Linux", "#FCC624"), ("githubactions", "GitHub Actions", "#2088FF"),
    ("digitalocean", "DigitalOcean", "#0080FF"), ("amazonwebservices", "AWS", "#FF9900"),
    ("cloudflare", "Cloudflare", "#F38020"), ("stripe", "Stripe", "#635BFF"),
]


def ticker_html():
    import re as _re
    items = []
    for slug, name, colour in TICKER:
        svg = (ROOT / "assets" / "logos" / f"{slug}.svg").read_text()
        d = _re.search(r'<path d="([^"]+)"', svg).group(1)
        items.append(f'<li class="logo" title="{E(name)}" style="--brand:{colour}"><svg viewBox="0 0 24 24" role="img" aria-label="{E(name)}"><path d="{d}"/></svg><span>{E(name)}</span></li>')
    row = "".join(items)
    # Two copies so the strip loops seamlessly; the second is hidden from screen readers.
    return f'<ul class="ticker__set">{row}</ul><ul class="ticker__set" aria-hidden="true">{row}</ul>'


P = PROFILE
page = (ROOT / "template.html").read_text()
for k, v in {
    "{{FEATURED}}": featured_html(),
    "{{TICKER}}": ticker_html(),
    "{{PROJECTS}}": projects_html(),
    "{{EXPERIENCE}}": experience_html(),
    "{{SKILLS}}": skills_html(),
    "{{PRINCIPLES}}": principles_html(),
    "{{EMAIL}}": P["email"], "{{GITHUB}}": P["github"], "{{LINKEDIN}}": P["linkedin"], "{{CV}}": P["cv"],
    "{{I_MAIL}}": ICON["mail"], "{{I_GH}}": ICON["gh"], "{{I_IN}}": ICON["in"], "{{I_DL}}": ICON["dl"],
    "{{COUNT}}": str(len(FEATURED) + sum(1 for p in PROJECTS if p["url"])),
}.items():
    page = page.replace(k, v)
(ROOT / "index.html").write_text(page)
print("index.html written")
