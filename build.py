"""Builds the Horde Heist website (German at the root, English in /en/). Edit the texts here, then: python3 build.py"""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
NAME = "Steven Kelm"
ADDRESS = ["c/o MDC#1964", "Welserstraße 3", "87463 Dietmannsried"]
EMAIL = "Kelmsteven8@gmail.com"
UPDATED = {"de": "29. November 2026", "en": "29 November 2026"}

PAGES = {
    "home": {"de": "index.html", "en": "en/index.html"},
    "privacy": {"de": "datenschutz.html", "en": "en/privacy.html"},
    "support": {"de": "support.html", "en": "en/support.html"},
    "imprint": {"de": "impressum.html", "en": "en/imprint.html"},
}
NAV = {"de": [("support", "Support"), ("privacy", "Datenschutz"), ("imprint", "Impressum")],
       "en": [("support", "Support"), ("privacy", "Privacy"), ("imprint", "Imprint")]}


def link(page, lang, here):
    target = PAGES[page][lang]
    prefix = "../" if here.startswith("en/") else ""
    return prefix + target


def asset(path, here):
    return ("../" if here.startswith("en/") else "") + path


def page(lang, key, title, desc, body):
    here = PAGES[key][lang]
    other = "en" if lang == "de" else "de"
    nav = "".join('<a href="%s"%s%s>%s</a>' % (link(p, lang, here), ' aria-current="page"' if p == key else "",
                                              ' class="hide-sm"' if p == "imprint" else "", label) for p, label in NAV[lang])
    switch = ('<span>DE</span><a href="%s" lang="en" hreflang="en">EN</a>' if lang == "de"
              else '<a href="%s" lang="de" hreflang="de">DE</a><span>EN</span>') % link(key, other, here)
    foot = " · ".join('<a href="%s">%s</a>' % (link(p, lang, here), label) for p, label in NAV[lang])
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="{asset('img/keyart.jpg', here)}">
  <link rel="alternate" hreflang="de" href="{link(key, 'de', here)}">
  <link rel="alternate" hreflang="en" href="{link(key, 'en', here)}">
  <link rel="icon" href="{asset('img/icon.png', here)}">
  <link rel="apple-touch-icon" href="{asset('img/icon.png', here)}">
  <link rel="stylesheet" href="{asset('style.css', here)}">
</head>
<body>
  <header class="top">
    <div class="wrap">
      <a class="brand" href="{link('home', lang, here)}"><img src="{asset('img/icon.png', here)}" alt="">Horde Heist</a>
      <nav class="menu">{nav}<span class="lang">{switch}</span></nav>
    </div>
  </header>
{body}
  <footer class="bottom">
    <div class="wrap">
      <span>© 2026 Horde Heist · {NAME}</span>
      <span>{foot}</span>
    </div>
  </footer>
