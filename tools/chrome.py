"""Single source of truth for the header and footer. Run sync-chrome.py to
write them into every page. Output is still plain static HTML; this is a
dev-time tool, not a build step."""

BOOK = ('https://clientsecure.me/widget-redirect?scopeId=73a1fb6d-ecb8-4061-bec3-06c6cd102bc4'
        '&amp;scopeGlobal=true&amp;applicationId=7c72cb9f9a9b913654bb89d6c7b4e71a77911b30192051da35384b4d0c6d505b'
        '&amp;channel=client_portal&amp;appearance=%7B%22fullScreen%22%3Atrue%7D')

SERVICES = [
    ("individual-therapy.html",       "Individual Therapy"),
    ("couples-counseling.html",       "Couples Counseling"),
    ("family-counseling.html",        "Family Counseling"),
    ("spanish-speaking-therapy.html", "Terapia en Espa&ntilde;ol"),
    ("military-families.html",       "Military Families"),
    ("christian-counseling.html",     "Christian Counseling"),
    ("emdr-therapy.html",             "EMDR Therapy"),
    ("neurofeedback.html",            "ILF Neurofeedback"),
    ("intensives.html",               "Intensives"),
]
NAV = [("services.html","Services"),("insurance.html","Insurance"),
       ("meet-the-team.html","Meet the team"),
       ("about.html","About"),("contact.html","Contact")]

def _links(current, indent, mobile=False):
    out=[]
    for href,label in NAV:
        cur=' aria-current="page"' if href==current else ''
        if href=="services.html":
            subcur = ' aria-current="page"' if current in dict(SERVICES) else cur
            CUR = ' aria-current="page"'
            subs="\n".join(
                indent + '  <a href="' + h + '"' + (CUR if h==current else '') + '>' + l + '</a>'
                for h,l in SERVICES)
            if mobile:
                out.append(f'{indent}<a href="{href}"{subcur}>{label}</a>\n'
                           f'{indent}<div class="mobile-sub">\n{subs}\n{indent}</div>')
            else:
                out.append(f'{indent}<span class="has-sub">\n'
                           f'{indent}  <a href="{href}"{subcur}>{label}</a>\n'
                           f'{indent}  <span class="nav-sub">\n{subs}\n{indent}  </span>\n'
                           f'{indent}</span>')
        else:
            out.append(f'{indent}<a href="{href}"{cur}>{label}</a>')
    return "\n".join(out)

def header(current):
    return f'''<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="index.html" aria-label="REWind Counseling, home">
      <img src="assets/img/logo.png" alt="REWind Counseling" width="700" height="350">
    </a>
    <nav class="nav" aria-label="Main">
{_links(current,"      ")}
    </nav>
    <div class="nav-cta">
      <a class="btn btn-primary" href="{BOOK}" target="_blank" rel="noopener">Book now</a>
    </div>
    <button class="nav-toggle" aria-expanded="false" aria-controls="mobile-nav" aria-label="Menu">
      <span></span><span></span><span></span>
    </button>
  </div>
  <div class="wrap mobile-nav" id="mobile-nav">
{_links(current,"    ",mobile=True)}
    <a class="btn btn-primary" href="{BOOK}" target="_blank" rel="noopener">Book now</a>
    <a class="mobile-call" href="tel:+18085006364">
      <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21 16.9v2.6a1.8 1.8 0 0 1-2 1.8 17.6 17.6 0 0 1-7.7-2.7 17.3 17.3 0 0 1-5.3-5.3A17.6 17.6 0 0 1 3.3 5.6 1.8 1.8 0 0 1 5.1 3.6h2.6a1.8 1.8 0 0 1 1.8 1.6c.1.9.3 1.7.6 2.5a1.8 1.8 0 0 1-.4 1.9l-1.1 1.1a14 14 0 0 0 5.3 5.3l1.1-1.1a1.8 1.8 0 0 1 1.9-.4c.8.3 1.6.5 2.5.6a1.8 1.8 0 0 1 1.6 1.8Z"/></svg>
      (808) 500-6364
    </a>
  </div>
</header>'''

