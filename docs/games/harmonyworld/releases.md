---
hide:
    - navigation
---

# Releases

## 1. Convention de versionnement proposée

Je garderais un format proche de celui que tu utilises déjà :

```
MAJOR.MINOR.PATCH-STAGE.REVISION
```

Exemples :

|Version	|Signification|
|---|---|
|`0.0.4-dev.1`|	Développement de la quatrième version mineure initiale|
|`0.0.4-dev.2`|	Deuxième itération de cette version|
|`0.0.5-dev.1`|	Nouvelle étape de développement|
|`0.1.0-alpha.1`|	Première version Alpha|
|`0.1.0-alpha.2`|	Deuxième itération Alpha|
|`0.2.0-alpha.1`|	Nouvelle étape Alpha|
|`0.5.0-beta.1`|	Première version Beta|
|`0.9.0-rc.1`|	Première Release Candidate|
|`1.0.0`|	Première version commerciale/stable|

Je conserverais ces conventions :

- `dev` : fonctionnalités en construction, changements potentiellement importants.
- `alpha` : jeu jouable, mais incomplet.
- `beta` : jeu presque complet, avec priorité à la stabilité et à l'équilibrage.
- `rc` : Release Candidate, version candidate à devenir la release.
- Version sans suffixe : version stable.

**Important** : les numéros ne sont pas des objectifs de durée. Une version peut nécessiter plusieurs itérations dev.1, dev.2, etc.

## 2. Les grandes étapes de maturité de HarmonyWorld

```
1. PRE-ALPHA
   0.0.x à 0.0.9
   
   Construction du moteur, des systèmes techniques et des premières mécaniques. Le jeu n'a pas encore besoin d'être amusant ou complet.
2. ALPHA
   0.1.0 à 0.4.x
   
   Première expérience de jeu réellement jouable. Les fonctionnalités principales apparaissent, même si le contenu est limité.
3. BETA
   0.5.0 à 0.8.x
   
   Le jeu possède ses principales fonctionnalités. On se concentre sur le contenu, l'équilibrage, les performances et les tests.
4. RELEASE CANDIDATE
   0.9.0 à 0.9.x
   
   Fonctionnalités gelées. On corrige les bugs et on prépare la distribution.
5. RELEASE
   1.0.0
   
   Première version stable et complète selon la vision définie pour la sortie initiale.
```

Les seuils sont volontairement indicatifs : il faut surtout que les critères fonctionnels soient respectés avant de changer de phase.

## 3. Roadmap des releases de HarmonyWorld

Je te propose de reprendre une logique historique proche de Minecraft, qui a traversé Classic, Indev, Infdev, Alpha, Beta et Release. Ces étapes correspondaient à de véritables changements de maturité du jeu, et pas uniquement à des numéros de versions. 
Minecraft Wiki+2

Pour HarmonyWorld, je ferais quelque chose d'un peu plus structuré, sans perdre cet esprit artisanal des débuts de Minecraft.

Je retiendrais notamment une règle :

**Chaque release doit apporter quelque chose de concret au jeu, même si ce n'est qu'une petite fonctionnalité.**

Les versions de développement peuvent être fréquentes. Les versions principales doivent, elles, représenter des jalons importants.

### 3.1 Chronologie générale

```
0.0.4 → 1.0.0
Cycle de vie envisagé de HarmonyWorld
Pre-Alpha
En cours

0.0.4 – 0.0.9
Construction du moteur, des outils et des mécaniques fondamentales.

Alpha
0.1.0 – 0.4.x
Première expérience de jeu complète et développement des piliers du gameplay.

Beta
0.5.0 – 0.8.x
Contenu, équilibrage, coopération, optimisation et stabilité.

Release Candidate
0.9.x
Gel des fonctionnalités et préparation de la sortie.

Release officielle
Objectif final

1.0.0
Première version stable et commercialisable.
```


### 3.2 PRE-ALPHA — Construction du jeu

Phase actuelle `0.0.4-dev.1`