</body>
</html>
"""


def contact_block(lang):
    return f"""<address>{NAME}<br>{'<br>'.join(ADDRESS)}<br>{'Deutschland' if lang == 'de' else 'Germany'}<br>
        {'E-Mail' if lang == 'de' else 'Email'}: <a href="mailto:{EMAIL}">{EMAIL}</a></address>"""


HOME = {
    "de": dict(
        title="Horde Heist – Klau Dörfer. Bau dein Reich.",
        desc="Als dunkler Lord Grimmel führst du eine Goblin-Horde auf Raubzug, klaust Vieh, Vorräte und ganze Gebäude und baust daraus dein Reich.",
        tag="Klau Dörfer. Bau dein Reich.",
        lead="Als dunkler Lord Grimmel führst du hundert Goblins mit einem Daumen durch die Nacht: Kühe, Vorräte, ganze Häuser – alles muss mit. Und vor dem Morgengrauen musst du zurück sein.",
        soon="Bald im App Store", soon_small="Für iPhone und iPad",
        shots_title="Ein Blick in die Nacht", shots=["01_raid3.jpg", "02_siege1.jpg", "03_rival2.jpg"],
        alts=["Die Goblin-Horde reißt ein Haus aus dem Boden", "Hundert Goblins folgen Lord Grimmel", "Angriff auf die Festung eines Rivalen"],
        feat_title="Was dich erwartet",
        features=[("raid", "Klauen statt kämpfen", "Steuere Grimmel durchs Dorf, die Horde schnappt sich alles, was nicht festgenagelt ist."),
                  ("horde", "Hundert Goblins, ein Daumen", "Ein Tropfen aus Goblins folgt dir überallhin. Eng durch Gassen, weit über Felder."),
                  ("ogre", "Oger, Schützen, Krähen", "Truppen reißen Mauern ein, holen Türme vom Himmel und fliegen über Wälle."),
                  ("defense", "Dein dunkles Reich", "Geklaute Gebäude, Mauern, Türme und Fallen – deine Festung muss Belagerungen standhalten."),
                  ("rivals", "Echte Rivalen", "Plündere die Festungen anderer Spieler und verteidige deine eigene."),
                  ("trophy", "Ligen und Trophäen", "Sammle Sterne, steig von Bronze bis zur Liga des Dunklen Königs auf.")],
        fair_title="Fair gespielt",
        fair="Alles im Spiel kannst du auch gratis erspielen. Werbung schaust du nur freiwillig, wenn du eine Belohnung willst. Kein Chat, keine echten Namen, keine E-Mail nötig."),
    "en": dict(
        title="Horde Heist – Steal villages. Build a realm.",
        desc="As the dark lord Grimmel you lead a goblin horde on raids, steal cattle, supplies and whole buildings, and build your own realm from the loot.",
        tag="Steal villages. Build a realm.",
        lead="As the dark lord Grimmel you steer a hundred goblins with one thumb through the night: cows, supplies, whole houses – everything comes along. Just be home before dawn.",
        soon="Coming soon to the App Store", soon_small="For iPhone and iPad",
        shots_title="A glimpse into the night", shots=["01_raid3_en.jpg", "02_siege1_en.jpg", "03_rival2_en.jpg"],
        alts=["The goblin horde tears a house out of the ground", "A hundred goblins follow Lord Grimmel", "Raiding a rival's fortress"],
        feat_title="What awaits you",
        features=[("raid", "Steal, don't fight", "Steer Grimmel through the village; the horde grabs everything that isn't nailed down."),
                  ("horde", "A hundred goblins, one thumb", "A droplet of goblins follows you everywhere. Tight through alleys, wide across fields."),
                  ("ogre", "Ogres, archers, crows", "Troops tear down walls, bring towers down and fly over ramparts."),
                  ("defense", "Your dark realm", "Stolen buildings, walls, towers and traps – your fortress has to survive sieges."),
                  ("rivals", "Real rivals", "Raid other players' fortresses and defend your own."),
                  ("trophy", "Leagues and trophies", "Earn stars and climb from Bronze to the Dark King League.")],
        fair_title="Played fair",
        fair="Everything in the game can be earned for free. You only watch ads when you want a reward. No chat, no real names, no email needed."),
}


def home(lang):
    t = HOME[lang]
    here = PAGES["home"][lang]
    shots = "".join(f'<img src="{asset("img/" + s, here)}" alt="{a}" loading="lazy">' for s, a in zip(t["shots"], t["alts"]))
    feats = "".join(f'<div class="card feature"><img src="{asset("img/icons/" + i + ".png", here)}" alt=""><div><h3>{h}</h3><p>{p}</p></div></div>'
                    for i, h, p in t["features"])
    body = f"""  <div class="wrap">
    <section class="hero">
      <div>
        <h1>Horde Heist</h1>
        <p class="tag">{t['tag']}</p>
        <p class="lead">{t['lead']}</p>
        <span class="badge soon"><span>{t['soon']}<small>{t['soon_small']}</small></span></span>
      </div>
      <div class="art"><img src="{asset('img/keyart.jpg', here)}" alt="Lord Grimmel"></div>
    </section>
    <section>
      <h2 class="section">{t['shots_title']}</h2>
      <div class="shots">{shots}</div>
    </section>
    <section>
      <h2 class="section">{t['feat_title']}</h2>
      <div class="features">{feats}</div>
    </section>
    <section class="fair">
      <div class="card"><h2 class="section" style="margin-top:0">{t['fair_title']}</h2><p style="margin:0">{t['fair']}</p></div>
    </section>
  </div>
