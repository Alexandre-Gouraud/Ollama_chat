#!/usr/bin/env python3
"""Génère site/index.html (EN), site/fr/index.html (FR) et les artboards du canvas
à partir d'un seul gabarit (template.html) et des dictionnaires de traduction ci-dessous."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import legal  # noqa: E402

HERE = Path(__file__).resolve().parent
SITE = HERE.parent / "site"
BASE_URL = "https://alexandre-gouraud.github.io/Ollama_chat/"
REPO = "https://github.com/Alexandre-Gouraud/Ollama_chat"

NBSP = " "


def fr_typo(s: str) -> str:
    """Espaces insécables avant ? ! : ; et à l'intérieur des guillemets."""
    s = re.sub(r" ([?!:;»])", NBSP + r"\1", s)
    s = s.replace("« ", "«" + NBSP)
    return s


# ---------------------------------------------------------------- icônes
ICONS = {
    "check": '<path d="M20 6 9 17l-5-5"></path>',
    "arrow": '<path d="M5 12h14M12 5l7 7-7 7"></path>',
    "menu": '<path d="M4 6h16M4 12h16M4 18h16"></path>',
    "copy": '<rect x="8" y="8" width="14" height="14" rx="2"></rect><path d="M4 16a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2"></path>',
    "message": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path>',
    "pencil": '<path d="M12 20h9"></path><path d="M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4Z"></path>',
    "download": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path><path d="M7 10l5 5 5-5"></path><path d="M12 15V3"></path>',
    "sync": '<path d="M8 3 4 7l4 4"></path><path d="M4 7h16"></path><path d="m16 21 4-4-4-4"></path><path d="M20 17H4"></path>',
    "palette": '<circle cx="12" cy="12" r="9"></circle><path d="M12 3a9 9 0 0 1 0 18Z" fill="currentColor"></path>',
    "sliders": '<path d="M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6"></path>',
    "globe": '<circle cx="12" cy="12" r="10"></circle><path d="M2 12h20"></path><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10Z"></path>',
    "access": '<circle cx="12" cy="4.5" r="2"></circle><path d="M5 8.5l7 1.5 7-1.5"></path><path d="M12 10v5l-3 6M12 15l3 6"></path>',
    "box": '<path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"></path><path d="M3.3 7 12 12l8.7-5"></path><path d="M12 22V12"></path>',
    "key": '<circle cx="7.5" cy="15.5" r="5.5"></circle><path d="m21 2-9.6 9.6"></path><path d="m15.5 7.5 3 3L22 7l-3-3"></path>',
    "branch": '<path d="M6 3v12"></path><circle cx="18" cy="6" r="3"></circle><circle cx="6" cy="18" r="3"></circle><path d="M18 9a9 9 0 0 1-9 9"></path>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10Z"></path><path d="m9 12 2 2 4-4"></path>',
    "scan": '<circle cx="11" cy="11" r="7"></circle><path d="m21 21-4.3-4.3"></path><path d="M8.5 11h5"></path>',
    "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12Z"></path><circle cx="12" cy="12" r="3"></circle>',
    "flask": '<path d="M9 3h6M10 3v6.5L4.6 18.8A1.5 1.5 0 0 0 5.9 21h12.2a1.5 1.5 0 0 0 1.3-2.2L14 9.5V3"></path><path d="M7 15h10"></path>',
    "issue": '<circle cx="12" cy="12" r="9"></circle><circle cx="12" cy="12" r="1.5" fill="currentColor"></circle>',
    "tag": '<path d="M12.6 2.6A2 2 0 0 0 11.2 2H4a2 2 0 0 0-2 2v7.2a2 2 0 0 0 .6 1.4l8.7 8.7a2.4 2.4 0 0 0 3.4 0l6.6-6.6a2.4 2.4 0 0 0 0-3.4Z"></path><circle cx="7.5" cy="7.5" r="1" fill="currentColor"></circle>',
    "terminal": '<path d="m4 17 6-6-6-6"></path><path d="M12 19h8"></path>',
}
GITHUB_PATH = ("M12 .3a12 12 0 0 0-3.8 23.38c.6.12.83-.26.83-.57L9 21.07c-3.34.72-4.04-1.61-4.04-1.61"
               "-.55-1.39-1.34-1.76-1.34-1.76-1.08-.74.09-.73.09-.73 1.2.09 1.84 1.24 1.84 1.24 1.07 1.83 2.8 1.3 "
               "3.49 1 .1-.78.42-1.31.76-1.61-2.66-.3-5.47-1.33-5.47-5.93 0-1.31.47-2.38 1.24-3.22-.14-.3-.54-1.52."
               "1-3.18 0 0 1-.32 3.3 1.23a11.5 11.5 0 0 1 6 0c2.28-1.55 3.29-1.23 3.29-1.23.64 1.66.24 2.88.12 3.18"
               ".77.84 1.23 1.91 1.23 3.22 0 4.61-2.8 5.63-5.48 5.92.42.36.81 1.1.81 2.22l-.01 3.29c0 .31.2.69.82.57"
               "A12 12 0 0 0 12 .3")


def icon(name: str) -> str:
    if name == "github":
        return ('<svg class="icon icon-fill" viewBox="0 0 24 24" aria-hidden="true">'
                f'<path d="{GITHUB_PATH}"></path></svg>')
    return f'<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