La Pre-Alpha est la période pendant laquelle tu construis les fondations. Il n'est pas nécessaire que le jeu soit amusant ou accessible au grand public à ce stade.

Je propose les releases suivantes.

|Version|	Nom de release|	Contenu principal|
|---|---|---|
|`0.0.4`	|Multiplayer Foundation|	Update 8 : réseau, serveur dédié, joueurs distants|
|`0.0.5`|	Developer Tools|	Profiler, inspecteur, outils de debug|
|`0.0.6`	|Living World|	Biomes, grottes, minerais, structures|
|`0.0.7`	|Survival|	Santé, faim, crafting, outils, combat|
|`0.0.8`	|World Simulation|	Climat, saisons, ressources et écologie|
|`0.0.9`|	First Playable|	Première boucle de jeu cohérente|

Voici ce que je mettrais dans chacune.

#### 0.0.4 — Multiplayer Foundation

Version actuelle : 0.0.4-dev.1

**Objectif** : terminer les fondations techniques du multijoueur.

- [x] Serveur intégré.
- [x] Client / serveur séparés.
- [x] Serveur dédié.
- [x] Transport TCP.
- [x] Connexion à un serveur.
- [x] Joueurs distants.
- [x] Prédiction des interactions.
- [ ] Fiabilisation des connexions.
- [ ] Gestion des déconnexions.
- [ ] Reconnexion.
- [ ] Synchronisation robuste des chunks.
- [ ] Gestion des erreurs réseau.
- [ ] Tests de plusieurs joueurs simultanés.
- [ ] Sauvegarde fiable en multijoueur.

**Condition de release** : un joueur peut héberger un monde et plusieurs autres peuvent le rejoindre, construire, explorer et retrouver leurs modifications après redémarrage.

#### 0.0.5 — Developer Tools

**Objectif** : faciliter considérablement le développement du jeu.

- [ ] Profiler CPU.
- [ ] Profiler GPU.
- [ ] Inspecteur d'entités et de composants ECS.
- [ ] Inspecteur d'items.
- [ ] Visualiseur de chunks.
- [ ] Visualiseur de biomes.
- [ ] Carte miniature de génération du monde.
- [ ] Visualisation des ressources.
- [ ] Debug des collisions.
- [ ] Amélioration du F3.
- [ ] Hot Reload Lua.
- [ ] Hot Reload RmlUi.
- [ ] Hot Reload JSON.

**Condition de release** : disposer d'un véritable environnement de développement interne pour observer et diagnostiquer le monde sans devoir constamment modifier le code C++.

#### 0.0.6 — Living World

**Objectif** : enrichir considérablement la génération procédurale.

- [ ] Nouveaux biomes.
- [ ] Transitions entre biomes.
- [ ] Grottes et cavernes.
- [ ] Minerais et ressources souterraines.
- [ ] Rivières et lacs.
- [ ] Montagnes.
- [ ] Structures naturelles avancées.
- [ ] Ruines.
- [ ] Villages abandonnés.
- [ ] Structures procédurales.
- [ ] Amélioration de la génération des arbres.
- [ ] Amélioration des fluides.

**Condition de release** : le monde doit commencer à donner envie d'être exploré, avec une réelle diversité visuelle et des découvertes intéressantes.

#### 0.0.7 — Survival

**Objectif** : créer les premières véritables boucles de gameplay.

- [ ] Santé.
- [ ] Faim.
- [ ] Soif.
- [ ] Fatigue.
- [ ] Système de dégâts.
- [ ] Mort et réapparition.
- [ ] Outils avec durabilité.
- [ ] Armes.
- [ ] Armures.
- [ ] Système de crafting.
- [ ] Stations de fabrication.
- [ ] Conteneurs.
- [ ] Coffres.
- [ ] Premiers ennemis.
- [ ] Premières récompenses.

**Condition de release** : le joueur peut commencer avec rien, récolter des ressources, fabriquer des outils, survivre et progresser.

#### 0.0.8 — World Simulation

