---
hide:
-  navigation
---

# HarmonyWorld — Roadmap du projet

> **Vision :** Créer un jeu de survie, d'aventure, de construction et de gestion de colonie dans un univers voxel vivant, évolutif et réactif aux actions des joueurs.
>
> **Technologies :** C++, Lua, OpenGL, CMake, RmlUi.
>
> **Plateformes cibles :** Windows et Linux.
>
> **Philosophie :** Un moteur propriétaire, modulaire, performant et entièrement maîtrisé, avec un contenu piloté par les données et les scripts.

---

## 1. Vision du jeu

HarmonyWorld est un jeu 3D voxel qui combine plusieurs genres :

- **Minecraft :** exploration, survie, construction, crafting, collecte de ressources et créativité.
- **Stonehearth :** gestion de colonie, PNJ autonomes, métiers, besoins, construction et défense.
- **Cube World :** aventure, exploration, progression, quêtes, découvertes et diversité des régions.

Sa particularité principale sera un monde vivant dont les ressources, le climat, les écosystèmes et les populations évoluent en fonction des actions des joueurs.

Le joueur ne doit pas simplement exploiter un monde : il doit apprendre à y vivre, à le transformer et à préserver son équilibre.

### 1.1 Piliers fondamentaux

1. **Exploration :** un monde infini, varié, riche en découvertes et en secrets.
2. **Construction :** liberté de construire des habitations, des structures et des colonies.
3. **Survie :** gestion des ressources, des besoins, des dangers et de l'environnement.
4. **Gestion :** recrutement, organisation et développement d'une population de PNJ.
5. **Aventure :** quêtes, factions, donjons, événements et progression.
6. **Écologie :** un monde qui réagit aux décisions et aux comportements des joueurs.
7. **Multijoueur :** coopération autour de l'exploration et du développement de colonies.
8. **Modding :** possibilité d'étendre le jeu grâce à Lua et aux données externes.

---

## 2. Roadmap de développement

{{ progress }}

### PHASE 1 — Consolidation du moteur

**Objectif :** Transformer le prototype fonctionnel en une base technique solide capable d'accueillir les futures fonctionnalités.

{{ progress_section }}

#### 1.1 Architecture et stabilité
- [ ] Auditer l'architecture actuelle.
- [ ] Vérifier la séparation entre moteur et contenu du jeu.
- [ ] Vérifier la séparation client / serveur.
- [ ] Uniformiser la gestion des erreurs.
- [ ] Améliorer le système de logs.
- [ ] Ajouter des assertions et des contrôles de cohérence.
- [ ] Établir une politique de gestion des ressources.
- [ ] Vérifier les cycles de vie des objets et des entités.
- [ ] Ajouter des tests unitaires pour les systèmes critiques.

#### 1.2 Performance
- [ ] Profiler le CPU et le GPU.
- [ ] Identifier les principaux goulots d'étranglement.
- [ ] Optimiser le chargement et le déchargement des chunks.
- [ ] Optimiser le greedy meshing.
- [ ] Améliorer le frustum culling.
- [ ] Optimiser les allocations mémoire.
- [ ] Vérifier les performances du job system.
- [ ] Mesurer les performances avec plusieurs joueurs.

#### 1.3 Multiplateforme
- [ ] Valider les builds Windows.
- [ ] Mettre en place un build Linux.
- [ ] Vérifier les chemins et accès aux fichiers.
- [ ] Uniformiser les paramètres CMake.
- [ ] Mettre en place une intégration continue.
- [ ] Tester les sauvegardes entre plateformes.

#### 1.4 Système de configuration
- [ ] Centraliser les paramètres du moteur.
- [ ] Définir les paramètres graphiques.
- [ ] Définir les paramètres de génération du monde.
- [ ] Définir les paramètres réseau.
- [ ] Définir les paramètres de simulation.
- [ ] Ajouter la validation des fichiers JSON.

**Critères de validation :**
- Le projet compile sous Windows et Linux.
- Les fonctionnalités actuelles restent opérationnelles.
- Les systèmes critiques sont testables.
- Les performances disposent d'une première référence mesurable.

---

### PHASE 2 — Outils internes et expérience développeur

**Objectif :** Construire les outils qui permettront de développer HarmonyWorld efficacement.

