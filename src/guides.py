"""Starter content for the guide forum.

Every line here comes from the project's own README and docs, not from
guesswork: a wrong install instruction costs more than a missing one. When the
tools change, these change with them.

The setup pass posts one thread per guide and skips any title that already
exists, so it can be re-run without duplicating anything and without
overwriting an edit made by hand on Discord.
"""

from __future__ import annotations

from dataclasses import dataclass

from . import blueprint as bp

#: Discord caps a message at 2000 characters, so guides stay short and point
#: at the README for the long version.
BODY_LIMIT = 2000

TAG_RUBIN, TAG_INSTALL, TAG_SETUP, TAG_TIP, TAG_TROUBLE = bp.GUIDE_TAGS

RUBIN_REPO = "https://github.com/Maxyull/rubin-bdo"


@dataclass(frozen=True)
class Guide:
    title: str
    tags: tuple[str, ...]
    body: str


GUIDES: tuple[Guide, ...] = (
    Guide(
        title="⏱️ Installer Rubin",
        tags=(TAG_RUBIN, TAG_INSTALL),
        body=f"""\
**Rubin, c'est quoi** : le chronomètre de quêtes pour Black Desert, sur PC Windows. Il lit le bandeau de quête en bas à droite et mesure combien de temps vous mettez.

**Téléchargement**
{RUBIN_REPO}/releases/latest

**Comment il fonctionne**
Le jeu affiche un bandeau à chaque changement d'état de quête :
- `Nouvelle quête`, en jaune → départ du chronomètre
- `Quête accomplie`, en cyan → arrêt

Rubin surveille cette seule zone, environ 400 × 160 pixels, et ne réveille la lecture que quand les pixels bougent. Quelques dizaines de lectures par heure, pas des milliers.

**Ce n'est pas un minuteur, c'est un journal.** Quand on enchaîne vite, un bandeau d'accomplissement peut passer sans être vu. Rubin note ce qu'il voit et reconstruit les durées après coup, en indiquant leur qualité : exacte, déduite, ou écartée. Il préfère écarter une mesure plutôt que l'attribuer au hasard.

⚠️ **Le classement est encore presque vide** : quelques mesures, d'un seul joueur, sur une seule chaîne. Ce sont des mesures, pas encore des références. Ça se comble en jouant.
""",
    ),
    Guide(
        title="⏱️ Lire le classement Rubin",
        tags=(TAG_RUBIN, TAG_TIP),
        body="""\
Ouvrez la fenêtre de Rubin : quatre onglets.

**Session** — où vous en êtes et ce qui vient.
**Classement** — cherchez une quête par son nom, voyez les plus rapides.
**Zones** — les trois rectangles que Rubin lit **et ce qu'il y lit à l'instant**. C'est l'onglet qui répond en une seconde à « pourquoi ça ne mesure rien ».
**Réglages** — les curseurs, la langue du client, l'opacité.

**Comment le classement est calculé**
Par **quête**, pas par chaîne, et sur la **médiane** à partir de **trois mesures minimum**.

- Par quête, parce qu'une chaîne moyenne ses quêtes rapides et ses lentes, alors qu'on choisit quête par quête.
- Sur la médiane à partir de trois, parce qu'en dessous la première place irait toujours à une quête mesurée une seule fois par quelqu'un de chanceux.

Tant que rien n'atteint le seuil, la fenêtre **le dit** au lieu d'afficher un tableau vide.

**Pourquoi certaines de vos quêtes ne comptent pas**
Rubin est un journal d'événements, pas un minuteur. Quand vous enchaînez vite, un bandeau d'accomplissement peut passer sans être vu. Rubin note ce qu'il voit et reconstruit après coup, en indiquant la qualité : **exacte** (les deux bandeaux vus), **déduite** (par la chaîne), ou **écartée**. Une quête écartée vaut mieux qu'une durée attribuée au hasard.

⚠️ **Ne posez jamais la fenêtre sur une zone de lecture.** Elle se place d'elle-même à côté du panneau de quêtes et vous prévient si vous l'y déplacez.
""",
    ),
    Guide(
        title="⚖️ Est-ce autorisé, et que sort-il de mon PC",
        tags=(TAG_RUBIN, TAG_TIP),
        body="""\
**Rubin lit des pixels à l'écran.** Rien d'autre.

Pas de lecture de la mémoire du jeu, pas d'injection, aucun fichier du client modifié, aucune action automatisée, aucune touche envoyée au jeu. C'est la même approche que les trackers utilisés par la communauté depuis des années, et c'est une **limite de conception**, pas une étape à franchir plus tard.

Cela dit, personne ne peut garantir à votre place la position de Pearl Abyss. Vous utilisez cet outil sous votre responsabilité.

**Ce qui sort de votre machine**

Vos temps de quête partent au serveur pour alimenter le classement. C'est le but de l'outil.

**Sur ce serveur Discord**, la fiche de configuration que vous remplissez est visible de l'équipe seulement, et sert à comprendre vos rapports de bug. Vous pouvez demander sa suppression.
""",
    ),
)


def check() -> list[str]:
    """Offline validation, mirrored by the test suite."""
    problems: list[str] = []
    declared = set(bp.GUIDE_TAGS)

    titles = [g.title for g in GUIDES]
    duplicates = {t for t in titles if titles.count(t) > 1}
    if duplicates:
        problems.append(f"titres de guide en double : {sorted(duplicates)}")

    for guide in GUIDES:
        if len(guide.title) > 100:
            problems.append(f"titre trop long ({len(guide.title)}) : {guide.title}")
        if len(guide.body) > BODY_LIMIT:
            problems.append(
                f"corps trop long ({len(guide.body)}) : {guide.title}"
            )
        unknown = set(guide.tags) - declared
        if unknown:
            problems.append(f"{guide.title} : étiquettes inconnues {sorted(unknown)}")
        if not guide.tags:
            problems.append(f"{guide.title} : aucune étiquette")
    return problems
