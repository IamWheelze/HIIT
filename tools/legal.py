"""Impressum and privacy policy (German and English).

Fill in DETAILS, then run: python3 tools/build.py
Both pages, and their footer links, stay off the site until every REQUIRED field is filled.
"""
from html import escape

DETAILS = {
    'name': '',            # full registered name with legal form, e.g. "... e.V."
    'street': '',          # street and number (not a PO box)
    'city': '',            # postcode and city
    'represented_by': '',  # who legally represents HIIT, e.g. the board (Vorstand)
    'responsible': '',     # person responsible for the content, full name
    'email': '',           # must be a working address
    'phone': '',           # optional, but recommended
    'register': '',        # if registered: court and number, e.g. "Amtsgericht ..., VR 1234"
    'tax_id': '',          # optional: VAT ID or Wirtschafts-ID, if HIIT has one
    'authority': '',       # data protection authority of the federal state, with website
    'updated': '',         # e.g. "January 2027"
}
REQUIRED = ('name', 'street', 'city', 'represented_by', 'responsible', 'email', 'authority', 'updated')

missing = [k for k in REQUIRED if not DETAILS[k].strip()]


def pages(facebook):
    """Returns (file, title, description, intro, body) for each page, or nothing while details are missing."""
    if missing:
        return []
    d = {k: escape(v.strip()) for k, v in DETAILS.items()}
    address = f"{d['name']}<br>{d['street']}<br>{d['city']}<br>"
    mail = f'<a href="mailto:{d["email"]}">{d["email"]}</a>'
    opt = lambda k, html: html if d[k] else ''
    contact = lambda e, p: f'{e}: {mail}' + opt('phone', f'<br>{p}: {d["phone"]}')
    gh = 'https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement'
    impressum = f'''<section class="band legal" lang="de"><h2>Angaben gemäß § 5 DDG</h2>
<p>{address}Deutschland</p><p>Vertreten durch: {d['represented_by']}</p>
<h3>Kontakt</h3><p>{contact('E-Mail', 'Telefon')}</p>
{opt('register', f"<h3>Registereintrag</h3><p>{d['register']}</p>")}{opt('tax_id', f"<h3>Identifikationsnummer</h3><p>{d['tax_id']}</p>")}
<h3>Verantwortlich für den Inhalt gemäß § 18 Abs. 2 MStV</h3><p>{d['responsible']}<br>{d['street']}<br>{d['city']}</p></section>
<section class="band legal"><h2>In English</h2><p>This site is run by:</p><p>{address}Germany</p><p>Represented by: {d['represented_by']}</p>
<p>{contact('Email', 'Phone')}</p>{opt('register', f"<p>Register entry: {d['register']}</p>")}{opt('tax_id', f"<p>Identification number: {d['tax_id']}</p>")}
<p>Responsible for the content: {d['responsible']}, at the address above.</p></section>'''
    privacy = f'''<nav class="jump" aria-label="Language"><a href="#en">English</a><a href="#de" lang="de">Deutsch</a></nav>
<section class="band legal" id="en"><h2>Privacy policy</h2>
<h3>Who is responsible</h3><p>{address}Germany</p><p>{contact('Email', 'Phone')}</p>
<h3>When you visit this site</h3><p>This site is hosted on GitHub Pages, a service of GitHub, Inc. in the United States. When you open a page, GitHub logs and stores your IP address for security purposes. We do not have access to these logs. The legal basis is our legitimate interest in running a secure and reliable website (Art. 6(1)(f) GDPR).</p>
<p>GitHub takes part in the EU-U.S. Data Privacy Framework, which covers the transfer of data to the United States. The <a href="{gh}">GitHub privacy statement</a> explains more, including how long data is kept.</p>
<h3>What we do not use</h3><p>We set no cookies and use no analytics, advertising or tracking. Fonts and images are stored with the site, so opening a page sends no data to other companies.</p>
<h3>When you contact us</h3><p>If you email us, we use your details only to answer you. The legal basis is our legitimate interest in replying (Art. 6(1)(f) GDPR). We delete your message once it is no longer needed, unless the law requires us to keep it.</p>
<h3>Facebook and other links</h3><p>Links to Facebook, Amazon and other sites send no data until you click them. After that, the other site’s privacy policy applies. If you message us on <a href="{facebook}">Facebook</a>, Meta also processes your data.</p>
<h3>Photos of events</h3><p>We publish photos to show our work to the public (Art. 6(1)(f) GDPR). If you or your child appears in a photo and you would like it removed, email us.</p>
<h3>Your rights</h3><p>You can ask us for access to your data, and to correct, delete, restrict or transfer it (Art. 15–20 GDPR). <strong>You can object at any time to processing based on legitimate interests (Art. 21 GDPR).</strong> You can also complain to a data protection authority. Ours is: {d['authority']}.</p>
<p>Last updated: {d['updated']}</p></section>
<section class="band legal" id="de" lang="de"><h2>Datenschutzerklärung</h2>
<h3>Verantwortlicher</h3><p>{address}Deutschland</p><p>{contact('E-Mail', 'Telefon')}</p>
<h3>Besuch dieser Website</h3><p>Diese Website wird bei GitHub Pages gehostet, einem Dienst der GitHub, Inc. in den USA. Beim Aufruf einer Seite protokolliert und speichert GitHub Ihre IP-Adresse zu Sicherheitszwecken. Wir haben keinen Zugriff auf diese Protokolle. Rechtsgrundlage ist unser berechtigtes Interesse an einer sicheren und zuverlässigen Website (Art. 6 Abs. 1 lit. f DSGVO).</p>
<p>GitHub nimmt am EU-U.S. Data Privacy Framework teil, das die Übermittlung von Daten in die USA abdeckt. Weitere Informationen, auch zur Speicherdauer, enthält die <a href="{gh}">Datenschutzerklärung von GitHub</a>.</p>
<h3>Was wir nicht einsetzen</h3><p>Wir setzen keine Cookies und verwenden keine Analyse-, Werbe- oder Tracking-Dienste. Schriften und Bilder liegen auf der Website selbst. Beim Aufruf einer Seite werden daher keine Daten an andere Unternehmen gesendet.</p>
<h3>Kontaktaufnahme</h3><p>Wenn Sie uns eine E-Mail schreiben, verwenden wir Ihre Angaben nur, um Ihnen zu antworten. Rechtsgrundlage ist unser berechtigtes Interesse an der Beantwortung (Art. 6 Abs. 1 lit. f DSGVO). Wir löschen Ihre Nachricht, sobald sie nicht mehr benötigt wird, sofern keine gesetzlichen Aufbewahrungspflichten bestehen.</p>
<h3>Facebook und andere Links</h3><p>Links zu Facebook, Amazon und anderen Websites übertragen erst Daten, wenn Sie sie anklicken. Danach gilt die Datenschutzerklärung der jeweiligen Website. Wenn Sie uns über <a href="{facebook}">Facebook</a> schreiben, verarbeitet auch Meta Ihre Daten.</p>
<h3>Fotos von Veranstaltungen</h3><p>Wir veröffentlichen Fotos, um unsere Arbeit öffentlich zu zeigen (Art. 6 Abs. 1 lit. f DSGVO). Wenn Sie oder Ihr Kind auf einem Foto zu sehen sind und Sie die Entfernung wünschen, schreiben Sie uns eine E-Mail.</p>
<h3>Ihre Rechte</h3><p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung und Datenübertragbarkeit (Art. 15–20 DSGVO). <strong>Sie können der Verarbeitung auf Grundlage berechtigter Interessen jederzeit widersprechen (Art. 21 DSGVO).</strong> Außerdem können Sie sich bei einer Datenschutzaufsichtsbehörde beschweren. Für uns zuständig ist: {d['authority']}.</p>
<p>Stand: {d['updated']}</p></section>'''
    return [('impressum.html', 'Impressum', 'Legal notice for the HIIT website.', 'Legal notice: who runs this website.', impressum),
            ('privacy.html', 'Privacy', 'How the HIIT website handles personal data.', 'What happens to your data when you visit this site. Datenschutzerklärung auf Deutsch weiter unten.', privacy)]