{{ progress_section }}

#### 2.1 Outils de debug
- [ ] Améliorer l'écran F3.
- [ ] Ajouter les informations CPU / GPU.
- [ ] Afficher les chunks chargés.
- [ ] Afficher les chunks en attente de génération.
- [ ] Afficher les temps de génération et de meshing.
- [ ] Afficher les informations réseau.
- [ ] Afficher les informations des entités.
- [ ] Ajouter un mode debug visuel des collisions.

#### 2.2 Visualiseur de monde
- [ ] Créer une carte miniature du monde.
- [ ] Visualiser la génération complète des chunks.
- [ ] Afficher les biomes.
- [ ] Afficher les ressources.
- [ ] Afficher les structures générées.
- [ ] Afficher les régions climatiques.
- [ ] Permettre de naviguer dans la carte.
- [ ] Ajouter des filtres d'affichage.

#### 2.3 Inspecteur d'entités et d'objets
- [ ] Inspecter les entités.
- [ ] Inspecter les composants ECS.
- [ ] Inspecter les items.
- [ ] Afficher les propriétés des blocs.
- [ ] Modifier certaines valeurs à chaud.
- [ ] Ajouter une recherche.

#### 2.4 Profiler
- [ ] Créer un profiler CPU.
- [ ] Ajouter un suivi du GPU.
- [ ] Mesurer les temps par système.
- [ ] Mesurer les temps de simulation.
- [ ] Visualiser les performances réseau.
- [ ] Ajouter un historique des mesures.

#### 2.5 Hot Reload
- [ ] Recharger les scripts Lua sans redémarrage.
- [ ] Recharger les fichiers de configuration JSON.
- [ ] Recharger les définitions de blocs et d'items.
- [ ] Recharger les interfaces RmlUi.
- [ ] Recharger les ressources graphiques lorsque possible.

**Critères de validation :**
- Les développeurs peuvent inspecter le monde sans modifier le code.
- Les scripts et interfaces peuvent être modifiés sans recompiler le moteur.
- Les outils de debug sont utilisables pendant une session de jeu.

---

### PHASE 3 — Monde et génération procédurale avancée

**Objectif :** Donner au monde une identité visuelle et une diversité suffisantes pour soutenir l'exploration.

{{ progress_section }}

#### 3.1 Biomes
- [ ] Définir une architecture extensible de biomes.
- [ ] Créer des biomes forestiers.
- [ ] Créer des plaines.
- [ ] Créer des déserts.
- [ ] Créer des montagnes.
- [ ] Créer des marécages.
- [ ] Créer des régions enneigées.
- [ ] Créer des biomes rares.
- [ ] Ajouter des transitions naturelles entre biomes.
- [ ] Faire varier la végétation selon les biomes.

#### 3.2 Structures procédurales
- [ ] Améliorer la génération des arbres.
- [ ] Ajouter différentes espèces végétales.
- [ ] Générer des rochers et formations naturelles.
- [ ] Ajouter des grottes.
- [ ] Ajouter des cavernes souterraines.
- [ ] Ajouter des ruines.
- [ ] Ajouter des villages abandonnés.
- [ ] Ajouter des structures rares.
- [ ] Ajouter des donjons.
- [ ] Permettre de définir les structures avec des données externes.

#### 3.3 Monde souterrain
- [ ] Génération de grottes connectées.
- [ ] Génération de minerais.
- [ ] Ajout de ressources rares.
- [ ] Ajout de cavernes aquatiques.
- [ ] Ajout de zones dangereuses.
- [ ] Génération de lieux secrets.

#### 3.4 Eau et environnement
- [ ] Améliorer les écoulements.
- [ ] Définir les règles de propagation des fluides.
- [ ] Ajouter les sources d'eau.
- [ ] Ajouter des rivières.
- [ ] Ajouter des lacs.
- [ ] Ajouter des cascades.
- [ ] Ajouter des océans.
- [ ] Ajouter des interactions avec le terrain.

#### 3.5 Ambiance
- [ ] Améliorer le cycle jour / nuit.
- [ ] Corriger l'ordre de rendu du soleil et des nuages.
- [ ] Ajouter des étoiles.
- [ ] Ajouter des aurores boréales.
- [ ] Ajouter des effets atmosphériques.
- [ ] Améliorer le brouillard.
- [ ] Ajouter des effets météorologiques.
- [ ] Ajouter les sons environnementaux.