"""
    return page(lang, "home", t["title"], t["desc"], body)


PRIVACY = {
    "de": [
        ("1. Kurz gesagt", "Horde Heist funktioniert ohne E-Mail, ohne echten Namen und ohne Registrierung. Wir speichern nur, was das Spiel braucht, auf Servern in der EU (Frankfurt). Werbung schaust du nur freiwillig, personalisiert wird sie nur mit deiner Einwilligung. Es gibt keinen Chat und keine Analyse-Tools."),
        ("2. Spielkonto und Spielstand", "Beim ersten Start legt die App ein anonymes Gast-Konto mit einer zufälligen Kennung an. Damit speichern wir deinen Spielstand, deine Festung (damit andere Spieler sie angreifen können), Trophäen, Kampfberichte und Liga-Ergebnisse. Rechtsgrundlage: Art. 6 Abs. 1 lit. b DSGVO (Bereitstellung des Spiels). Dienstleister: Supabase Inc., Server in der EU (Frankfurt), mit Auftragsverarbeitungsvertrag nach Art. 28 DSGVO."),
        ("3. Konto sichern mit Apple", "Wenn du in den Einstellungen „Konto sichern“ wählst, verknüpfen wir dein Gast-Konto mit einer Kennung von „Mit Apple anmelden“. So kannst du deinen Spielstand auf ein neues Gerät mitnehmen. Name und E-Mail-Adresse fragen wir dabei nicht ab."),
        ("4. Lord-Name, Melden und Blockieren", "Den Lord-Namen, den du selbst wählst, sehen andere Spieler. Namen werden automatisch gefiltert; andere Spieler können Namen melden oder dich blockieren. Meldungen speichern wir, um Missbrauch prüfen zu können. Rechtsgrundlage: Art. 6 Abs. 1 lit. b und f DSGVO (Schutz der Spieler vor beleidigenden Inhalten)."),
        ("5. Faires Spiel", "Damit niemand schummelt, prüft der Server Kämpfe und Festungen auf Plausibilität (zum Beispiel Dauer eines Kampfs, erlaubte Anzahl an Türmen) und vermerkt auffällige Fälle. Rechtsgrundlage: Art. 6 Abs. 1 lit. f DSGVO (faires Spiel für alle)."),
        ("6. Käufe", "Zahlungen wickelt Apple ab; wir erhalten keine Zahlungsdaten. Damit nur echte Käufe gutgeschrieben werden, prüfen wir jeden Kauf bei Apple und speichern Transaktions-ID, Produkt und Zeitpunkt. Rechtsgrundlage: Art. 6 Abs. 1 lit. b DSGVO."),
        ("7. Freiwillige Werbung (Google AdMob)", "Du kannst freiwillig kurze Werbeclips ansehen und bekommst dafür eine Belohnung im Spiel. Dafür nutzen wir Google AdMob (Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland). Bevor Werbung geladen wird, fragt dich Googles Einwilligungs-Fenster, ob Werbung personalisiert werden darf (Art. 6 Abs. 1 lit. a DSGVO, § 25 TDDDG). Auf dem iPhone fragt zusätzlich Apple, ob die Werbe-ID (IDFA) genutzt werden darf. Sagst du nein, zeigt Google nur nicht personalisierte Werbung. Deine Wahl kannst du jederzeit im Spiel ändern: Einstellungen → Konto &amp; Daten → „Werbe-Einwilligung“.<br><br>Google verarbeitet dabei unter anderem die Werbe-ID (nur mit Erlaubnis), die ungefähre Lage aus der IP-Adresse, Interaktionen mit der Werbung sowie Absturz- und Leistungsdaten. Google kann Daten in die USA übermitteln, gestützt auf das EU-US Data Privacy Framework. Mehr: <a href=\"https://policies.google.com/privacy\">policies.google.com/privacy</a> und <a href=\"https://policies.google.com/technologies/partner-sites\">So nutzt Google Daten aus Apps seiner Partner</a>."),
        ("8. Auf deinem Gerät", "Einstellungen wie Musik, Haptik, Händigkeit und Sprache speichern wir nur auf deinem Gerät. Den Anmelde-Schlüssel für dein Konto speichern wir im Schlüsselbund des Geräts."),
        ("9. Speicherdauer und Löschen", "Spieldaten speichern wir, solange dein Konto besteht. Unter Einstellungen → Konto &amp; Daten → „Konto löschen“ löschst du dein Konto samt Spielstand, Festung und Namen sofort. Kaufbelege bewahren wir nur so lange auf, wie es gesetzlich nötig ist; danach sind sie keinem Konto mehr zugeordnet."),
        ("10. Deine Rechte", "Du hast das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch. Eine Einwilligung kannst du jederzeit für die Zukunft widerrufen. Außerdem kannst du dich bei einer Datenschutz-Aufsichtsbehörde beschweren, zum Beispiel beim Bayerischen Landesamt für Datenschutzaufsicht (BayLDA). Schreib uns einfach an <a href=\"mailto:%s\">%s</a>." % (EMAIL, EMAIL)),
        ("11. Kinder", "Wir erheben wissentlich keine personenbezogenen Daten von Kindern unter 16 Jahren über das hinaus, was für das Spiel nötig ist. Personalisierte Werbung setzt eine Einwilligung voraus."),
        ("12. Änderungen", "Ändert sich das Spiel, passen wir diese Erklärung an. Es gilt die hier veröffentlichte Fassung."),
    ],
    "en": [
        ("1. In short", "Horde Heist works without an email address, without your real name and without registration. We only store what the game needs, on servers in the EU (Frankfurt). Ads are always optional and only personalised with your consent. There is no chat and there are no analytics tools."),
        ("2. Game account and progress", "On first launch the app creates an anonymous guest account with a random ID. With it we store your progress, your fortress (so other players can raid it), trophies, battle reports and league results. Legal basis: Art. 6(1)(b) GDPR (providing the game). Processor: Supabase Inc., servers in the EU (Frankfurt), under a data processing agreement according to Art. 28 GDPR."),
        ("3. Secure your account with Apple", "If you choose “Secure account” in the settings, we link your guest account to a “Sign in with Apple” identifier so you can move your progress to a new device. We never request your name or email address."),
        ("4. Lord name, reporting and blocking", "The lord name you choose is visible to other players. Names are filtered automatically; other players can report names or block you. We store reports to review abuse. Legal basis: Art. 6(1)(b) and (f) GDPR (protecting players from offensive content)."),
        ("5. Fair play", "To keep the game fair, the server checks battles and fortresses for plausibility (for example the length of a battle or the allowed number of towers) and notes suspicious cases. Legal basis: Art. 6(1)(f) GDPR (fair play for everyone)."),
        ("6. Purchases", "Payments are processed by Apple; we never receive payment details. To credit only genuine purchases we verify each one with Apple and store the transaction ID, product and time. Legal basis: Art. 6(1)(b) GDPR."),
        ("7. Optional rewarded ads (Google AdMob)", "You can choose to watch short ads for an in-game reward. These are provided by Google AdMob (Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Ireland). Before any ad is loaded, Google's consent form asks whether ads may be personalised (Art. 6(1)(a) GDPR). On iPhone, Apple also asks whether the advertising identifier (IDFA) may be used. Without consent, only non-personalised ads are shown. You can change your choice at any time in the game: Settings → Account &amp; data → “Ad consent”.<br><br>Google processes, among other things, the advertising identifier (only with permission), approximate location derived from the IP address, ad interactions, and crash and performance data. Google may transfer data to the US under the EU-US Data Privacy Framework. More: <a href=\"https://policies.google.com/privacy\">policies.google.com/privacy</a> and <a href=\"https://policies.google.com/technologies/partner-sites\">How Google uses information from apps that use its services</a>."),
        ("8. On your device", "Settings such as music, haptics, handedness and language are stored on your device only. The sign-in token for your account is kept in the device keychain."),
        ("9. Retention and deletion", "We keep game data as long as your account exists. Settings → Account &amp; data → “Delete account” deletes your account, progress, fortress and name immediately. Purchase records are kept only as long as legally required and are then no longer linked to any account."),
        ("10. Your rights", "You have the right of access, rectification, erasure, restriction of processing, data portability and objection. You can withdraw consent at any time with effect for the future, and you may lodge a complaint with a data protection supervisory authority, for example the Bavarian Data Protection Authority (BayLDA). Just write to <a href=\"mailto:%s\">%s</a>." % (EMAIL, EMAIL)),
        ("11. Children", "We do not knowingly collect personal data from children under 16 beyond what the game needs. Personalised ads require consent."),
        ("12. Changes", "If the game changes, we update this policy. The version published here applies."),
    ],
}


def privacy(lang):
    head = {"de": ("Datenschutzerklärung", "Datenschutzerklärung – Horde Heist", "Stand", "Verantwortlich"),
            "en": ("Privacy Policy", "Privacy Policy – Horde Heist", "Last updated", "Controller")}[lang]
    secs = "".join(f"<h2>{h}</h2><p>{p}</p>" for h, p in PRIVACY[lang])
    body = f"""  <main class="doc wrap narrow">
    <h1>{head[0]}</h1>
    <p class="meta">Horde Heist · {head[2]}: {UPDATED[lang]}</p>
    <div class="card"><strong>{head[3]}</strong><br>{contact_block(lang)}</div>
    {secs}
  </main>