STAR_PATHS = ('<path d="m12 3-1.912 5.813a2 2 0 0 1-1.275 1.275L3 12l5.813 1.912a2 2 0 0 1 1.275 1.275L12 21'
              'l1.912-5.813a2 2 0 0 1 1.275-1.275L21 12l-5.813-1.912a2 2 0 0 1-1.275-1.275L12 3Z"></path>'
              '<path d="M5 3v4"></path><path d="M3 5h4"></path><path d="M21 17v4"></path><path d="M19 19h4"></path>')


def star(uid: str) -> str:
    gid = f"oc-star-{uid}"
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="url(#{gid})" stroke-width="2" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true"><defs><linearGradient id="{gid}" x1="0" y1="0" x2="24" '
            f'y2="24" gradientUnits="userSpaceOnUse"><stop offset="0" style="stop-color: var(--accent)"></stop>'
            f'<stop offset="1" style="stop-color: var(--violet)"></stop></linearGradient></defs>{STAR_PATHS}</svg>')


# ---------------------------------------------------------------- textes
T = {}
T["en"] = dict(
    lang="en", locale="en_US",
    title="Ollama Chat: open source Ollama web UI, self-hosted",
    description=("Self-hosted, open source Ollama web UI: chat with local LLMs (Llama, Mistral, Gemma), "
                 "MongoDB history, data on your machine. A private ChatGPT alternative."),
    og_title="Ollama Chat: your local, open source, private AI chat",
    og_alt="Ollama Chat logo and tagline: your local AI chat, open source and private",
    skip="Skip to content",
    brand_aria="Ollama Chat, home",
    nav_aria="Main",
    nav_features="Features", nav_qs="Quick start",
    id_features="features", id_qs="quick-start",
    theme_label="Dark theme",
    stars_alt="GitHub stars for Ollama Chat",
    menu_label="Menu",
    lang_aria="Language",
    h1='Your local AI chat, <span class="grad-text">open source and private</span>',
    hero_sub=("Ollama Chat is a web interface for your Ollama models. Replies stream in real time, conversations "
              "are saved in MongoDB, and everything runs on your machine, so your data stays with you."),
    cta_start="Get started", cta_github="View on GitHub",
    badges_aria="Key facts", badge_mit="MIT license",
    demo_alt=("Ollama Chat demo: switching the accent color to red, picking gemma4:31b-cloud and streaming an "
              "English reply"),
    compat_title="Works with",
    compat_note=("Any model served by Ollama, plus optional external sources through your own API keys, "
                 "stored locally."),
    feat_eyebrow="Features",
    feat_h2='Everything you need to <span class="grad-text">chat locally</span>',
    feat_lead="A focused interface for Ollama: fast streaming, conversations you keep, and no CORS setup.",
    f1_title="Streaming chat",
    f1_desc="Replies arrive token by token over NDJSON, the format Ollama streams natively.",
    f1_b1="Thinking indicator and typing cursor while the model writes",
    f1_b2="Stop button to cut a reply short at any time",
    f1_b3="Markdown rendering, tables included",
    f1_b4="Syntax highlighting for code blocks",
    m1_user="How do I stream a reply from Ollama?",
    m1_thinking="Thinking…",
    m1_answer='Call <code>/api/chat</code> with <code>"stream": true</code>, then read each NDJSON line as it arrives',
    m1_placeholder="Message Ollama…", m1_stop="Stop",
    f2_title="Persistent conversations",
    f2_desc=("Your history lives in localStorage and in MongoDB, so it survives a reload as well as a restart."),
    f2_b1="Titles generated automatically, in the interface language",
    f2_b2="Rename any conversation in place",
    f2_b3="Export to JSON or Markdown",
    m2_c1="Docker setup on Linux", m2_c2="Rust lifetimes, explained", m2_c3="Weekly meal plan",
    m2_json="JSON", m2_md="Markdown",
    f3_title="Built-in Ollama proxy",
    f3_desc=('No more CORS issues: the interface talks to <code>/api/ollama/*</code> and Next.js forwards each '
             'call to your Ollama instance.'),
    f3_b1="Streaming preserved end to end",
    f3_b2='Target set with a single variable, <code>OLLAMA_HOST</code>',
    f3_b3="Routes for health, loaded models, loading and unloading",
    m3_browser="Browser", m3_comment="// same origin, no CORS", m3_ok="No CORS setup",
    c1_title="Dark and light themes",
    c1_desc="Seven accent colors, remembered between sessions, plus the signature gradient.",
    c2_title="Settings that matter",
    c2_desc="Pick the model (with its size and loaded status), write a system prompt, tune the temperature.",
    c3_title="Bilingual FR/EN",
    c3_desc=('Flag switcher and locale in the URL (<code>/fr</code>, <code>/en</code>). Titles and Markdown '
             'exports follow the interface language.'),
    c4_title="Responsive and accessible",
    c4_desc="ARIA throughout, full keyboard navigation, 44 px touch targets and a drawer sidebar on mobile.",
    c5_title="Docker in one command",
    c5_desc=('<code>pnpm docker:up:auto</code> reuses the Ollama and MongoDB already on your machine and starts '
             'only what is missing.'),
    c6_title="External sources",
    c6_desc="Add Claude, GPT, Mistral or Gemini with your own API keys, stored locally only.",
    qs_eyebrow="Quick start",
    qs_h2="Running on your machine in a few commands",
    qs_lead="Docker is the shortest route. Prefer a bare setup? The local install takes four steps.",
    qs_tabs_aria="Installation method",
    tab_docker="Docker (recommended)", tab_local="Local",
    d1_title="Clone and start the full stack",
    d1_note=("The script reuses Ollama and MongoDB if they already run on your machine, and starts only the "
             "missing containers."),
    d2_title="Or pull the published image",
    d2_note=('The image needs a reachable Ollama and MongoDB: set <code>OLLAMA_HOST</code> and '
             '<code>MONGODB_URI</code>.'),
    l1_title="Clone and install",
    l2_title="Configure the environment",
    l2_note='Edit <code>MONGODB_URI</code> if your MongoDB is not on <code>localhost:27017</code>.',
    l3_title="Start Ollama and pull a model (in another terminal)",
    l4_title="Start the dev server",
    req_title="Prerequisites",
    req_node="For the local install",
    req_ollama='Installed locally, started with <code>ollama serve</code>',
    req_docker="Optional, with Docker Compose, for the recommended route",
    qs_open="Then open",
    copy_aria="Copy command", copied="Copied to clipboard",
    stack_eyebrow="Stack and quality",
    stack_h2='A modern stack, <span class="grad-text">checked on every push</span>',
    stack_lead="Typed end to end, tested with Vitest and scanned for vulnerabilities in CI.",
    stack_aria="Technologies",
    q1_title="GitHub Actions CI",
    q1_desc="Lint, tests with coverage, typecheck and build on every push and pull request.",
    q2_desc="JavaScript and TypeScript security analysis, plus a weekly run.",
    q3_title="Trivy scan",
    q3_desc="The Docker image is scanned, with a blocking gate on fixed critical CVEs.",
    q4_desc="Pull requests fail on dependencies with high or critical vulnerabilities.",
    q5_title="97 Vitest tests",
    q5_desc="UI components, internationalization and type validation.",
    ci_aria="Live workflow status", ci_alt="Ollama CI workflow status", codeql_alt="CodeQL workflow status",
    oss_eyebrow="Open source",
    oss_h2='Open source, <span class="grad-text">MIT licensed</span>',
    oss_lead=("Read the code, fork it, adapt it to your setup. Everything happens on GitHub: the code, the "
              "issues and the releases."),
    oss_badges_aria="Live project badges",
    release_alt="Latest release", license_alt="License",
    faq_h2="Frequently asked questions",
    more_h2="Need more?",
    more_text=("Ollama Chat will no longer be maintained after its latest release. For a more complete open "
               "source alternative with MCP, plugins and agents, have a look at LibreChat."),
    more_gh="LibreChat on GitHub",
    footer_desc=("A local, open source web interface for chatting with Ollama models. Your conversations stay "
                 "on your machine."),
    footer_project="Project", footer_security="Security", footer_contrib="Contributing",
    footer_resources="Resources", footer_image="Docker image (GHCR)",
    footer_license=f'Released under the <a href="{REPO}/blob/master/LICENSE" rel="noopener">MIT license</a>',
    readme_file="README.md",
    breadcrumb="Ollama Chat",
)
T["en"]["faq"] = [
    ("Do I need an internet connection?",
     "Not to chat with local models. Once the app and your models are downloaded, everything runs on your "
     "machine. You only need a connection to download models or the Docker image, and to use cloud models or "
     "external sources."),
    ("Does my data leave my machine?",
     "No. Conversations are stored in your browser (localStorage) and in your own MongoDB, and prompts go to your "
     "local Ollama through the built-in proxy. The only exception is when you pick an external source or a cloud "
     "model: the messages of that conversation are then sent to that provider. API keys stay stored locally."),
    ("Which models are supported?",
     "Every model your Ollama instance serves: Llama, Mistral, Gemma, Qwen, DeepSeek and the rest of the Ollama "
     "library. The settings show each model's size and whether it is loaded. You can also add Claude, GPT, "
     "Mistral or Gemini as external sources."),
    ("Do I need Docker?",
     "No. Docker is the recommended route because one command starts the whole stack, but you can also run it "
     "locally with Node.js 26+, pnpm 12, Ollama and a MongoDB instance."),
    ("Is it free?",
     "Yes. Ollama Chat is open source under the MIT license: free to use, modify and redistribute. External "
     "sources, if you use them, follow their providers' pricing."),
]