**Objectif** : développer le système écologique qui différenciera HarmonyWorld des autres jeux voxel.

- [ ] Gestion climatique régionale.
- [ ] Température.
- [ ] Humidité.
- [ ] Précipitations.
- [ ] Cycle des saisons.
- [ ] Déforestation.
- [ ] Pollution.
- [ ] Épuisement des sols.
- [ ] Biodiversité.
- [ ] Régénération naturelle.
- [ ] Premières catastrophes naturelles.
- [ ] Premières récompenses écologiques.
- [ ] Visualisation des données climatiques.

**Condition de release** : les actions du joueur commencent à avoir des conséquences visibles et persistantes sur son environnement.

#### 0.0.9 — First Playable

`Jalon majeur`

**Objectif** : obtenir une première version du jeu qui possède une véritable boucle de gameplay.

Contenu attendu :

- [ ] Monde procédural suffisamment riche.
- [ ] Exploration.
- [ ] Collecte de ressources.
- [ ] Inventaire.
- [ ] Crafting.
- [ ] Survie.
- [ ] Premiers ennemis.
- [ ] Construction.
- [ ] Climat élémentaire.
- [ ] Sauvegarde complète.
- [ ] Interface de jeu cohérente.
- [ ] Première expérience multijoueur fonctionnelle.

**Condition de release** : une personne extérieure au développement peut lancer HarmonyWorld, créer un monde, jouer pendant plusieurs heures, progresser et sauvegarder sa partie.

C'est à ce moment que je considérerais la Pre-Alpha terminée.

### 3.3 ALPHA — Le véritable jeu prend forme

L'Alpha est une étape très importante.

À partir de là, tu ne développes plus uniquement un moteur technique : tu construis une expérience de jeu.

Je recommande quatre grandes versions Alpha.

|Version|	Nom|	Objectif|
|---|---|---|
|`0.1.0-alpha`|	The Beginning|	Première expérience Alpha|
|`0.2.0-alpha`|	Colony|	PNJ et gestion de colonie|
|`0.3.0-alpha`|	Ecosystem|	Climat et écosystème avancés|
|`0.4.0-alpha`|	Adventure|	Exploration, quêtes et factions|

#### 0.1.0-alpha — The Beginning

- [ ] Première expérience jouable complète.
- [ ] Création et sélection des mondes.
- [ ] Première progression du joueur.
- [ ] Système de survie équilibré.
- [ ] Crafting fonctionnel.
- [ ] Construction libre.
- [ ] Premiers événements environnementaux.
- [ ] Premiers ennemis.
- [ ] Premières récompenses.
- [ ] Sauvegarde et chargement fiables.
- [ ] Première interface utilisateur aboutie.

**Objectif** : rendre le jeu suffisamment intéressant pour qu'un petit groupe de testeurs puisse réellement y jouer.

#### 0.2.0-alpha — Colony

- [ ] Introduction des PNJ.
- [ ] Besoins des PNJ.
- [ ] Système de jobs.
- [ ] Métiers.
- [ ] Navigation et pathfinding.
- [ ] Collecte autonome.
- [ ] Agriculture.
- [ ] Construction par les PNJ.
- [ ] Gestion des stocks.
- [ ] Logements.
- [ ] Développement de la colonie.
- [ ] Première faction gobeline.
- [ ] Premiers raids.

**Objectif** : faire apparaître la dimension Stonehearth du projet.

#### 0.3.0-alpha — Ecosystem

- [ ] Simulation écologique plus complète.
- [ ] Évolution des régions.
- [ ] Migration des animaux.
- [ ] Évolution des forêts.
- [ ] Fertilité des sols.
- [ ] Catastrophes naturelles avancées.
- [ ] Récompenses écologiques.
- [ ] Impact des colonies sur l'environnement.
- [ ] Interactions entre climat et agriculture.
- [ ] Carte climatique.
- [ ] Esprit du monde ou oracle.
- [ ] Quêtes écologiques.