**Critères de validation :**
- Chaque région possède une identité reconnaissable.
- La génération reste déterministe avec une seed.
- Les structures ne provoquent pas de problèmes de génération entre chunks.
- Le monde reste performant pendant l'exploration.

---

### PHASE 4 — Systèmes fondamentaux de gameplay

**Objectif :** Faire passer HarmonyWorld d'un moteur de voxel à un véritable jeu.

{{ progress_section }}

#### 4.1 Inventaire et objets
- [ ] Finaliser le système d'inventaire.
- [ ] Définir les catégories d'items.
- [ ] Ajouter les piles d'objets.
- [ ] Ajouter les objets équipables.
- [ ] Ajouter les outils.
- [ ] Ajouter les armes.
- [ ] Ajouter les armures.
- [ ] Ajouter les objets consommables.
- [ ] Ajouter les conteneurs.
- [ ] Ajouter les coffres.
- [ ] Ajouter les interactions avec les conteneurs.

#### 4.2 Crafting
- [ ] Définir les recettes en Lua ou JSON.
- [ ] Créer une interface de crafting.
- [ ] Ajouter le crafting manuel.
- [ ] Ajouter les stations de fabrication.
- [ ] Ajouter les recettes débloquables.
- [ ] Ajouter les recettes avancées.
- [ ] Ajouter la gestion des ressources nécessaires.

#### 4.3 Survie
- [ ] Ajouter la santé.
- [ ] Ajouter la faim.
- [ ] Ajouter la soif.
- [ ] Ajouter la fatigue.
- [ ] Ajouter les dégâts environnementaux.
- [ ] Ajouter les effets de statut.
- [ ] Ajouter la mort du joueur.
- [ ] Ajouter la réapparition.
- [ ] Définir les règles de survie selon le mode de jeu.

#### 4.4 Progression
- [ ] Ajouter l'expérience.
- [ ] Ajouter les compétences.
- [ ] Ajouter les spécialisations.
- [ ] Ajouter les achievements.
- [ ] Ajouter les statistiques de progression.
- [ ] Ajouter les récompenses de découverte.

#### 4.5 Combat
- [ ] Ajouter les dégâts.
- [ ] Ajouter les armes de mêlée.
- [ ] Ajouter les armes à distance.
- [ ] Ajouter les projectiles.
- [ ] Ajouter les armures et résistances.
- [ ] Ajouter les ennemis de base.
- [ ] Ajouter les comportements de combat.
- [ ] Ajouter les effets visuels et sonores.

**Critères de validation :**
- Un joueur peut récolter, stocker, transformer et utiliser des ressources.
- Une boucle de survie complète est jouable.
- La progression est sauvegardée et synchronisée en multijoueur.

---

### PHASE 5 — Saisons, climat et écosystème vivant

**Objectif :** Faire du système écologique l'une des principales signatures de HarmonyWorld.

{{ progress_section }}

#### 5.1 Simulation climatique régionale
- [ ] Définir des régions climatiques.
- [ ] Créer un système de simulation périodique.
- [ ] Ajouter la température.
- [ ] Ajouter l'humidité.
- [ ] Ajouter les précipitations.
- [ ] Ajouter les périodes de sécheresse.
- [ ] Ajouter les vents.
- [ ] Ajouter les événements météorologiques.

#### 5.2 Système écologique
- [ ] Ajouter un indicateur de déforestation.
- [ ] Ajouter un indicateur de pollution.
- [ ] Ajouter un indicateur d'épuisement des sols.
- [ ] Ajouter un indicateur de biodiversité.
- [ ] Ajouter la régénération naturelle des ressources.
- [ ] Ajouter la replantation.
- [ ] Ajouter la croissance des végétaux.
- [ ] Ajouter les conséquences de la surexploitation.
- [ ] Ajouter les interactions entre espèces.

#### 5.3 Saisons
- [ ] Définir les quatre saisons.
- [ ] Modifier les températures selon les saisons.
- [ ] Modifier les récoltes.
- [ ] Modifier la végétation.
- [ ] Modifier le comportement des animaux.
- [ ] Ajouter des événements saisonniers.
- [ ] Adapter les besoins des PNJ.