T["fr"] = dict(
    lang="fr", locale="fr_FR",
    title="Ollama Chat : interface Ollama open source, chat IA local",
    description=("Interface Ollama open source et self-hosted : chat IA local avec tes LLM locaux (Llama, "
                 "Mistral, Gemma), historique MongoDB. Alternative ChatGPT privée."),
    og_title="Ollama Chat : ton chat IA local, open source et privé",
    og_alt="Logo et slogan d'Ollama Chat : ton chat IA local, open source et privé",
    skip="Aller au contenu",
    brand_aria="Ollama Chat, accueil",
    nav_aria="Principale",
    nav_features="Fonctionnalités", nav_qs="Démarrage rapide",
    id_features="fonctionnalites", id_qs="demarrage-rapide",
    theme_label="Thème sombre",
    stars_alt="Étoiles GitHub d'Ollama Chat",
    menu_label="Menu",
    lang_aria="Langue",
    h1='Ton chat IA local, <span class="grad-text">open source et privé</span>',
    hero_sub=("Ollama Chat est une interface web pour tes modèles Ollama. Les réponses arrivent en streaming, "
              "les conversations sont enregistrées dans MongoDB et tout tourne sur ta machine : tes données "
              "restent chez toi."),
    cta_start="Démarrer", cta_github="Voir sur GitHub",
    badges_aria="En bref", badge_mit="Licence MIT",
    demo_alt=("Démo d'Ollama Chat : passage de la couleur d'accent en rouge, choix de gemma4:31b-cloud et "
              "réponse en français en streaming"),
    compat_title="Compatible avec",
    compat_note=("Tous les modèles servis par Ollama, plus des sources externes en option via tes propres clés "
                 "API, stockées en local."),
    feat_eyebrow="Fonctionnalités",
    feat_h2='Tout ce qu’il faut pour <span class="grad-text">discuter en local</span>',
    feat_lead=("Une interface pensée pour Ollama : un streaming rapide, des conversations que tu gardes et aucun "
               "réglage CORS."),
    f1_title="Chat en streaming",
    f1_desc="Les réponses arrivent token par token en NDJSON, le format de streaming natif d’Ollama.",
    f1_b1="Indicateur de réflexion et curseur de frappe pendant que le modèle écrit",
    f1_b2="Bouton stop pour couper une réponse à tout moment",
    f1_b3="Rendu Markdown, tableaux compris",
    f1_b4="Coloration syntaxique des blocs de code",
    m1_user="Comment streamer une réponse d’Ollama ?",
    m1_thinking="Réflexion…",
    m1_answer=('Appelle <code>/api/chat</code> avec <code>"stream": true</code>, puis lis chaque ligne NDJSON '
               'dès qu’elle arrive'),
    m1_placeholder="Écris à Ollama…", m1_stop="Stop",
    f2_title="Conversations persistantes",
    f2_desc=("Ton historique est gardé dans le localStorage et dans MongoDB : il survit à un rechargement comme à "
             "un redémarrage."),
    f2_b1="Titres générés automatiquement, dans la langue de l’interface",
    f2_b2="Renommage de chaque conversation sur place",
    f2_b3="Export en JSON ou en Markdown",
    m2_c1="Installer Docker sous Linux", m2_c2="Les lifetimes Rust expliquées", m2_c3="Menu de la semaine",
    m2_json="JSON", m2_md="Markdown",
    f3_title="Proxy Ollama intégré",
    f3_desc=('Plus de problèmes de CORS : l’interface passe par <code>/api/ollama/*</code> et Next.js relaie '
             'chaque appel vers ton instance Ollama.'),
    f3_b1="Streaming conservé de bout en bout",
    f3_b2='Cible réglée par une seule variable, <code>OLLAMA_HOST</code>',
    f3_b3="Routes de santé, modèles chargés, chargement et déchargement",
    m3_browser="Navigateur", m3_comment="// même origine, pas de CORS", m3_ok="Aucun réglage CORS",
    c1_title="Thème sombre et clair",
    c1_desc="Sept couleurs d’accent mémorisées d’une session à l’autre, plus le dégradé signature.",
    c2_title="Les réglages utiles",
    c2_desc="Choix du modèle (avec sa taille et son état de chargement), prompt système et température.",
    c3_title="Interface bilingue FR/EN",
    c3_desc=('Sélecteur à drapeau et langue dans l’URL (<code>/fr</code>, <code>/en</code>). Les titres et '
             'les exports Markdown suivent la langue de l’interface.'),
    c4_title="Responsive et accessible",
    c4_desc=("ARIA partout, navigation complète au clavier, cibles tactiles de 44 px et barre latérale en tiroir "
             "sur mobile."),
    c5_title="Docker en une commande",
    c5_desc=('<code>pnpm docker:up:auto</code> réutilise l’Ollama et le MongoDB déjà présents sur ta machine et '
             'ne lance que ce qui manque.'),
    c6_title="Sources externes",
    c6_desc="Ajoute Claude, GPT, Mistral ou Gemini avec tes propres clés API, stockées uniquement en local.",
    qs_eyebrow="Démarrage rapide",
    qs_h2="Sur ta machine en quelques commandes",
    qs_lead=("Docker est la voie la plus courte. Tu préfères sans conteneur ? L’installation locale tient en "
             "quatre étapes."),
    qs_tabs_aria="Méthode d’installation",
    tab_docker="Docker (recommandé)", tab_local="Local",
    d1_title="Clone le dépôt et lance toute la stack",
    d1_note=("Le script réutilise Ollama et MongoDB s’ils tournent déjà sur ta machine et ne lance que les "
             "conteneurs manquants."),
    d2_title="Ou récupère l’image publiée",
    d2_note=('L’image a besoin d’un Ollama et d’un MongoDB joignables : renseigne <code>OLLAMA_HOST</code> et '
             '<code>MONGODB_URI</code>.'),
    l1_title="Clone et installe",
    l2_title="Configure l’environnement",
    l2_note='Modifie <code>MONGODB_URI</code> si ton MongoDB n’est pas sur <code>localhost:27017</code>.',
    l3_title="Lance Ollama et télécharge un modèle (dans un autre terminal)",
    l4_title="Lance le serveur de développement",
    req_title="Prérequis",
    req_node="Pour l’installation locale",
    req_ollama='Installé en local, lancé avec <code>ollama serve</code>',
    req_docker="Optionnel, avec Docker Compose, pour la voie recommandée",
    qs_open="Puis ouvre",
    copy_aria="Copier la commande", copied="Copié dans le presse-papiers",
    stack_eyebrow="Stack et qualité",
    stack_h2='Une stack moderne, <span class="grad-text">vérifiée à chaque push</span>',
    stack_lead="Typée de bout en bout, testée avec Vitest et analysée en continu pour repérer les vulnérabilités.",
    stack_aria="Technologies",
    q1_title="CI GitHub Actions",
    q1_desc="Lint, tests avec couverture, typecheck et build à chaque push et pull request.",
    q2_desc="Analyse de sécurité JavaScript et TypeScript, plus une passe hebdomadaire.",
    q3_title="Scan Trivy",
    q3_desc="L’image Docker est analysée, avec un blocage sur les CVE critiques corrigées.",
    q4_desc="Les pull requests échouent sur les dépendances aux vulnérabilités élevées ou critiques.",
    q5_title="97 tests Vitest",
    q5_desc="Composants d’interface, internationalisation et validation des types.",
    ci_aria="État des workflows en direct", ci_alt="État du workflow Ollama CI",
    codeql_alt="État du workflow CodeQL",
    oss_eyebrow="Open source",
    oss_h2='Open source, <span class="grad-text">sous licence MIT</span>',
    oss_lead=("Lis le code, forke-le, adapte-le à ton installation. Tout se passe sur GitHub : le code, les "
              "issues et les releases."),
    oss_badges_aria="Badges du projet en direct",
    release_alt="Dernière release", license_alt="Licence",
    faq_h2="Questions fréquentes",
    more_h2="Besoin de plus ?",
    more_text=("Ollama Chat ne sera plus maintenu après sa dernière release. Pour une alternative open source "
               "plus complète, avec MCP, plugins et agents, jette un œil à LibreChat."),
    more_gh="LibreChat sur GitHub",
    footer_desc=("Une interface web locale et open source pour discuter avec les modèles Ollama. Tes "
                 "conversations restent sur ta machine."),
    footer_project="Projet", footer_security="Sécurité", footer_contrib="Contribuer",
    footer_resources="Ressources", footer_image="Image Docker (GHCR)",
    footer_license=f'Publié sous <a href="{REPO}/blob/master/LICENSE" rel="noopener">licence MIT</a>',
    readme_file="README_fr.md",
    breadcrumb="Français",
)
T["fr"]["faq"] = [
    ("Faut-il une connexion internet ?",
     "Pas pour discuter avec des modèles locaux. Une fois l’application et tes modèles téléchargés, tout tourne "
     "sur ta machine. La connexion ne sert qu’à télécharger des modèles ou l’image Docker, et à utiliser des "
     "modèles cloud ou des sources externes."),
    ("Mes données quittent-elles ma machine ?",
     "Non. Les conversations sont stockées dans ton navigateur (localStorage) et dans ton propre MongoDB, et les "
     "prompts partent vers ton Ollama local via le proxy intégré. Seule exception : si tu choisis une source "
     "externe ou un modèle cloud, les messages de cette conversation sont envoyés à ce fournisseur. Les clés API "
     "restent stockées en local."),
    ("Quels modèles sont supportés ?",
     "Tous les modèles que sert ton instance Ollama : Llama, Mistral, Gemma, Qwen, DeepSeek et le reste de la "
     "bibliothèque Ollama. Les réglages affichent la taille de chaque modèle et s’il est chargé. Tu peux aussi "
     "ajouter Claude, GPT, Mistral ou Gemini comme sources externes."),
    ("Faut-il Docker ?",
     "Non. Docker est la voie recommandée, car une seule commande lance toute la stack, mais tu peux aussi "
     "l’installer en local avec Node.js 26+, pnpm 12, Ollama et une instance MongoDB."),
    ("Est-ce gratuit ?",
     "Oui. Ollama Chat est open source sous licence MIT : libre d’utilisation, de modification et de "
     "redistribution. Les sources externes, si tu les utilises, suivent la tarification de leurs fournisseurs."),
]
# Typographie française (espaces insécables)
for k, v in list(T["fr"].items()):
    if isinstance(v, str) and k not in ("title", "description", "lang", "locale"):
        T["fr"][k] = fr_typo(v).replace("'", "\u2019")
