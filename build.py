"""Builds the Horde Heist website (German at the root, English in /en/). Edit the texts here, then: python3 build.py"""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
NAME = "Steven Kelm"
ADDRESS = ["c/o MDC#1964", "Welserstraße 3", "87463 Dietmannsried"]
EMAIL = "Kelmsteven8@gmail.com"
APPLE_APP_ID = "6840574200"
APP_STORE_URL = f"https://apps.apple.com/app/id{APPLE_APP_ID}"
UPDATED = {"de": "8. Dezember 2026", "en": "8 December 2026"}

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
  <meta name="apple-itunes-app" content="app-id={APPLE_APP_ID}">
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
        title="Horde Heist: Diebesgilde – Klau Gold. Bau deine Gilde.",
        desc="Idle-Spiel mit Live-Raubzügen: Gründe als dunkler Lord Grimmel eine Goblin-Diebesgilde, plündere nachts ganze Dörfer, sammle 12 Meisterdiebe und verdiene Gold auch im Schlaf.",
        tag="Klau Gold. Bau deine Gilde.",
        lead="Warum Burgen stürmen, wenn man sie einfach leerräumen kann? Gründe als dunkler Lord Grimmel die gerissenste Goblin-Diebesgilde des Landes: Deine Bande scheffelt rund um die Uhr Gold – und nachts führst du sie persönlich auf Live-Raubzüge durch ganze Dörfer.",
        cta="Im App Store laden", cta_small="Kostenlos für iPhone &amp; iPad",
        shots_title="Ein Blick ins Versteck & in die Nacht", shots=["01_guild_de.jpg", "02_village_de.jpg", "03_heroes_de.jpg"],
        alts=["Die Goblin-Diebesgilde mit Schatzkiste und geklauten Gebäuden", "Nächtlicher Live-Raubzug durch ein Dorf mit Kühen und Wachen", "Sammle und verbessere 12 einzigartige Meisterdiebe"],
        feat_title="Was dich erwartet",
        features=[("building", "Klauen statt Bauen", "Bäckerei, Taverne, Schmiede, Bank und Königsburg: Neue Betriebe gibt es nur durch Raubzüge – direkt vom Himmel in dein Versteck."),
                  ("raid", "Live-Raubzüge bei Nacht", "Steuere deine Goblin-Bande durch Dörfer, die jedes Mal neu entstehen. Schnapp dir Kühe, Fässer und Truhen vor Sonnenaufgang!"),
                  ("goblin", "12 Meisterdiebe sammeln", "Von Finger-Fritz über Spitzel-Paula bis zum legendären Schattenkönig – jeder Meisterdieb stärkt deine Gilde dauerhaft."),
                  ("torch", "Fahndung & Spitzel", "Fang schleichende Spitzel und seltene Gold-Spitzel ab, bevor die Stadtwache eine Razzia startet."),
                  ("coin", "Gold auch im Schlaf", "Deine Diebe arbeiten weiter, wenn die App zu ist. Bau den Tresor aus und schalte im Ruhm-Shop dauerhafte Prestige-Boni frei."),
                  ("trophy", "Album, Aufträge & Pass", "Fülle 4 Schatz-Sätze im Beute-Album, hol dir Tages- und Sternen-Truhen und spiele 28-Tage-Saisons im Beutezug-Pass.")],
        fair_title="Fair gespielt",
        fair="Alles im Spiel kannst du auch gratis erspielen – den legendären Schattenkönig gibt es sogar ausschließlich durch gute Raubzüge. Werbung ist zu 100 % freiwillig, Truhen-Chancen stehen vor jedem Kauf klar im Spiel. Kein Chat, keine echten Namen, keine E-Mail nötig."),
    "en": dict(
        title="Horde Heist: Thieves' Guild – Steal gold. Build your guild.",
        desc="Idle game meets live raids: as dark lord Grimmel, build a goblin thieves' guild, raid procedurally generated villages by night, collect 12 master thieves and earn gold while you sleep.",
        tag="Steal gold. Build your guild.",
        lead="Why storm castles when you can simply empty them? Found the sneakiest goblin thieves' guild in the land: your gang earns gold around the clock – and at night you lead them yourself on live raids through entire villages.",
        cta="Download on the App Store", cta_small="Free for iPhone &amp; iPad",
        shots_title="A glimpse into the hideout & night raids", shots=["01_guild_en.jpg", "02_village_en.jpg", "03_heroes_en.jpg"],
        alts=["The goblin thieves' guild hideout with stolen buildings and treasure chest", "Night-time live raid through a village with cows and guards", "Collect and upgrade 12 unique master thieves"],
        feat_title="What awaits you",
        features=[("building", "Steal, don't build", "Bakery, tavern, forge, bank and royal castle: new businesses are stolen on raids and drop straight into your hideout."),
                  ("raid", "Live night raids", "Lead your goblin gang through villages generated fresh every run. Grab cows, kegs and chests before sunrise!"),
                  ("goblin", "Collect 12 Master Thieves", "From Finger Fritz and Spy Paula to the legendary Shadow King – every master thief boosts your guild permanently."),
                  ("torch", "Heat & sneaky spies", "Catch sneaking spies and rare golden spies before the city watch raids your treasury."),
                  ("coin", "Gold while you sleep", "Your thieves keep stealing offline. Upgrade your vault and unlock permanent prestige perks in the Fame Shop."),
                  ("trophy", "Album, Tasks & Pass", "Complete 4 treasure sets in the Loot Album, crack Star & Daily Chests and progress through 28-day Loot Pass seasons.")],
        fair_title="Played fair",
        fair="Everything in the game can be earned for free – the legendary Shadow King is only unlocked through skilled raids. Ads are 100% optional, and chest odds are always shown before purchase. No chat, no real names, no email needed."),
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
        <a class="badge" href="{APP_STORE_URL}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18.71 19.5c-.83 1.24-1.71 2.45-3.05 2.47-1.34.03-1.77-.79-3.29-.79-1.53 0-2 .77-3.27.82-1.31.05-2.3-1.32-3.14-2.53C4.25 17 2.94 12.45 4.7 9.39c.87-1.52 2.43-2.48 4.12-2.51 1.28-.02 2.5.87 3.29.87.78 0 2.26-1.07 3.81-.91.65.03 2.47.26 3.64 1.98-.09.06-2.17 1.28-2.15 3.81.03 3.02 2.65 4.03 2.68 4.04-.03.07-.42 1.44-1.38 2.83M15.96 6.32c.67-.81 1.12-1.94 1-3.07-.96.04-2.13.64-2.82 1.45-.62.71-1.16 1.86-1.01 2.96 1.07.08 2.16-.54 2.83-1.34"/></svg><span>{t['cta']}<small>{t['cta_small']}</small></span></a>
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
        ("1. Kurz gesagt", "Horde Heist funktioniert ohne E-Mail-Adresse, ohne echten Namen und ohne Registrierung. Wir speichern deinen Spielstand auf Servern in der EU (Frankfurt). Werbung schaust du ausschließlich freiwillig, und personalisierte Werbung wird nur nach deiner ausdrücklichen Einwilligung geladen. Es gibt keinen Chat."),
        ("2. Spielkonto und Cloud-Speicher", "Beim ersten Start legt die App ein anonymes Gast-Konto mit einer zufälligen Kennung (UUID) an. Darüber sichern wir deinen Spielstand der Diebesgilde (Gold, geklaute Betriebe, Meisterdiebe, Beute-Album, Ruhm, Pass-Fortschritt und Edelsteine) in der Cloud, damit dein Fortschritt geschützt bleibt. Rechtsgrundlage: Art. 6 Abs. 1 lit. b DSGVO (Bereitstellung des Spiels). Dienstleister: Supabase Inc., Serverstandort EU (Frankfurt am Main), auf Grundlage eines Auftragsverarbeitungsvertrags nach Art. 28 DSGVO."),
        ("3. Konto sichern (Sign in with Apple / Gerätewechsel)", "Wenn du unter Einstellungen → „Konto“ die Sicherung aktivierst, verknüpfen wir dein anonymes Gast-Konto mit einer verschlüsselten Kennung deines Apple-Kontos (Sign in with Apple). Name und E-Mail-Adresse fragen wir dabei nicht ab. So kannst du deine Gilde jederzeit auf ein neues Gerät übernehmen. Rechtsgrundlage: Art. 6 Abs. 1 lit. b DSGVO."),
        ("4. Anonyme Spiel-Statistiken und Live-Events", "Um Balance, Einstieg und Stabilität zu verbessern, übermittelt die App rein anonyme Ereigniszähler (z. B. Spieltag seit Installation, abgeschlossener Tutorial-Schritt, Raubzug-Art, freiwillig gesehene Werbung, Kauf eines Pakets) an unseren eigenen EU-Server (Supabase). Es werden keine Drittanbieter-Analyse-SDKs eingesetzt und keine Klarnamen oder Kontaktinfos gespeichert. Außerdem ruft die App beim Start aktuelle Event-Daten (z. B. Wochenend-Beutezüge) vom Server ab. Rechtsgrundlage: Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an Betrieb und Verbesserung des Spiels)."),
        ("5. In-App-Käufe und Belegprüfung", "Zahlungen werden vollständig über den Apple App Store bzw. Google Play abgewickelt; wir erhalten zu keinem Zeitpunkt Zahlungs- oder Bankdaten. Um echte Käufe zuverlässig gutzuschreiben und Betrug zu verhindern, prüfen wir den Kaufbeleg serverseitig beim jeweiligen Store und speichern Transaktions-ID, Produkt-ID und Zeitpunkt. Rechtsgrundlage: Art. 6 Abs. 1 lit. b DSGVO."),
        ("6. Freiwillige Werbung (Google AdMob) &amp; iOS App Tracking Transparency (ATT)", "Du kannst freiwillig kurze Werbeclips ansehen, um im Spiel eine Belohnung zu erhalten (z. B. Goldrausch, doppelte Offline- oder Raubzug-Beute, Gratis-Truhe oder Fahndung abbauen). Dafür nutzen wir Google AdMob (Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland).<br><br>Bevor Werbung geladen wird, fragt dich im EWR/UK Googles Einwilligungs-Dialog (UMP), ob Werbung personalisiert werden darf (Art. 6 Abs. 1 lit. a DSGVO, § 25 TDDDG). Auf iPhone und iPad fragt zusätzlich der offizielle Apple-ATT-Dialog, ob die Werbe-ID (IDFA) genutzt werden darf. Lehnst du ab, zeigt Google nur nicht personalisierte Werbung – du bekommst trotzdem jede Belohnung. Deine Einwilligung kannst du jederzeit ändern unter Einstellungen (Zahnrad) → „Werbung“ sowie in den iOS-/Android-Systemeinstellungen.<br><br>Google verarbeitet dabei unter anderem die Werbe-ID (nur mit Erlaubnis), eine ungefähre Standortangabe aus der IP-Adresse, Werbe-Interaktionen sowie Absturz- und Leistungsdaten des Werbe-SDKs. Eine Übermittlung in die USA erfolgt auf Grundlage des EU-US Data Privacy Framework. Weitere Infos: <a href=\"https://policies.google.com/privacy\">policies.google.com/privacy</a> und <a href=\"https://policies.google.com/technologies/partner-sites\">So nutzt Google Daten aus Apps seiner Partner</a>."),
        ("7. Lokale Daten und Push-Erinnerungen", "Einstellungen wie Musik, Soundeffekte, Vibration und Sprache sowie eine lokale Kopie deines Spielstands bleiben auf deinem Gerät. Der Anmelde-Schlüssel für dein Konto liegt sicher im Schlüsselbund des Geräts. Wenn du Erinnerungen erlaubst (z. B. „Tresor voll“ oder „Gratis-Truhe bereit“), werden diese ausschließlich lokal auf deinem Gerät geplant – es werden keine Push-Token an Server übertragen. Du kannst Erinnerungen jederzeit in den Spiel- oder Geräteeinstellungen deaktivieren."),
        ("8. Zufallsbelohnungen (Truhen)", "Für optionale Truhen gegen Edelsteine werden alle Gewinnchancen transparent vor jedem Kauf im Spiel angezeigt. In Ländern mit gesetzlichem Verbot bezahlter Zufallsbelohnungen (derzeit z. B. Belgien) sind bezahlte Zufalls-Truhen automatisch deaktiviert."),
        ("9. Speicherdauer und Konto löschen", "Wir speichern deine Spieldaten, solange dein Konto besteht. Du kannst dein Online-Konto samt Cloud-Spielstand jederzeit direkt in der App sofort und endgültig löschen unter: <strong>Einstellungen (Zahnrad) → Konto → „Löschen“</strong>. Alternativ kannst du die Löschung jederzeit formlos per E-Mail an <a href=\"mailto:%s\">%s</a> anfordern. Gesetzlich aufzubewahrende Kaufbelege werden nach Kontolöschung nicht mehr deinem Konto zugeordnet." % (EMAIL, EMAIL)),
        ("10. Deine Rechte", "Du hast das Recht auf Auskunft (Art. 15 DSGVO), Berichtigung (Art. 16), Löschung (Art. 17), Einschränkung der Verarbeitung (Art. 18), Datenübertragbarkeit (Art. 20) und Widerspruch (Art. 21). Eine erteilte Einwilligung kannst du jederzeit mit Wirkung für die Zukunft widerrufen. Zudem hast du ein Beschwerderecht bei einer Datenschutz-Aufsichtsbehörde, z. B. beim Bayerischen Landesamt für Datenschutzaufsicht (BayLDA). Kontakt: <a href=\"mailto:%s\">%s</a>." % (EMAIL, EMAIL)),
        ("11. Kinder", "Das Spiel richtet sich nicht gezielt an Kinder unter 13 Jahren. Wir erheben wissentlich keine personenbezogenen Daten von Kindern unter 16 Jahren über das für den Spielbetrieb Nötige hinaus. Personalisierte Werbung erfolgt nur nach Einwilligung."),
        ("12. Änderungen", "Wenn sich Funktionen oder rechtliche Vorgaben ändern, aktualisieren wir diese Datenschutzerklärung. Es gilt stets die hier veröffentlichte Fassung."),
    ],
    "en": [
        ("1. In short", "Horde Heist works without an email address, without your real name and without registration. Your progress is backed up on servers in the EU (Frankfurt). Ads are 100% optional, and personalised ads are only loaded with your explicit consent. There is no chat."),
        ("2. Game account and cloud save", "On first launch the app creates an anonymous guest account with a random identifier (UUID). We use it to back up your Thieves' Guild progress (gold, stolen businesses, master thieves, loot album, fame, pass progress and gems) in the cloud so your guild stays safe. Legal basis: Art. 6(1)(b) GDPR (providing the game). Processor: Supabase Inc., EU servers (Frankfurt), under a data processing agreement (Art. 28 GDPR)."),
        ("3. Secure your account (Sign in with Apple / new device)", "If you choose “Account” → “Secure progress” in Settings, we link your anonymous guest account to an encrypted Sign in with Apple identifier so you can transfer your guild to a new device. We never request your name or email address. Legal basis: Art. 6(1)(b) GDPR."),
        ("4. Anonymous gameplay statistics &amp; live events", "To improve game balance, onboarding and stability, the app sends strictly anonymous milestone counts (e.g. days since install, tutorial step completed, raid type, optional ad watched, pack purchased) to our own EU server (Supabase). We do not use third-party analytics SDKs and never collect real names or contact details. The app also fetches live event schedules (e.g. weekend raid events) on launch. Legal basis: Art. 6(1)(f) GDPR (legitimate interest in operating and improving the game)."),
        ("5. In-app purchases &amp; receipt verification", "Payments are processed exclusively by the Apple App Store or Google Play; we never receive payment or banking details. To credit genuine purchases reliably and prevent fraud, we verify purchase receipts server-side and store transaction ID, product ID and timestamp. Legal basis: Art. 6(1)(b) GDPR."),
        ("6. Optional rewarded ads (Google AdMob) &amp; iOS App Tracking Transparency (ATT)", "You may choose to watch short ads for in-game rewards (such as Gold Rush, double offline or raid loot, free chest or heat reduction). Ads are served by Google AdMob (Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Ireland).<br><br>Before any ad is loaded, Google's consent form (UMP) asks users in the EEA/UK whether ads may be personalised (Art. 6(1)(a) GDPR). On iPhone and iPad, Apple's official App Tracking Transparency (ATT) prompt also asks whether the advertising identifier (IDFA) may be used. If you decline, only non-personalised ads are shown and you still receive every reward. You can change your choice anytime under Settings (gear) → “Ads” as well as in your iOS/Android system settings.<br><br>Google may process the advertising identifier (only with permission), approximate location derived from the IP address, ad interactions, and SDK crash/performance data. Data transfers to the US rely on the EU-US Data Privacy Framework. More info: <a href=\"https://policies.google.com/privacy\">policies.google.com/privacy</a> and <a href=\"https://policies.google.com/technologies/partner-sites\">How Google uses information from apps that use its services</a>."),
        ("7. Local device storage &amp; reminders", "Settings such as music, sound effects, haptics and language, plus a local copy of your save, remain on your device. Your account token is stored securely in the device keychain. If you enable reminders (e.g. “Vault full” or “Free chest ready”), they are scheduled strictly locally on your device without any remote push token. You can disable reminders anytime in the game or device settings."),
        ("8. Random rewards (chests)", "For optional gem chests, exact drop odds are clearly displayed in-game before every purchase. In countries restricting paid random rewards (such as Belgium), paid random chests are automatically disabled."),
        ("9. Retention and account deletion", "We keep your game data for as long as your account exists. You can permanently delete your online account and cloud save immediately at any time inside the app via <strong>Settings (gear) → Account → “Delete”</strong>. Alternatively, you may request deletion by emailing <a href=\"mailto:%s\">%s</a>. Any purchase records retained for legal compliance are unlinked from your account." % (EMAIL, EMAIL)),
        ("10. Your rights", "You have the right of access (Art. 15 GDPR), rectification (Art. 16), erasure (Art. 17), restriction (Art. 18), data portability (Art. 20) and objection (Art. 21). You may withdraw consent at any time for the future and lodge a complaint with a supervisory authority, e.g. the Bavarian Data Protection Authority (BayLDA). Contact: <a href=\"mailto:%s\">%s</a>." % (EMAIL, EMAIL)),
        ("11. Children", "The game is not directed at children under 13. We do not knowingly collect personal data from children under 16 beyond what is required to run the game. Personalised ads require consent."),
        ("12. Changes", "We update this Privacy Policy whenever features or legal requirements change. The version published on this page applies."),
    ],
}