#### 5.4 Catastrophes naturelles
- [ ] Sécheresses.
- [ ] Incendies de forêt.
- [ ] Inondations.
- [ ] Tempêtes.
- [ ] Érosion.
- [ ] Gel intense.
- [ ] Désertification.
- [ ] Définir les conditions de déclenchement.
- [ ] Ajouter les possibilités de prévention.

#### 5.5 Récompenses écologiques
- [ ] Faire apparaître des ressources rares dans les zones préservées.
- [ ] Ajouter des animaux rares.
- [ ] Ajouter des floraisons exceptionnelles.
- [ ] Ajouter des sources naturelles.
- [ ] Ajouter des filons révélés.
- [ ] Améliorer la fertilité des sols.
- [ ] Développer les récompenses liées aux actions positives.

#### 5.6 Visualisation
- [ ] Créer une carte climatique.
- [ ] Créer une carte de pollution.
- [ ] Créer une carte de biodiversité.
- [ ] Afficher les alertes environnementales.
- [ ] Ajouter des informations contextuelles sur l'état des régions.

**Critères de validation :**
- Les actions du joueur ont des conséquences visibles.
- Les écosystèmes évoluent même sans intervention directe.
- Les récompenses écologiques ont une utilité concrète.
- Les simulations sont synchronisées côté serveur et restent économes en ressources.

---

### PHASE 6 — PNJ, colonie et factions

**Objectif :** Introduire la dimension Stonehearth avec une population autonome et une véritable gestion de colonie.

{{ progress_section }}

#### 6.1 PNJ
- [ ] Créer le système d'entités PNJ.
- [ ] Ajouter les besoins fondamentaux.
- [ ] Ajouter la faim et la soif.
- [ ] Ajouter le sommeil.
- [ ] Ajouter le moral.
- [ ] Ajouter les relations sociales.
- [ ] Ajouter les routines quotidiennes.
- [ ] Ajouter les comportements autonomes.
- [ ] Ajouter la navigation et le pathfinding.

#### 6.2 Métiers et tâches
- [ ] Ajouter les métiers.
- [ ] Ajouter les tâches prioritaires.
- [ ] Ajouter un système de jobs.
- [ ] Ajouter la collecte de ressources.
- [ ] Ajouter la construction.
- [ ] Ajouter l'agriculture.
- [ ] Ajouter l'artisanat.
- [ ] Ajouter la gestion des stocks.
- [ ] Ajouter les spécialisations.

#### 6.3 Colonies
- [ ] Permettre la création d'une colonie.
- [ ] Ajouter les zones de construction.
- [ ] Ajouter les bâtiments fonctionnels.
- [ ] Ajouter les logements.
- [ ] Ajouter les entrepôts.
- [ ] Ajouter les fermes.
- [ ] Ajouter les ateliers.
- [ ] Ajouter les bâtiments de défense.
- [ ] Ajouter la gestion des ressources collectives.
- [ ] Ajouter la croissance de la population.

#### 6.4 Factions
- [ ] Ajouter les factions.
- [ ] Ajouter les relations diplomatiques.
- [ ] Ajouter les gobelins.
- [ ] Ajouter les factions hostiles.
- [ ] Ajouter les camps ennemis.
- [ ] Ajouter les raids.
- [ ] Ajouter les alliances.
- [ ] Ajouter les échanges commerciaux.
- [ ] Ajouter les conséquences de l'expansion territoriale.

#### 6.5 Interactions écologiques
- [ ] Adapter les besoins des PNJ à l'environnement.
- [ ] Ajouter les effets de la pollution sur la santé.
- [ ] Ajouter les effets des sols épuisés sur l'agriculture.
- [ ] Ajouter les migrations animales.
- [ ] Faire varier le moral selon l'environnement.
- [ ] Faire réagir les factions à l'exploitation excessive.

**Critères de validation :**
- Une petite colonie peut fonctionner de manière autonome.
- Les PNJ peuvent réaliser des tâches sans intervention constante.
- Les ressources et besoins sont correctement gérés.
- La colonie subit les conséquences de son environnement.