T["fr"]["title"] = fr_typo(T["fr"]["title"])
T["fr"]["description"] = fr_typo(T["fr"]["description"])
T["fr"]["faq"] = [(fr_typo(q).replace("'", "\u2019"), fr_typo(a).replace("'", "\u2019")) for q, a in T["fr"]["faq"]]

LOCAL_MODELS = ["Ollama", "Llama", "Mistral", "Gemma", "Qwen", "DeepSeek"]
EXTERNAL = ["Claude", "GPT", "Mistral", "Gemini"]


def page_url(lang):
    return BASE_URL if lang == "en" else BASE_URL + "fr/"


# ---------------------------------------------------------------- rendu du corps
def render_body(lang: str, mode: str, assets: dict) -> str:
    t = T[lang]
    tpl = (HERE / "template.html").read_text(encoding="utf-8")

    # blocs conditionnels
    keep, drop = ("S", "C") if mode == "site" else ("C", "S")
    tpl = re.sub(rf"<!--{drop}-->.*?<!--/{drop}-->\n?", "", tpl, flags=re.S)
    tpl = re.sub(rf"<!--/?{keep}-->\n?", "", tpl)

    def lang_switch(extra_cls=""):
        other = {"en": "fr", "fr": "en"}
        if "switch" in assets:
            href = assets["switch"]
        elif mode == "site":
            href = {"en": "./" if lang == "en" else "../", "fr": "fr/" if lang == "en" else "./"}
        else:
            href = {"en": "Main.dc.html", "fr": "Fr.dc.html"}
        names = {"en": "English", "fr": "Français"}
        flags = {"en": assets["flag_gb"], "fr": assets["flag_fr"]}
        out = [f'<div class="lang-switch{extra_cls}" role="group" aria-label="{t["lang_aria"]}">']
        for code in ("en", "fr"):
            cur = ' aria-current="page"' if code == lang else ""
            out.append(
                f'<a href="{href[code]}" hreflang="{code}" lang="{code}"{cur}>'
                f'<img class="flag" src="{flags[code]}" width="20" height="14" alt="">'
                f'<span class="lang-code" aria-hidden="true">{code.upper()}</span>'
                f'<span class="sr-only">{names[code]}</span></a>')
        out.append("</div>")
        _ = other
        return "".join(out)

    chips = []
    for m in LOCAL_MODELS:
        chips.append(f'<li class="chip"><span class="dot" aria-hidden="true"></span>{m}</li>')
    for m in EXTERNAL:
        chips.append(f'<li class="chip">{icon("key")}{m} <small>API</small></li>')
    chips_html = "\n          ".join(chips)

    faq = []
    for i, (q, a) in enumerate(t["faq"]):
        if i == 0:
            open_attr = " open" if mode == "site" else ' open="{{ true }}"'
        else:
            open_attr = ""
        plus = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14"></path></svg>'
        faq.append(f'<details{open_attr}><summary><h3>{q}</h3>{plus}</summary>'
                   f'<div class="answer"><p>{a}</p></div></details>')
    faq_html = "\n        ".join(faq)

    if mode == "site":
        copy_btn = (f'<button class="copy-btn" type="button" data-action="copyCode" data-copied="{t["copied"]}" '
                    f'aria-label="{t["copy_aria"]}">'
                    f'<svg class="icon icon-copy" viewBox="0 0 24 24" aria-hidden="true">{ICONS["copy"]}</svg>'
                    f'<svg class="icon icon-check" viewBox="0 0 24 24" aria-hidden="true">{ICONS["check"]}</svg>'
                    '</button>')
    else:
        copy_btn = (f'<button class="copy-btn" type="button" onClick="{{{{ copyCode }}}}" aria-label="{t["copy_aria"]}">'
                    f'<svg class="icon icon-copy" viewBox="0 0 24 24" aria-hidden="true">{ICONS["copy"]}</svg>'
                    '</button>')

    repl = dict(t)
    repl.update(
        base=assets.get("base", ""),
        home_rel=assets.get("home_rel", "./" if mode == "site" else ("Main.dc.html" if lang == "en" else "Fr.dc.html")),
        anchor=assets.get("anchor", ""),
        legal_href=assets.get("legal_href", ""),
        privacy_href=assets.get("privacy_href", ""),
        legal_label=legal.META[lang]["label"]["legal"],
        privacy_label=legal.META[lang]["label"]["privacy"],
        legal_aria=legal.META[lang]["aria"],
        lang_switch=lang_switch(),
        lang_switch_footer=lang_switch(),
        chips=chips_html,
        faq_items=faq_html,
        copy_btn=copy_btn,
        demo_src=assets.get("demo", ""),
    )

    def sub(m):
        key = m.group(1)
        if key.startswith("i:"):
            return icon(key[2:])
        if key.startswith("star:"):
            return star(key[5:])
        if key not in repl:
            raise KeyError(key)
        return str(repl[key])

    # deux passes : les valeurs peuvent elles-mêmes contenir des [[...]]
    out = re.sub(r"\[\[([a-z0-9_:]+)\]\]", sub, tpl)
    out = re.sub(r"\[\[([a-z0-9_:]+)\]\]", sub, out)
    return out