def privacy(lang):
    head = {"de": ("Datenschutzerklärung", "Datenschutzerklärung – Horde Heist", "Stand", "Verantwortlich"),
            "en": ("Privacy Policy", "Privacy Policy – Horde Heist", "Last updated", "Controller")}[lang]
    secs = "".join(
        f'<h2 id="{"loeschung" if lang == "de" else "deletion"}">{h}</h2><p>{p}</p>'
        if h.startswith("9.")
        else f"<h2>{h}</h2><p>{p}</p>"
        for h, p in PRIVACY[lang]
    )
    body = f"""  <main class="doc wrap narrow">
    <h1>{head[0]}</h1>
    <p class="meta">Horde Heist · {head[2]}: {UPDATED[lang]}</p>
    <div class="card"><strong>{head[3]}</strong><br>{contact_block(lang)}</div>
    {secs}
  </main>
"""
    return page(lang, "privacy", head[1], head[1], body)


FAQ = {
    "de": [("Wie nehme ich meine Diebesgilde auf ein neues Gerät mit?", "Auf dem alten Gerät: Einstellungen (Zahnrad) → „Konto“ → „Fortschritt sichern“ und mit Apple anmelden. Auf dem neuen Gerät: Einstellungen → „Konto“ → „Anmelden“ und mit demselben Konto anmelden – dein Cloud-Spielstand wird geladen."),
           ("Ein Kauf fehlt. Was tun?", "Starte das Spiel einmal neu – offene Käufe werden beim Start automatisch nachgeliefert. Auf einem neuen Gerät tippst du auf Einstellungen (Zahnrad) → „Wiederherstellen“. Fehlt der Kauf danach noch, schick uns bitte die Bestellnummer aus deiner App-Store-/Play-Store-Kaufbestätigung."),
           ("Wie lange gilt der Beutezug-Pass?", "Eine Saison dauert 28 Tage. Der Kauf schaltet die Gold-Spur für die laufende Saison frei – bereits erreichte Stufen kannst du sofort mit einsacken! Danach startet die nächste Saison bei 0 Punkten. Alle abgeholten Belohnungen behältst du dauerhaft."),
           ("Was behalte ich beim Weiterziehen (Prestige)?", "Beim Weiterziehen in eine neue Gegend starten Gold, Betriebe und einfache Diebe neu – dafür bekommst du dauerhaft Ruhm (+25 % Gold pro Punkt) sowie Ruhm-Punkte für den Ruhm-Shop. Deine Edelsteine, Meisterdiebe, Fähigkeiten, dein Tresor und dein Beute-Album bleiben komplett erhalten!"),
           ("Wann setzen sich Tagesaufträge und die Video-Bonus-Leiter zurück?", "Täglich um 00:00 Uhr Weltzeit (UTC), also in Deutschland um 1 Uhr im Winter bzw. 2 Uhr im Sommer."),
           ("Wie ändere ich meine Werbe-Einwilligung oder Erinnerungen?", "Tippe oben rechts auf das Zahnrad (Einstellungen). Dort kannst du „Werbung“ (Einwilligung), „Erinnerungen“, Musik, Soundeffekte, Vibration und die Sprache jederzeit umstellen."),
           ("Wie lösche ich mein Konto und alle Daten?", "Einstellungen (Zahnrad) → „Konto“ → „Löschen“. Dein Online-Konto, dein Cloud-Spielstand und der lokale Spielstand auf dem Gerät werden sofort und endgültig gelöscht. Du kannst uns dafür auch jederzeit per E-Mail schreiben."),
           ("Wie stelle ich die Sprache um?", "Das Spiel startet automatisch in der Sprache deines Geräts (Deutsch oder Englisch). Du kannst sie jederzeit unter Einstellungen (Zahnrad) → „Sprache“ umschalten.")],
    "en": [("How do I move my Thieves' Guild to a new device?", "On your old device: Settings (gear) → “Account” → “Secure progress” and sign in with Apple. On the new device: Settings → “Account” → “Sign in” with the same account to load your cloud save."),
           ("A purchase is missing. What should I do?", "Restart the game – pending orders are delivered automatically on launch. On a new device, open Settings (gear) → “Restore”. If it is still missing, email us the order ID from your App Store or Google Play receipt."),
           ("How long does the Loot Pass last?", "Each season runs for 28 days. Buying the Gold Track unlocks all gold rewards for the current season – including steps you already reached! Collected rewards stay yours forever."),
           ("What do I keep when moving on (prestige)?", "Gold, buildings and regular thieves start fresh in the new region, while you earn permanent Fame (+25% gold per point) and Fame Shop perks. Your gems, master thieves, raid skills, vault and loot album are always kept!"),
           ("When do daily tasks and the daily video ladder reset?", "Every day at 00:00 UTC."),
           ("How do I change my ad consent or reminders?", "Tap the gear icon (Settings) in the top right. You can change “Ads” (consent), “Reminders”, music, sound effects, haptics and language at any time."),
           ("How do I delete my account and data?", "Open Settings (gear) → “Account” → “Delete”. Your online account, cloud save and local guild save are permanently deleted right away. You can also request deletion anytime via email."),
           ("How do I change the language?", "The game follows your device language (English or German). You can switch anytime under Settings (gear) → “Language”.")],
}


def support(lang):
    t = {"de": ("Support", "Support – Horde Heist", "Probleme, Fragen oder Ideen? Schreib uns – am schnellsten helfen wir, wenn du dein Gerät (z. B. iPhone 15, iOS 18) und kurz dein Anliegen nennst.", "E-Mail schreiben", "Häufige Fragen", "Antwort meist innerhalb von 1–2 Tagen"),
         "en": ("Support", "Support – Horde Heist", "Problems, questions or feedback? Write to us – please include your device model (e.g. iPhone 15, iOS 18) and a short note.", "Send an email", "Frequently asked questions", "We usually reply within 1–2 days")}[lang]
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