"""
    return page(lang, "privacy", head[1], head[1], body)


FAQ = {
    "de": [("Wie nehme ich meinen Spielstand auf ein neues Gerät mit?", "Auf dem alten Gerät: Einstellungen → Konto &amp; Daten → „Konto sichern“ und mit Apple anmelden. Auf dem neuen Gerät: Einstellungen → Konto &amp; Daten → „Spielstand von anderem Gerät“ und mit derselben Apple-ID anmelden."),
           ("Ein Kauf fehlt. Was tun?", "Starte das Spiel einmal neu – offene Käufe werden beim Start automatisch nachgeliefert. Auf einem neuen Gerät hilft im Shop „Käufe wiederherstellen“. Fehlt der Kauf dann noch, schick uns die Bestellnummer aus deiner Apple-Kaufbestätigung."),
           ("Wie lange gilt der Schurken-Pass?", "Eine Saison dauert einen Kalendermonat. Der Pass gilt bis Monatsende; danach beginnt eine neue Saison und der Pass kann neu gekauft werden. Abgeholte Belohnungen behältst du."),
           ("Wann setzen sich Tagesaufgaben zurück?", "Täglich um Mitternacht Weltzeit (UTC), in Deutschland also um 1 Uhr, im Sommer um 2 Uhr."),
           ("Wie ändere ich meine Werbe-Einwilligung?", "Einstellungen → Konto &amp; Daten → „Werbe-Einwilligung“. Werbung ist immer freiwillig: Du schaust sie nur, wenn du eine Belohnung willst."),
           ("Wie lösche ich mein Konto?", "Einstellungen → Konto &amp; Daten → „Konto löschen“. Konto, Spielstand, Festung und Name werden sofort gelöscht. Das lässt sich nicht rückgängig machen."),
           ("Jemand hat einen beleidigenden Namen oder schummelt.", "Tippe den Lord an und wähle „Melden“ oder „Blockieren“. Wir prüfen gemeldete Fälle."),
           ("Wie stelle ich die Sprache um?", "Das Spiel folgt der Sprache deines Geräts. Ändern kannst du sie unter Einstellungen → „Sprache“.")],
    "en": [("How do I move my progress to a new device?", "On the old device: Settings → Account &amp; data → “Secure account” and sign in with Apple. On the new device: Settings → Account &amp; data → “Progress from another device” and sign in with the same Apple ID."),
           ("A purchase is missing.", "Restart the game – pending purchases are delivered automatically on launch. On a new device, use “Restore purchases” in the shop. If it is still missing, send us the order ID from Apple's receipt email."),
           ("How long does the Villain Pass last?", "A season lasts one calendar month. The pass is valid until the end of the month; then a new season starts and the pass can be bought again. Rewards you collected stay yours."),
           ("When do daily tasks reset?", "Every day at midnight UTC."),
           ("How do I change my ad consent?", "Settings → Account &amp; data → “Ad consent”. Ads are always optional: you only watch one when you want a reward."),
           ("How do I delete my account?", "Settings → Account &amp; data → “Delete account”. Your account, progress, fortress and name are deleted immediately. This cannot be undone."),
           ("Someone has an offensive name or cheats.", "Tap the lord and choose “Report” or “Block”. We review reported cases."),
           ("How do I change the language?", "The game follows your device language. You can change it under Settings → “Language”.")],
}


def support(lang):
    t = {"de": ("Support", "Support – Horde Heist", "Probleme, Fragen oder Ideen? Schreib uns – am schnellsten helfen wir, wenn du deinen Lord-Namen und dein Gerät (z. B. iPhone 15, iOS 18) nennst.", "E-Mail schreiben", "Häufige Fragen", "Antwort meist innerhalb von 1–2 Tagen"),
         "en": ("Support", "Support – Horde Heist", "Problems, questions or ideas? Write to us – please include your lord name and your device (e.g. iPhone 15, iOS 18).", "Send an email", "Frequently asked questions", "We usually reply within 1–2 days")}[lang]
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ[lang])
    body = f"""  <main class="doc wrap narrow">
    <h1>{t[0]}</h1>
    <p class="meta">{t[2]}</p>
    <div class="contact"><a class="badge" href="mailto:{EMAIL}?subject=Horde%20Heist">{t[3]}</a><span class="meta" style="margin:0">{EMAIL}<br>{t[5]}</span></div>
    <h2>{t[4]}</h2>
    {faq}
  </main>