FOOTER = f'''<footer class="site-footer">
  <div class="pattern" aria-hidden="true"></div>
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <img class="footer-mark" src="assets/img/mark-alpha.png" alt="" width="140" height="140">
        <p>REWind Counseling, Behavioral Health. A trauma-informed practice in Kailua, Oahu.</p>
        <div class="footer-badges">
          <a class="badge-emdria" href="https://www.credential.net/72b3bzkh" target="_blank" rel="noopener" aria-label="EMDRIA Certified Therapist, view credential">
            <img src="assets/img/emdria-badge.png" alt="EMDRIA Certified Therapist" width="200" height="200">
          </a>
          <div class="badge-pt">
            <!-- Professional verification provided by Psychology Today -->
            <a href="https://www.psychologytoday.com/profile/334109" class="sx-verified-seal" aria-label="Verified by Psychology Today"></a>
            <script type="text/javascript" src="https://member.psychologytoday.com/verified-seal.js" data-badge="13" data-id="334109" data-code="aHR0cHM6Ly93d3cucHN5Y2hvbG9neXRvZGF5LmNvbS9hcGkvdmVyaWZpZWQtc2VhbC9zZWFscy8xMy9wcm9maWxlLzMzNDEwOT9jYWxsYmFjaz1zeGNhbGxiYWNr"></script>
            <!-- End Verification -->
          </div>
        </div>
      </div>
      <div>
        <h3>Visit</h3>
        <address>407 Uluniu St, Ste 100<br>Kailua, HI 96734</address>
        <ul class="hours">
          <li><span>Mon to Thu</span><span>7am to 7pm</span></li>
          <li><span>Friday</span><span>7am to 5pm</span></li>
          <li><span>Saturday</span><span>9am to 12pm</span></li>
          <li><span>Sunday</span><span>7am to 2pm</span></li>
        </ul>
      </div>
      <div>
        <h3>Contact</h3>
        <ul>
          <li><a href="tel:+18085006364">(808) 500-6364</a></li>
          <li><a href="mailto:admin@rewindcounseling.com">admin@rewindcounseling.com</a></li>
          <li><a href="{BOOK}" target="_blank" rel="noopener">Client portal</a></li>
          <li><a href="join-our-team.html">Join our team</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; 2026 REWind Counseling. All rights reserved.</span>
      <span>If you are in crisis, call or text 988.</span>
    </div>
  </div>
</footer>'''


# ---------------------------------------------------------------------------
# Structured data. Invisible to visitors, read by Google, Bing, Apple Maps and
# AI assistants. Every value here is already published on the site; nothing is
# asserted that a page does not also say in plain text.
#
# Deliberately left out, per the project rules: FAQ schema (Google dropped the
# rich result in May 2026), review and aggregateRating (self-serving ratings
# are ignored), prices and insurance (they change, and a stale price in schema
# is worse than no price).
# ---------------------------------------------------------------------------

SITE = "https://www.rewindcounseling.com"

_SERVICES_LD = ",\n".join(
    '    {"@type":"MedicalTherapy","name":"%s","url":"%s/%s"}'
    % (l.replace("&ntilde;", "\\u00f1"), SITE, h) for h, l in SERVICES)