---

### PHASE 7 — Exploration, aventure et quêtes

**Objectif :** Donner aux joueurs des raisons de parcourir le monde et de découvrir son histoire.

{{ progress_section }}

#### 7.1 Exploration
- [ ] Ajouter des points d'intérêt.
- [ ] Ajouter une carte du monde.
- [ ] Ajouter une carte locale.
- [ ] Ajouter les marqueurs personnalisés.
- [ ] Ajouter les lieux secrets.
- [ ] Ajouter les récompenses d'exploration.
- [ ] Ajouter les événements aléatoires.

#### 7.2 Quêtes
- [ ] Créer un système de quêtes Lua.
- [ ] Ajouter les objectifs.
- [ ] Ajouter les prérequis.
- [ ] Ajouter les récompenses.
- [ ] Ajouter les quêtes dynamiques.
- [ ] Ajouter les chaînes de quêtes.
- [ ] Ajouter les quêtes liées aux factions.
- [ ] Ajouter les quêtes écologiques.

#### 7.3 Personnages et histoire
- [ ] Ajouter les personnages importants.
- [ ] Ajouter les dialogues.
- [ ] Ajouter les marchands.
- [ ] Ajouter des personnages itinérants.
- [ ] Ajouter l'esprit du monde ou un oracle.
- [ ] Ajouter des histoires propres aux régions.
- [ ] Ajouter des événements narratifs.

#### 7.4 Donjons et défis
- [ ] Ajouter les donjons procéduraux.
- [ ] Ajouter les boss.
- [ ] Ajouter les énigmes.
- [ ] Ajouter les trésors.
- [ ] Ajouter les événements rares.
- [ ] Ajouter des récompenses uniques.

**Critères de validation :**
- Le joueur dispose de plusieurs objectifs d'exploration.
- Les quêtes peuvent être créées sans modifier le code C++.
- Les découvertes et événements sont cohérents avec le monde.

---

### PHASE 8 — Multijoueur avancé

**Objectif :** Transformer la base réseau actuelle en une expérience multijoueur complète.

{{ progress_section }}

#### 8.1 Réseau
- [ ] Auditer le protocole TCP.
- [ ] Mesurer les performances réseau.
- [ ] Ajouter une gestion robuste de la déconnexion.
- [ ] Ajouter la reconnexion.
- [ ] Ajouter la gestion des erreurs réseau.
- [ ] Ajouter les versions de protocole.
- [ ] Ajouter les limites de paquets.
- [ ] Ajouter la compression des données.
- [ ] Optimiser la réplication des chunks.
- [ ] Optimiser la synchronisation des entités.
- [ ] Vérifier les cas de forte latence.
- [ ] Tester les pertes et interruptions de connexion.

#### 8.2 Expérience multijoueur
- [ ] Créer un écran de connexion.
- [ ] Créer un navigateur de serveurs.
- [ ] Ajouter les invitations.
- [ ] Ajouter les noms de joueurs.
- [ ] Ajouter un chat.
- [ ] Ajouter les permissions.
- [ ] Ajouter les administrateurs.
- [ ] Ajouter les commandes serveur.
- [ ] Ajouter la sauvegarde automatique.
- [ ] Ajouter la gestion des joueurs déconnectés.

#### 8.3 Coopération
- [ ] Partager les colonies.
- [ ] Ajouter les rôles.
- [ ] Ajouter les permissions de construction.
- [ ] Ajouter les ressources communes.
- [ ] Ajouter les projets collectifs.
- [ ] Ajouter les quêtes coopératives.
- [ ] Ajouter les événements mondiaux partagés.
- [ ] Ajouter les récompenses de coopération.

#### 8.4 Sécurité
- [ ] Renforcer la validation serveur.
- [ ] Vérifier toutes les interactions client.
- [ ] Ajouter des limites d'utilisation.
- [ ] Prévenir les abus de paquets.
- [ ] Ajouter une protection contre les modifications non autorisées.
- [ ] Tester les comportements malveillants.

**Critères de validation :**
- Plusieurs joueurs peuvent construire et explorer ensemble.
- Le serveur reste autoritaire sur les actions importantes.
- Les sauvegardes sont cohérentes.
- Les déconnexions ne corrompent pas le monde.