**Objectif** : faire du monde un véritable acteur du gameplay.

#### 0.4.0-alpha — Adventure

- [ ] Système de quêtes.
- [ ] Dialogues.
- [ ] Personnages importants.
- [ ] Donjons.
- [ ] Boss.
- [ ] Factions avancées.
- [ ] Diplomatie.
- [ ] Commerce.
- [ ] Exploration avancée.
- [ ] Points d'intérêt.
- [ ] Carte du monde inspirée de Cube World.
- [ ] Progression et achievements.
- [ ] Événements dynamiques.

**Objectif** : donner au joueur des objectifs à long terme et une véritable aventure à vivre.

### 3.4 BETA — Contenu et stabilité

La Beta ne doit plus être une période où l'on ajoute constamment de nouveaux systèmes fondamentaux.

Les systèmes principaux existent. Il faut maintenant les enrichir, les équilibrer et les rendre agréables à utiliser.

|Version|	Nom|	Objectif|
|---|---|---|
|`0.5.0-beta`|	Multiplayer|	Coopération complète|
|`0.6.0-beta`|	Civilization|	Développement des colonies|
|`0.7.0-beta`|	Content Update|	Richesse du contenu|
|`0.8.0-beta`|	Polish & Performance|	Optimisation et finition|

#### 0.5.0-beta — Multiplayer

- [ ] Multijoueur coopératif abouti.
- [ ] Gestion des permissions.
- [ ] Chat.
- [ ] Gestion des joueurs.
- [ ] Partage des ressources.
- [ ] Colonies communes.
- [ ] Quêtes coopératives.
- [ ] Événements partagés.
- [ ] Serveurs dédiés stabilisés.
- [ ] Sécurité réseau renforcée.
- [ ] Tests de charge.

**Objectif** : faire de la coopération une expérience complète et non une simple fonctionnalité technique.

#### 0.6.0-beta — Civilization

- [ ] Arbres technologiques.
- [ ] Technologies de colonie.
- [ ] Énergie hydraulique.
- [ ] Énergie éolienne.
- [ ] Agriculture avancée.
- [ ] Artisanat avancé.
- [ ] Économie.
- [ ] Commerce entre factions.
- [ ] Développement démographique.
- [ ] Gestion avancée des colonies.
- [ ] Défenses et fortifications.

**Objectif** : permettre aux joueurs de développer de véritables civilisations.

#### 0.7.0-beta — Content Update

- [ ] Nouveaux biomes.
- [ ] Nouveaux animaux.
- [ ] Nouveaux ennemis.
- [ ] Nouveaux donjons.
- [ ] Nouveaux boss.
- [ ] Nouvelles structures.
- [ ] Nouvelles ressources.
- [ ] Nouvelles recettes.
- [ ] Nouvelles quêtes.
- [ ] Nouvelles factions.
- [ ] Nouveaux événements saisonniers.
- [ ] Amélioration de la progression.

**Objectif** : enrichir considérablement la durée de vie du jeu.

#### 0.8.0-beta — Polish & Performance

- [ ] Optimisation CPU.
- [ ] Optimisation GPU.
- [ ] Optimisation réseau.
- [ ] Optimisation des sauvegardes.
- [ ] Amélioration des interfaces.
- [ ] Amélioration des animations.
- [ ] Audio complet.
- [ ] Effets graphiques.
- [ ] Paramètres avancés.
- [ ] Accessibilité.
- [ ] Support manette.
- [ ] Compatibilité Windows/Linux.
- [ ] Stabilisation des mods.
- [ ] Tests de longues sessions.

**Objectif** : atteindre une qualité suffisamment élevée pour envisager la sortie.

### 3.5 RELEASE CANDIDATE — Préparation finale

#### 0.9.0-rc.1 — Release Candidate