# ---------------------------------------------------------------- page complète du site
INLINE_THEME = ("(function(){var d=document.documentElement,t;d.classList.add('js');"
                "try{t=localStorage.getItem('oc-theme')}catch(e){}"
                "if(t!=='light'&&t!=='dark'){t=window.matchMedia&&matchMedia('(prefers-color-scheme: light)')"
                ".matches?'light':'dark'}d.setAttribute('data-theme',t)})();")


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)


def jsonld(lang):
    t = T[lang]
    url = page_url(lang)
    software = {
        "@type": ["SoftwareApplication", "SoftwareSourceCode"],
        "@id": BASE_URL + "#software",
        "name": "Ollama Chat",
        "description": strip_tags(t["description"]),
        "url": url,
        "applicationCategory": "DeveloperApplication",
        "operatingSystem": "Linux, macOS, Windows",
        "softwareVersion": "1.2.0",
        "license": "https://opensource.org/licenses/MIT",
        "codeRepository": REPO,
        "programmingLanguage": "TypeScript",
        "runtimePlatform": "Node.js 26, Docker",
        "image": BASE_URL + "assets/img/logo.svg",
        "screenshot": BASE_URL + f"assets/img/demo-{lang}.webp",
        "inLanguage": ["en", "fr"],
        "isAccessibleForFree": True,
        "author": {"@type": "Person", "name": "Alexandre Gouraud", "url": "https://github.com/Alexandre-Gouraud"},
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
    }
    faq = {
        "@type": "FAQPage",
        "@id": url + "#faq",
        "inLanguage": lang,
        "mainEntity": [
            {"@type": "Question", "name": strip_tags(q),
             "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
            for q, a in t["faq"]
        ],
    }
    items = [{"@type": "ListItem", "position": 1, "name": "Ollama Chat", "item": BASE_URL}]
    if lang == "fr":
        items.append({"@type": "ListItem", "position": 2, "name": "Français", "item": url})
    crumbs = {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": items}
    data = {"@context": "https://schema.org", "@graph": [software, faq, crumbs]}
    return json.dumps(data, ensure_ascii=False, indent=2).replace("</", "<\\/")


def render_page(lang):
    t = T[lang]
    base = "" if lang == "en" else "../"
    assets = {
        "base": base,
        "flag_gb": f"{base}assets/img/flags/gb.svg",
        "flag_fr": f"{base}assets/img/flags/fr.svg",
        "legal_href": "legal/" if lang == "en" else "mentions-legales/",
        "privacy_href": "privacy/" if lang == "en" else "confidentialite/",
    }
    body = render_body(lang, "site", assets)
    url = page_url(lang)
    og_img = BASE_URL + f"assets/img/og-{lang}.png"
    other_locale = "fr_FR" if lang == "en" else "en_US"
    head = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["description"]}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{BASE_URL}">
<link rel="alternate" hreflang="fr" href="{BASE_URL}fr/">
<link rel="alternate" hreflang="x-default" href="{BASE_URL}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="author" content="Alexandre Gouraud">
<meta name="color-scheme" content="dark light">
<meta name="theme-color" content="#0a0a0f" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#f6f6f8" media="(prefers-color-scheme: light)">
<script>{INLINE_THEME}</script>
<link rel="stylesheet" href="{base}assets/css/style.css">
<link rel="icon" href="{base}assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{base}assets/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{base}assets/img/apple-touch-icon.png">
<link rel="manifest" href="{base}site.webmanifest">

<meta property="og:type" content="website">
<meta property="og:site_name" content="Ollama Chat">
<meta property="og:title" content="{t["og_title"]}">
<meta property="og:description" content="{t["description"]}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="{t["locale"]}">
<meta property="og:locale:alternate" content="{other_locale}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{t["og_alt"]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t["og_title"]}">
<meta name="twitter:description" content="{t["description"]}">
<meta name="twitter:image" content="{og_img}">
<meta name="twitter:image:alt" content="{t["og_alt"]}">

<script type="application/ld+json">
{jsonld(lang)}
</script>
<script src="{base}assets/js/main.js" defer></script>
</head>
<body>
"""
    return head + body + "\n</body>\n</html>\n"


# ---------------------------------------------------------------- pages légales
def render_subpage(lang, kind):
    """kind = 'legal' | 'privacy'. EN : /legal/, /privacy/ ; FR : /fr/mentions-legales/, /fr/confidentialite/."""
    t = T[lang]
    meta = dict(legal.META[lang][kind])
    if lang == "fr":
        meta = {k: fr_typo(v) for k, v in meta.items()}
    base = "../" if lang == "en" else "../../"          # vers la racine du site
    home = "../"                                          # vers l'accueil de la même langue
    other = "fr" if lang == "en" else "en"
    self_slug = legal.SLUGS[lang][kind]
    other_slug = legal.SLUGS[other][kind]
    switch = {lang: "./", other: base + other_slug}
    legal_href = "./" if kind == "legal" else "../" + legal.SLUGS[lang]["legal"].split("/")[-2] + "/"
    privacy_href = "./" if kind == "privacy" else "../" + legal.SLUGS[lang]["privacy"].split("/")[-2] + "/"
    assets = {
        "base": base,
        "flag_gb": f"{base}assets/img/flags/gb.svg",
        "flag_fr": f"{base}assets/img/flags/fr.svg",
        "switch": switch,
        "home_rel": home,
        "anchor": home,
        "legal_href": legal_href,
        "privacy_href": privacy_href,
    }
    body = render_body(lang, "site", assets)
    content = (legal.legal_html(lang, privacy_href) if kind == "legal" else legal.privacy_html(lang, legal_href))
    if lang == "fr":
        content = fr_typo(content)
    main = (f'<main id="main" class="legal-page">\n  <div class="container">\n'
            f'    <article class="legal">{content}    </article>\n  </div>\n</main>')
    body = re.sub(r'<main id="main">.*?</main>', lambda m: main, body, flags=re.S)
    url = BASE_URL + self_slug
    head = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{meta["title"]}</title>
<meta name="description" content="{meta["description"]}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{BASE_URL + legal.SLUGS['en'][kind]}">
<link rel="alternate" hreflang="fr" href="{BASE_URL + legal.SLUGS['fr'][kind]}">
<link rel="alternate" hreflang="x-default" href="{BASE_URL + legal.SLUGS['en'][kind]}">
<meta name="robots" content="index, follow">
<meta name="color-scheme" content="dark light">
<meta name="theme-color" content="#0a0a0f" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#f6f6f8" media="(prefers-color-scheme: light)">
<script>{INLINE_THEME}</script>
<link rel="stylesheet" href="{base}assets/css/style.css">
<link rel="icon" href="{base}assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{base}assets/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{base}assets/img/apple-touch-icon.png">
<link rel="manifest" href="{base}site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Ollama Chat">
<meta property="og:title" content="{meta["title"]}">
<meta property="og:description" content="{meta["description"]}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="{t["locale"]}">
<meta property="og:image" content="{BASE_URL}assets/img/og-{lang}.png">
<meta name="twitter:card" content="summary_large_image">
<script src="{base}assets/js/main.js" defer></script>
</head>
<body>
"""
    return self_slug, head + body + "\n</body>\n</html>\n"


def sitemap(lastmod):
    groups = [("", "fr/")] + [(legal.SLUGS["en"][k], legal.SLUGS["fr"][k]) for k in ("legal", "privacy")]
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for en, fr in groups:
        for loc in (en, fr):
            out.append("  <url>")
            out.append(f"    <loc>{BASE_URL + loc}</loc>")
            out.append(f"    <lastmod>{lastmod}</lastmod>")
            out.append(f'    <xhtml:link rel="alternate" hreflang="en" href="{BASE_URL + en}"/>')
            out.append(f'    <xhtml:link rel="alternate" hreflang="fr" href="{BASE_URL + fr}"/>')
            out.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE_URL + en}"/>')
            out.append("  </url>")
    out.append("</urlset>")
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------- artboards du canvas
DC_LOGIC = r"""class Component extends DCLogic {
  constructor(props) {
    super(props);
    this.state = { theme: null, tab: 'docker', menu: false };
  }
  renderVals() {
    const theme = this.state.theme || this.props.theme || '__THEME__';
    const tab = this.state.tab;
    const menu = this.state.menu;
    return {
      theme: theme,
      themePressed: theme === 'dark' ? 'true' : 'false',
      accent: this.props.accent ?? '#ef4444',
      violet: this.props.violet ?? '#8b5cf6',
      toggleTheme: () => this.setState({ theme: theme === 'dark' ? 'light' : 'dark' }),
      menuClass: menu ? 'is-open' : '',
      menuExpanded: menu ? 'true' : 'false',
      toggleMenu: () => this.setState({ menu: !this.state.menu }),
      dockerSelected: tab === 'docker' ? 'true' : 'false',
      localSelected: tab === 'local' ? 'true' : 'false',
      dockerHidden: tab !== 'docker',
      localHidden: tab !== 'local',
      showDocker: () => this.setState({ tab: 'docker' }),
      showLocal: () => this.setState({ tab: 'local' }),
      copyCode: (e) => {
        try {
          const code = e.currentTarget.parentElement.querySelector('code');
          navigator.clipboard.writeText(code.innerText.replace(/^\$ /gm, '').trim());
        } catch (err) {}
      }
    };
  }
}"""