---

### PHASE 9 — Modes de jeu

**Objectif :** Permettre plusieurs expériences avec les mêmes systèmes fondamentaux.

{{ progress_section }}

#### 9.1 Mode aventure
- [ ] Progression structurée.
- [ ] Quêtes.
- [ ] Exploration.
- [ ] Défis.
- [ ] Récompenses.
- [ ] Développement de colonie.

#### 9.2 Mode survie / hardcore
- [ ] Ressources limitées.
- [ ] Dangers renforcés.
- [ ] Mort définitive.
- [ ] Gestion approfondie des besoins.
- [ ] Conséquences environnementales plus importantes.

#### 9.3 Mode sandbox
- [ ] Construction libre.
- [ ] Ressources illimitées.
- [ ] Contrôle des conditions météorologiques.
- [ ] Contrôle du temps.
- [ ] Gestion des entités.
- [ ] Outils de construction avancés.

#### 9.4 Configuration des parties
- [ ] Définir les règles dans des fichiers Lua.
- [ ] Ajouter des paramètres personnalisés.
- [ ] Permettre la création de variantes.
- [ ] Synchroniser les règles entre serveur et clients.

**Critères de validation :**
- Les modes utilisent les mêmes systèmes de jeu.
- Les règles sont configurables sans modifier le moteur.

---

### PHASE 10 — Modding et personnalisation

**Objectif :** Faire de HarmonyWorld une plateforme extensible par la communauté.

{{ progress_section }}

#### 10.1 Architecture des mods
- [ ] Définir le format des mods.
- [ ] Ajouter un système de chargement.
- [ ] Ajouter les dépendances entre mods.
- [ ] Ajouter les priorités de chargement.
- [ ] Ajouter la gestion des versions.
- [ ] Ajouter les permissions des scripts.

#### 10.2 Contenu modifiable
- [ ] Ajouter des blocs.
- [ ] Ajouter des items.
- [ ] Ajouter des recettes.
- [ ] Ajouter des biomes.
- [ ] Ajouter des structures.
- [ ] Ajouter des PNJ.
- [ ] Ajouter des factions.
- [ ] Ajouter des quêtes.
- [ ] Ajouter des règles de jeu.

#### 10.3 Documentation
- [ ] Documenter l'API Lua.
- [ ] Créer des exemples de mods.
- [ ] Créer un guide de création de contenu.
- [ ] Ajouter des outils de validation.
- [ ] Ajouter des messages d'erreur compréhensibles.

#### 10.4 Partage
- [ ] Ajouter l'importation de mods.
- [ ] Ajouter l'exportation de mods.
- [ ] Ajouter le partage de constructions.
- [ ] Étudier une plateforme communautaire.

**Critères de validation :**
- Un moddeur peut ajouter du contenu sans compiler le moteur.
- Les mods peuvent être installés et retirés proprement.
- Les serveurs multijoueurs peuvent vérifier la compatibilité des mods.

---

### PHASE 11 — Finition et expérience utilisateur

**Objectif :** Donner au jeu une qualité visuelle, sonore et ergonomique cohérente.

{{ progress_section }}

#### 11.1 Interface
- [ ] Créer les menus principaux.
- [ ] Créer les paramètres.
- [ ] Créer l'écran de sélection des mondes.
- [ ] Créer l'écran de chargement.
- [ ] Créer les interfaces de gestion de colonie.
- [ ] Améliorer l'inventaire.
- [ ] Ajouter les animations d'interface.
- [ ] Ajouter les infobulles.
- [ ] Ajouter la navigation clavier et manette.

#### 11.2 Graphismes
- [ ] Définir une direction artistique.
- [ ] Créer un système de matériaux.
- [ ] Ajouter des effets de lumière.
- [ ] Ajouter des ombres.
- [ ] Ajouter des effets de particules avancés.
- [ ] Améliorer l'eau.
- [ ] Ajouter des effets météo.
- [ ] Ajouter des animations de personnages.
- [ ] Ajouter les animations des créatures.

#### 11.3 Audio
- [ ] Ajouter les sons des blocs.
- [ ] Ajouter les sons d'ambiance.
- [ ] Ajouter la musique.
- [ ] Ajouter les sons des créatures.
- [ ] Ajouter les sons des interfaces.
- [ ] Ajouter la spatialisation audio.