"""
    return page(lang, "support", t[1], t[1], body)


def imprint(lang):
    if lang == "de":
        body = f"""  <main class="doc wrap narrow">
    <h1>Impressum</h1>
    <p class="meta">Angaben gemäß § 5 DDG</p>
    <div class="card">{contact_block('de')}</div>
    <h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2>
    <p>{NAME}, Anschrift wie oben</p>
    <h2>Verbraucherstreitbeilegung</h2>
    <p>Wir sind nicht bereit und nicht verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>
  </main>
"""
        return page("de", "imprint", "Impressum – Horde Heist", "Impressum von Horde Heist", body)
    body = f"""  <main class="doc wrap narrow">
    <h1>Imprint</h1>
    <p class="meta">Information according to § 5 DDG (German Digital Services Act)</p>
    <div class="card">{contact_block('en')}</div>
    <h2>Responsible for content (§ 18(2) MStV)</h2>
    <p>{NAME}, address as above</p>
    <h2>Consumer dispute resolution</h2>
    <p>We are neither willing nor obliged to take part in dispute resolution proceedings before a consumer arbitration board.</p>
  </main>
"""
    return page("en", "imprint", "Imprint – Horde Heist", "Imprint of Horde Heist", body)


def main():
    os.makedirs(os.path.join(ROOT, "en"), exist_ok=True)
    for lang in ("de", "en"):
        for key, make in (("home", home), ("privacy", privacy), ("support", support), ("imprint", imprint)):
            with open(os.path.join(ROOT, PAGES[key][lang]), "w", encoding="utf-8") as f:
                f.write(make(lang))
    # Old English link (privacy.html) keeps working.
    with open(os.path.join(ROOT, "privacy.html"), "w", encoding="utf-8") as f:
        f.write('<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=en/privacy.html">'
                '<link rel="canonical" href="en/privacy.html"><a href="en/privacy.html">Privacy Policy</a>\n')
    print("built")


if __name__ == "__main__":
    main()