- [ ] Gel des fonctionnalités.
- [ ] Gel des nouvelles mécaniques.
- [ ] Correction des bugs critiques.
- [ ] Tests de sauvegarde.
- [ ] Tests multijoueurs.
- [ ] Tests de performances.
- [ ] Vérification des dépendances.
- [ ] Vérification des licences.
- [ ] Vérification des builds.
- [ ] Vérification des installations.
- [ ] Documentation utilisateur.
- [ ] Préparation des packages.

Les éventuelles versions `rc.2`, `rc.3`, etc. serviront uniquement à corriger les problèmes découverts pendant les tests.

Règle : aucune nouvelle fonctionnalité ne doit être intégrée pendant cette période, sauf exception justifiée.

#### 0.9.0 — Release Candidate finale

La version est considérée comme prête si :

- Aucun bug bloquant connu.
- Aucun problème de corruption des sauvegardes.
- Les fonctionnalités annoncées sont opérationnelles.
- Windows et Linux sont validés.
- Le multijoueur est stable.
- La distribution est fonctionnelle.

### 3.6 RELEASE — HarmonyWorld 1.0.0

`Version officielle`

#### 1.0.0 — First Official Release

La première version officielle doit proposer une expérience complète autour des piliers de HarmonyWorld :

- Exploration.
- Survie.
- Construction.
- Crafting.
- Climat.
- Écologie.
- PNJ.
- Colonies.
- Factions.
- Aventure.
- Multijoueur coopératif.
- Sauvegardes fiables.
- Support Windows et Linux.

L'objectif n'est pas d'avoir absolument toutes les idées imaginées depuis le début.

L'objectif est d'avoir un jeu cohérent, stable, amusant et suffisamment riche pour être commercialisé.

---

## 4. Comment gérer les petites releases de développement ?

Je te recommande de conserver un fonctionnement très proche de celui que tu utilises aujourd'hui.

Par exemple, pour la version `0.0.4` :

```
0.0.4-dev.1   Update 8 actuelle
0.0.4-dev.2   Fiabilisation réseau
0.0.4-dev.3   Gestion des déconnexions
0.0.4-dev.4   Synchronisation et sauvegardes
0.0.4-dev.5   Optimisations réseau
0.0.4         Multiplayer Foundation
```

Puis :

```
0.0.5-dev.1   Début des outils développeur
0.0.5-dev.2   Profiler
0.0.5-dev.3   Inspecteur ECS
0.0.5-dev.4   Visualiseur de monde
0.0.5-dev.5   Hot Reload
0.0.5         Developer Tools
```

Le principe est simple :

- `dev.1`, `dev.2`, etc. : chaque nouvelle livraison de développement.
- La version sans suffixe : jalon terminé et validé.
- La version suivante : nouveau chantier.

Tu peux publier des versions intermédiaires très régulièrement sans être obligé de terminer toute une grande fonctionnalité.

## 5. Règles importantes pour ton versionnement

Je te recommande de fixer les règles suivantes dès maintenant.

|Situation|	Action|
|---|---|
|Nouvelle fonctionnalité|	Incrémenter `dev.N`|
|Correction de bug|	Incrémenter `dev.N`|
|Refactoring important|	Incrémenter `dev.N`|
|Jalon terminé|	Retirer le suffixe|
|Nouvelle grande étape|	Incrémenter le numéro mineur|
|Première Alpha|	Passer à `0.1.0-alpha.1`|
|Première Beta|	Passer à `0.5.0-beta.1`|
|Première RC|	Passer à `0.9.0-rc.1`|
|Première release|	Passer à `1.0.0`|

Une précision technique : ton format `0.0.4-dev.1` est compatible avec le format de versionnement [Semantic Versioning](https://semver.org/lang/fr/). Il faudra simplement veiller à conserver une progression cohérente des versions.

## 6. Document prêt à intégrer au projet

Je te conseille de créer un fichier supplémentaire RELEASES.md, indépendant de ROADMAP.md.

- `ROADMAP.md` : ce que le jeu doit devenir.
- `RELEASES.md` : ce qui doit être intégré dans chaque version.
- `CHANGELOG.md` : ce qui a réellement été intégré dans les versions publiées.