#### 11.4 Accessibilité
- [ ] Paramétrage des contrôles.
- [ ] Options graphiques.
- [ ] Options audio.
- [ ] Échelle des interfaces.
- [ ] Sous-titres.
- [ ] Options de lisibilité.
- [ ] Sauvegarde des préférences.

#### 11.5 Fonctionnalités communautaires
- [ ] Ajouter un mode photo.
- [ ] Ajouter la capture d'écran.
- [ ] Ajouter le partage de constructions.
- [ ] Ajouter des outils de présentation des colonies.

---

### PHASE 12 — Préparation à la commercialisation

**Objectif :** Préparer une version distribuable et commercialisable.

{{ progress_section }}

#### 12.1 Qualité
- [ ] Effectuer une campagne de tests.
- [ ] Corriger les bugs critiques.
- [ ] Tester les sauvegardes sur de longues sessions.
- [ ] Tester les mondes volumineux.
- [ ] Tester les serveurs avec plusieurs joueurs.
- [ ] Optimiser les temps de démarrage.
- [ ] Vérifier les performances sur différentes configurations.

#### 12.2 Distribution
- [ ] Créer les builds Windows.
- [ ] Créer les builds Linux.
- [ ] Automatiser les packages.
- [ ] Ajouter les fichiers de configuration par défaut.
- [ ] Ajouter les ressources nécessaires.
- [ ] Ajouter un système de mise à jour.

#### 12.3 Propriété intellectuelle et licences
- [ ] Auditer les dépendances.
- [ ] Vérifier les licences des bibliothèques.
- [ ] Vérifier les licences des ressources graphiques.
- [ ] Vérifier les licences des sons et musiques.
- [ ] Vérifier les licences des polices.
- [ ] Maintenir THIRD_PARTY_LICENSES.
- [ ] Vérifier les conditions de redistribution commerciale.

#### 12.4 Publication
- [ ] Préparer une page de présentation.
- [ ] Créer une bande-annonce.
- [ ] Préparer des captures d'écran.
- [ ] Créer une documentation utilisateur.
- [ ] Organiser une phase de tests communautaires.
- [ ] Préparer une version Early Access.
- [ ] Publier la première version commerciale.

<!-- progress-stop -->

---

## 4. Architecture technique cible

L'architecture doit rester modulaire et permettre de développer les fonctionnalités indépendamment.

```text
HarmonyWorld/
│
├── engine/
│   ├── core/
│   ├── platform/
│   ├── render/
│   ├── world/
│   ├── sim/
│   ├── net/
│   ├── script/
│   ├── ui/
│   ├── audio/
│   └── tools/
│
├── game/
│   ├── data/
│   │   ├── blocks/
│   │   ├── items/
│   │   ├── recipes/
│   │   ├── biomes/
│   │   ├── structures/
│   │   ├── entities/
│   │   └── factions/
│   │
│   ├── scripts/
│   │   ├── quests/
│   │   ├── gameplay/
│   │   ├── climate/
│   │   ├── npcs/
│   │   └── gamemodes/
│   │
│   ├── ui/
│   ├── assets/
│   └── localization/
│
├── tools/
│   ├── world-editor/
│   ├── profiler/
│   └── asset-tools/
│
├── tests/
├── docs/
├── third_party/
│
├── CMakeLists.txt
├── CMakePresets.json
├── vcpkg.json
└── ROADMAP.md
```

### Principes architecturaux

1. Le serveur est autoritaire sur l'état du monde.
2. Le mode solo utilise un serveur local intégré.
3. Le contenu du jeu est principalement défini par les données et Lua.
4. Le moteur ne doit pas dépendre du contenu spécifique du jeu.
5. Les simulations coûteuses doivent être exécutées de manière asynchrone ou à fréquence réduite.
6. Les interfaces doivent être modifiables sans recompilation du moteur.
7. Les sauvegardes doivent être versionnées et extensibles.
8. Le code doit rester portable entre Windows et Linux.

---

## 5. Priorités de développement

Toutes les phases ne doivent pas être développées immédiatement.

L'ordre recommandé est le suivant :

