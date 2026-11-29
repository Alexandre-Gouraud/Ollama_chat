"""Textes des pages légales (mentions légales + politique de confidentialité), FR et EN.

À renseigner : CONTACT_EMAIL. Vide, le contact passe par une issue GitHub (comme dans SECURITY.md).
"""

# Adresse e-mail de contact affichée dans les mentions légales et la politique de confidentialité.
# Laisse vide pour passer par GitHub.
CONTACT_EMAIL = ""

UPDATED = {"en": "November 29, 2026", "fr": "29 novembre 2026"}

REPO = "https://github.com/Alexandre-Gouraud/Ollama_chat"
GH_PRIVACY = "https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement"
GH_PAGES_DOC = "https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages"
SHIELDS_PRIVACY = "https://shields.io/privacy"
CNIL_TRACKERS = "https://www.cnil.fr/fr/cookies-comment-mettre-mon-site-web-en-conformite"

# Chemins des pages (relatifs à la racine du site)
SLUGS = {
    "en": {"legal": "legal/", "privacy": "privacy/"},
    "fr": {"legal": "fr/mentions-legales/", "privacy": "fr/confidentialite/"},
}

META = {
    "en": {
        "legal": {"title": "Legal notice · Ollama Chat",
                  "description": "Legal notice and terms of use of the Ollama Chat website: publisher, GitHub Pages hosting, MIT license."},
        "privacy": {"title": "Privacy policy · Ollama Chat",
                    "description": "Privacy policy of the Ollama Chat website: no cookies, no analytics. What GitHub Pages and Shields.io receive, and your GDPR rights."},
        "label": {"legal": "Legal notice", "privacy": "Privacy policy"},
        "aria": "Legal",
    },
    "fr": {
        "legal": {"title": "Mentions légales · Ollama Chat",
                  "description": "Mentions légales et conditions d’utilisation du site Ollama Chat : éditeur, hébergement GitHub Pages, licence MIT."},
        "privacy": {"title": "Politique de confidentialité · Ollama Chat",
                    "description": "Politique de confidentialité du site Ollama Chat : aucun cookie, aucune mesure d’audience. Ce que reçoivent GitHub Pages et Shields.io, et tes droits RGPD."},
        "label": {"legal": "Mentions légales", "privacy": "Confidentialité"},
        "aria": "Informations légales",
    },
}


def contact(lang):
    if CONTACT_EMAIL:
        return f'<a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>'
    if lang == "fr":
        return (f'ouvre une <a href="{REPO}/issues" rel="noopener">issue sur GitHub</a> en demandant à être '
                'contacté en privé (n’y publie aucune donnée personnelle)')
    return (f'open an <a href="{REPO}/issues" rel="noopener">issue on GitHub</a> and ask to be contacted '
            'privately (do not post any personal information in it)')


def legal_html(lang, privacy_href):
    c = contact(lang)
    if lang == "fr":
        return f"""
<h1>Mentions légales</h1>
<p class="updated">Dernière mise à jour : {UPDATED['fr']}</p>

<h2>Éditeur du site</h2>
<p>Ce site est édité à titre non professionnel par Alexandre Gouraud, personne physique, conformément à l’article 1-1 de la loi n° 2004-575 du 21 juin 2004 pour la confiance dans l’économie numérique (LCEN).</p>
<p>Directeur de la publication : Alexandre Gouraud.<br>Contact : {c}.</p>

<h2>Hébergeur</h2>
<p>GitHub Pages, service de GitHub, Inc.<br>88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis<br>Téléphone : +1 877 448 4820<br><a href="https://pages.github.com" rel="noopener">pages.github.com</a></p>

<h2>Conditions d’utilisation</h2>
<h3>Objet</h3>
<p>Ce site présente Ollama Chat, une interface web open source pour Ollama. Son accès est libre et gratuit, sans création de compte.</p>
<h3>Propriété intellectuelle</h3>
<p>Le code source d’Ollama Chat et de ce site est publié sous <a href="{REPO}/blob/master/LICENSE" rel="noopener">licence MIT</a> : tu peux l’utiliser, le copier, le modifier et le redistribuer dans le respect de ses termes. Les noms et marques cités (Ollama, Llama, Mistral, Gemma, Qwen, DeepSeek, Claude, GPT, Gemini, GitHub, Docker, MongoDB, Next.js, etc.) appartiennent à leurs titulaires respectifs. Leur mention indique une compatibilité, pas un partenariat ni un soutien.</p>
<h3>Responsabilité</h3>
<p>Ollama Chat est fourni « en l’état », sans garantie d’aucune sorte, comme le prévoit la licence MIT. Les informations de ce site sont données à titre indicatif et peuvent devenir obsolètes : le projet ne sera plus maintenu après sa dernière release.</p>
<h3>Liens externes</h3>
<p>Ce site renvoie vers des sites tiers (GitHub, Ollama, LibreChat, etc.). L’éditeur n’a aucun contrôle sur ces sites et n’est pas responsable de leur contenu ni de leurs pratiques en matière de données personnelles.</p>
<h3>Droit applicable</h3>
<p>Les présentes mentions sont régies par le droit français.</p>

<p class="see-also">Voir aussi la <a href="{privacy_href}">politique de confidentialité</a>.</p>
"""
    return f"""
<h1>Legal notice</h1>
<p class="updated">Last updated: {UPDATED['en']}</p>

<h2>Publisher</h2>
<p>This site is published on a non-professional basis by Alexandre Gouraud, a private individual, in accordance with article 1-1 of French law no. 2004-575 of 21 June 2004 on confidence in the digital economy (LCEN).</p>
<p>Publication director: Alexandre Gouraud.<br>Contact: {c}.</p>

<h2>Hosting</h2>
<p>GitHub Pages, a service of GitHub, Inc.<br>88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, United States<br>Phone: +1 877 448 4820<br><a href="https://pages.github.com" rel="noopener">pages.github.com</a></p>

<h2>Terms of use</h2>
<h3>Purpose</h3>
<p>This site presents Ollama Chat, an open source web interface for Ollama. Access is free and requires no account.</p>
<h3>Intellectual property</h3>
<p>The source code of Ollama Chat and of this site is released under the <a href="{REPO}/blob/master/LICENSE" rel="noopener">MIT license</a>: you may use, copy, modify and redistribute it under its terms. The names and trademarks mentioned (Ollama, Llama, Mistral, Gemma, Qwen, DeepSeek, Claude, GPT, Gemini, GitHub, Docker, MongoDB, Next.js and others) belong to their respective owners. Mentioning them indicates compatibility, not a partnership or endorsement.</p>
<h3>Liability</h3>
<p>Ollama Chat is provided “as is”, without warranty of any kind, as stated in the MIT license. The information on this site is provided for guidance and may become outdated: the project will no longer be maintained after its latest release.</p>
<h3>External links</h3>
<p>This site links to third-party sites (GitHub, Ollama, LibreChat and others). The publisher has no control over them and is not responsible for their content or their data practices.</p>
<h3>Applicable law</h3>
<p>This legal notice is governed by French law.</p>

<p class="see-also">See also the <a href="{privacy_href}">privacy policy</a>.</p>
"""