def render_artboard(lang, theme, css_url, assets, title, height):
    body = render_body(lang, "canvas", assets)
    props = {
        "theme": {"editor": "enum", "options": ["dark", "light"], "default": theme, "section": "Thème"},
        "accent": {"editor": "color", "default": "#ef4444",
                   "options": ["#ef4444", "#3b82f6", "#10b981", "#f59e0b"], "section": "Palette"},
        "violet": {"editor": "color", "default": "#8b5cf6",
                   "options": ["#8b5cf6", "#ec4899", "#06b6d4", "#6366f1"], "section": "Palette"},
        "$preview": {"width": 1440, "height": height},
    }
    props_attr = json.dumps(props, ensure_ascii=False).replace("&", "&amp;").replace("'", "&#39;")
    logic = DC_LOGIC.replace("__THEME__", theme)
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
<link rel="stylesheet" href="{css_url}">
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
</style>
</helmet>
<div class="site-root" data-theme="{{{{ theme }}}}" style="--accent: {{{{ accent }}}}; --violet: {{{{ violet }}}}">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{props_attr}'>
{logic}
</script>
</body>
</html>
"""


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "site"
    if what == "site":
        (SITE / "fr").mkdir(parents=True, exist_ok=True)
        (SITE / "index.html").write_text(render_page("en"), encoding="utf-8")
        (SITE / "fr" / "index.html").write_text(render_page("fr"), encoding="utf-8")
        for lang in ("en", "fr"):
            print(lang, len(T[lang]["title"]), "chars title |", len(T[lang]["description"]), "chars description")
            for kind in ("legal", "privacy"):
                slug, html = render_subpage(lang, kind)
                (SITE / slug).mkdir(parents=True, exist_ok=True)
                (SITE / slug / "index.html").write_text(html, encoding="utf-8")
                print("  ", slug, len(legal.META[lang][kind]["title"]), "/", len(legal.META[lang][kind]["description"]))
        (SITE / "sitemap.xml").write_text(sitemap("2026-11-29"), encoding="utf-8")
    elif what == "canvas":
        cfg = json.loads(sys.argv[2])
        out = Path(cfg["out"])
        for ab in cfg["artboards"]:
            html = render_artboard(ab["lang"], ab["theme"], cfg["css"],
                                   {"flag_gb": cfg["flag_gb"], "flag_fr": cfg["flag_fr"], "demo": ab["demo"],
                                    "legal_href": BASE_URL + legal.SLUGS[ab["lang"]]["legal"],
                                    "privacy_href": BASE_URL + legal.SLUGS[ab["lang"]]["privacy"]},
                                   ab["title"], ab["height"])
            (out / ab["file"]).write_text(html, encoding="utf-8")
            print("wrote", ab["file"], len(html))