| Priorité | Phase | Importance |
|---|---|---|
| P0 | Consolidation du moteur | Critique |
| P0 | Outils internes | Critique |
| P1 | Monde et génération avancée | Élevée |
| P1 | Gameplay fondamental | Élevée |
| P1 | Multijoueur avancé | Élevée |
| P2 | Climat et écosystème | Très élevée |
| P2 | PNJ et colonies | Très élevée |
| P2 | Exploration et aventure | Élevée |
| P3 | Modes de jeu | Normale |
| P3 | Modding | Élevée |
| P3 | Finition et expérience utilisateur | Élevée |
| P4 | Commercialisation | Finale |

La priorité élevée accordée au climat et aux colonies correspond à leur rôle central dans l'identité de HarmonyWorld.

---

## 6. Principes de développement

### 6.1 Développement incrémental

Chaque fonctionnalité doit être développée en petites étapes indépendantes.

Une étape est considérée comme terminée lorsque :
- Elle compile.
- Elle fonctionne.
- Elle ne casse pas les fonctionnalités existantes.
- Elle a été testée.
- Les éventuels problèmes connus sont documentés.

### 6.2 Utilisation de Lua

Lua doit servir à définir :
- Les blocs.
- Les items.
- Les recettes.
- Les quêtes.
- Les comportements configurables.
- Les règles des modes de jeu.
- Les événements.
- Les paramètres de simulation.

Le C++ reste responsable des systèmes fondamentaux et des traitements nécessitant performance et sécurité.

### 6.3 Serveur autoritaire

Le serveur doit être responsable de :
- La modification des blocs.
- La gestion des inventaires.
- Les ressources.
- Les entités.
- Les PNJ.
- La simulation du monde.
- Le climat.
- Les événements.
- La validation des actions.

Le client est responsable du rendu, des interactions locales et de la présentation des données synchronisées.

### 6.4 Sauvegardes

- Sauvegardes versionnées.
- Format extensible.
- Paramètres en JSON.
- Sauvegarde des chunks modifiés.
- Sauvegarde des entités.
- Sauvegarde de la simulation écologique.
- Compatibilité avec les évolutions futures.

### 6.5 Gestion des dépendances

HarmonyWorld doit conserver une maîtrise maximale de sa propriété intellectuelle.

Chaque nouvelle dépendance doit être évaluée avant intégration :
- Licence.
- Conditions commerciales.
- Obligations de redistribution.
- Obligations de publication du code.
- Compatibilité avec une exploitation propriétaire.

Un fichier THIRD_PARTY_LICENSES doit être maintenu à jour.

---

## 7. Fonctionnalités différenciantes à long terme

Ces fonctionnalités ne sont pas prioritaires pour le prototype, mais peuvent contribuer à faire de HarmonyWorld un jeu reconnaissable.

### Monde vivant
- Écosystèmes autonomes.
- Évolution des paysages.
- Migration des animaux.
- Régénération naturelle.
- Conséquences visibles des activités humaines.

### Intelligence du monde
- Esprit du monde ou oracle.
- PNJ capables de commenter les changements environnementaux.
- Factions réagissant à l'évolution des régions.
- Événements dynamiques adaptés à l'histoire du monde.

### Technologies et civilisation
- Énergie hydraulique.
- Énergie éolienne.
- Agriculture avancée.
- Gestion durable des ressources.
- Développement technologique des colonies.

### Créativité et communauté
- Mode photo.
- Partage de constructions.
- Bibliothèque de structures.
- Mods communautaires.
- Scénarios personnalisés.

---

## 8. Objectif final

HarmonyWorld doit devenir un jeu dans lequel le joueur peut :

- Explorer un monde immense et varié.
- Construire librement.
- Survivre et progresser.
- Découvrir des régions, des secrets et des donjons.
- Créer et gérer une colonie.
- Recruter et organiser des PNJ.
- Développer des technologies.
- Combattre des factions hostiles.
- Participer à l'évolution de son environnement.
- Restaurer des écosystèmes dégradés.
- Jouer seul ou avec des amis.
- Personnaliser son expérience grâce aux mods.

**La véritable identité de HarmonyWorld : un monde voxel vivant dans lequel construire une civilisation signifie aussi apprendre à préserver le monde qui la fait vivre.**