BUSINESS_LD = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": ["MedicalBusiness", "LocalBusiness"],
  "@id": "%(site)s/#practice",
  "name": "REWind Counseling",
  "description": "Behavioral health practice in Kailua, Oahu. Individual, couples and family therapy, EMDR, ILF neurofeedback and two-day intensives, in person or by telehealth across Hawaii. Sessions available in English or Spanish.",
  "url": "%(site)s/",
  "logo": "%(site)s/assets/img/logo.png",
  "image": "%(site)s/assets/img/logo.png",
  "telephone": "+1-808-500-6364",
  "email": "admin@rewindcounseling.com",
  "medicalSpecialty": "Psychiatric",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "407 Uluniu St, Ste 100",
    "addressLocality": "Kailua",
    "addressRegion": "HI",
    "postalCode": "96734",
    "addressCountry": "US"
  },
  "areaServed": {"@type": "State", "name": "Hawaii"},
  "availableLanguage": ["en", "es"],
  "openingHoursSpecification": [
    {"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday"],"opens":"07:00","closes":"19:00"},
    {"@type":"OpeningHoursSpecification","dayOfWeek":"Friday","opens":"07:00","closes":"17:00"},
    {"@type":"OpeningHoursSpecification","dayOfWeek":"Saturday","opens":"09:00","closes":"12:00"},
    {"@type":"OpeningHoursSpecification","dayOfWeek":"Sunday","opens":"07:00","closes":"14:00"}
  ],
  "availableService": [
%(services)s
  ],
  "potentialAction": {
    "@type": "ReserveAction",
    "target": {
      "@type": "EntryPoint",
      "urlTemplate": "%(book)s",
      "actionPlatform": ["http://schema.org/DesktopWebPlatform","http://schema.org/MobileWebPlatform"]
    },
    "result": {"@type": "Reservation", "name": "Therapy appointment"}
  }
}
</script>''' % {"site": SITE, "services": _SERVICES_LD, "book": BOOK.replace("&amp;", "&")}


# One Person per clinician, for the Meet the team page only. Name, credential
# letters, job title and focus areas all come straight off that page.
TEAM = [
    ("rachel-whipple",      "Rachel Whipple",      "LCSW, RPT-S", "Director and Therapist", "rachel.jpg",
     ["Trauma", "EMDR", "Play therapy", "Gottman Method"]),
    ("chris-flores",        "Chris Flores",        "LCSW, MSW",   "Therapist", "chris.jpg",
     ["Trauma-focused care", "Cognitive Behavioral Therapy", "Solution-focused therapy", "Crisis intervention", "Veterans"]),
    ("tara-flores",         "Tara Flores",         "LCSW",        "Therapist", "tara.jpg",
     ["Anxiety and stress", "Cognitive Behavioral Therapy", "Mindfulness", "Caregivers", "Athletes"]),
    ("janina-martin",       "Janina Martin",       "LCSW",        "Therapist", "janina.jpg",
     ["ILF Neurofeedback", "Depression and grief", "Anxiety and stress"]),
    ("chiyo-churchill",     "Chiyo Churchill",     "LMFT",        "Therapist", "chiyo.jpg",
     ["Complex trauma", "Intrafamilial sexual abuse", "EMDR", "Neurofeedback"]),
    ("jessica-del-rosario", "Jessica Del Rosario", "LAMFT",       "Therapist", "jessica.jpg",
     ["Couples", "Families", "Gottman Method", "Military families", "Terapia en espa\\u00f1ol"]),
]

def _person(anchor, name, cred, role, img, knows):
    return ('    {\n'
            '      "@type": "Person",\n'
            '      "@id": "%s/meet-the-team.html#%s",\n'
            '      "name": "%s",\n'
            '      "honorificSuffix": "%s",\n'
            '      "jobTitle": "%s",\n'
            '      "image": "%s/assets/img/%s",\n'
            '      "url": "%s/meet-the-team.html#%s",\n'
            '      "worksFor": {"@id": "%s/#practice"},\n'
            '      "knowsAbout": [%s]\n'
            '    }' % (SITE, anchor, name, cred, role, SITE, img, SITE, anchor, SITE,
                       ", ".join('"%s"' % k for k in knows)))

TEAM_LD = ('<script type="application/ld+json">\n'
           '{\n'
           '  "@context": "https://schema.org",\n'
           '  "@type": "ItemList",\n'
           '  "name": "Clinicians at REWind Counseling",\n'
           '  "itemListElement": [\n'
           + ",\n".join(_person(*t) for t in TEAM) + '\n'
           '  ]\n'
           '}\n'
           '</script>')


# ---------------------------------------------------------------------------
# Google Ads tag. Conversion ID supplied by Rachel 2026-12-20 for the Google
# Ads account she is setting up. Loads async, so it cannot block rendering or
# break the no-JS fallback.
#
# The base tag only. Google's email also supplied a "Page views" conversion
# event (label 8kGTCPO6ndEdEPLQ97tF) that fires on every page load, which would
# count every pageview as a conversion and leave Smart Bidding optimising for
# nothing useful. Booking happens on clientsecure.me, a different origin we
# cannot see into, so the meaningful conversion is the outbound click on a
# booking button or a phone number. Not wired up yet, pending a decision.
# ---------------------------------------------------------------------------

ADS_ID = "AW-18647738482"
# Conversion label from the same Google Ads email. Used in assets/js/site.js,
# which fires it on clicks to the booking portal, a phone number or the inbox.
ADS_CONVERSION = "AW-18647738482/8kGTCPO6ndEdEPLQ97tF"

GTAG = '''<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=%(id)s"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', '%(id)s');
</script>
<!-- end Google tag -->''' % {"id": ADS_ID}