def privacy_html(lang, legal_href):
    c = contact(lang)
    if lang == "fr":
        return f"""
<h1>Politique de confidentialité</h1>
<p class="updated">Dernière mise à jour : {UPDATED['fr']}</p>

<h2>En bref</h2>
<ul>
  <li>Pas de formulaire, pas de compte, pas de mesure d’audience, pas de publicité, aucun cookie.</li>
  <li>L’éditeur ne collecte ni ne conserve aucune donnée personnelle sur les visiteurs.</li>
  <li>Comme tout hébergeur, GitHub enregistre ton adresse IP à des fins de sécurité.</li>
  <li>Quelques badges du projet sont chargés depuis Shields.io.</li>
  <li>Ton choix de thème reste dans ton navigateur, et seulement si tu utilises le bouton de thème.</li>
</ul>

<h2>Qui est responsable ?</h2>
<p>L’éditeur du site est Alexandre Gouraud (voir les <a href="{legal_href}">mentions légales</a>). Contact : {c}.</p>

<h2>Hébergement sur GitHub Pages</h2>
<p>Ce site est hébergé sur GitHub Pages par GitHub, Inc. D’après <a href="{GH_PAGES_DOC}" rel="noopener">la documentation de GitHub</a>, quand un site GitHub Pages est consulté, l’adresse IP du visiteur est enregistrée et conservée à des fins de sécurité, que le visiteur soit connecté à GitHub ou non. GitHub traite ces journaux pour ses propres besoins ; l’éditeur n’y a pas accès.</p>
<p>Ces données peuvent être transférées aux États-Unis. GitHub déclare respecter le Data Privacy Framework UE–États-Unis et s’appuyer sur les clauses contractuelles types de la Commission européenne. Détails dans la <a href="{GH_PRIVACY}" rel="noopener">déclaration de confidentialité de GitHub</a>. Contact confidentialité de GitHub : privacy@github.com.</p>

<h2>Badges chargés depuis Shields.io</h2>
<p>Les badges des étoiles, de la dernière release, de la licence et de l’état des workflows sont des images chargées depuis img.shields.io. Pour les afficher, ton navigateur envoie à ce service ton adresse IP et des informations techniques courantes (navigateur, page d’origine), comme pour toute ressource web. Shields.io indique ne pas utiliser de cookies et ne conserver aucun journal des visites ; ses prestataires d’hébergement (fly.io) et de CDN (Cloudflare) traitent les requêtes. Base légale : l’intérêt légitime à afficher des informations à jour sur le projet (article 6.1.f du RGPD). Voir la <a href="{SHIELDS_PRIVACY}" rel="noopener">politique de confidentialité de Shields.io</a>.</p>

<h2>Cookies et stockage local</h2>
<p>Ce site ne dépose aucun cookie et n’a donc pas besoin de bandeau de consentement. Quand tu cliques sur le bouton de thème, ton choix (« dark » ou « light ») est enregistré dans le localStorage de ton navigateur, sous la clé <code>oc-theme</code>, pour retrouver ton thème à ta prochaine visite. Cette valeur ne quitte jamais ton navigateur. Il s’agit d’un traceur de personnalisation de l’interface, que la CNIL <a href="{CNIL_TRACKERS}" rel="noopener">exempte de consentement</a>. Tu peux le supprimer à tout moment dans les réglages de ton navigateur (données de site).</p>

<h2>L’application Ollama Chat</h2>
<p>Cette politique ne concerne que ce site web. L’application Ollama Chat tourne sur ta propre machine : l’éditeur ne reçoit aucune de tes données. Tes conversations restent dans ton navigateur et dans ton MongoDB. Si tu actives une source externe (Claude, GPT, Mistral, Gemini) ou un modèle cloud, tes messages sont envoyés à ce fournisseur, selon ses propres conditions.</p>

<h2>Tes droits</h2>
<p>Le RGPD te donne un droit d’accès, de rectification, d’effacement, de limitation et d’opposition. Comme l’éditeur ne détient aucune donnée te concernant, les demandes portant sur les journaux de GitHub sont à adresser à GitHub (privacy@github.com). Tu peux aussi déposer une réclamation auprès de la CNIL (<a href="https://www.cnil.fr" rel="noopener">cnil.fr</a>).</p>

<h2>Modifications</h2>
<p>Cette politique peut évoluer si le site change, par exemple si une fonctionnalité traitant des données est ajoutée. La date en haut de page indique la dernière version.</p>
"""
    return f"""
<h1>Privacy policy</h1>
<p class="updated">Last updated: {UPDATED['en']}</p>

<h2>In short</h2>
<ul>
  <li>No form, no account, no analytics, no advertising, no cookies.</li>
  <li>The publisher does not collect or store any personal data about visitors.</li>
  <li>Like any web host, GitHub logs your IP address for security purposes.</li>
  <li>A few project badges are loaded from Shields.io.</li>
  <li>Your theme choice stays in your browser, and only if you use the theme button.</li>
</ul>

<h2>Who is responsible?</h2>
<p>This site is published by Alexandre Gouraud (see the <a href="{legal_href}">legal notice</a>). Contact: {c}.</p>

<h2>Hosting on GitHub Pages</h2>
<p>This site is hosted on GitHub Pages by GitHub, Inc. According to <a href="{GH_PAGES_DOC}" rel="noopener">GitHub’s documentation</a>, when a GitHub Pages site is visited, the visitor’s IP address is logged and stored for security purposes, whether or not the visitor is signed in to GitHub. GitHub processes these logs for its own purposes; the publisher has no access to them.</p>
<p>This data may be transferred to the United States. GitHub states that it complies with the EU-U.S. Data Privacy Framework and relies on the European Commission’s standard contractual clauses. Details are in the <a href="{GH_PRIVACY}" rel="noopener">GitHub General Privacy Statement</a>. GitHub privacy contact: privacy@github.com.</p>

<h2>Badges loaded from Shields.io</h2>
<p>The stars, latest release, license and workflow status badges are images loaded from img.shields.io. To display them, your browser sends your IP address and standard technical information (browser, referring page) to that service, as for any web resource. Shields.io states that it uses no cookies and keeps no logs of visits; its hosting (fly.io) and CDN (Cloudflare) providers process the requests. Legal basis: legitimate interest in showing up-to-date information about the project (GDPR article 6(1)(f)). See the <a href="{SHIELDS_PRIVACY}" rel="noopener">Shields.io privacy policy</a>.</p>

<h2>Cookies and local storage</h2>
<p>This site sets no cookies, so it needs no consent banner. When you click the theme button, your choice (“dark” or “light”) is saved in your browser’s localStorage under the key <code>oc-theme</code>, so the site keeps your theme on your next visit. This value never leaves your browser. It is an interface-personalization tracker, a category the French data protection authority (CNIL) <a href="{CNIL_TRACKERS}" rel="noopener">exempts from consent</a>. You can delete it at any time from your browser settings (site data).</p>

<h2>The Ollama Chat application</h2>
<p>This policy covers this website only. The Ollama Chat application runs on your own machine: the publisher receives none of your data. Your conversations stay in your browser and in your MongoDB. If you enable an external source (Claude, GPT, Mistral, Gemini) or a cloud model, your messages are sent to that provider under its own terms.</p>

<h2>Your rights</h2>
<p>The GDPR gives you rights of access, rectification, erasure, restriction and objection. Since the publisher holds no data about you, requests about GitHub’s logs should go to GitHub (privacy@github.com). You can also lodge a complaint with the CNIL (<a href="https://www.cnil.fr" rel="noopener">cnil.fr</a>) or with the data protection authority of your country.</p>

<h2>Changes</h2>
<p>This policy may change if the site changes, for example if a feature that processes data is added. The date at the top shows the latest version.</p>
"""
