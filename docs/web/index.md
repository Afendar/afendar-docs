---
hide:
  - toc
  - navigation
---

<div class="afendar-portal" markdown>

<div class="portal-section-header" markdown>
## Briques <span class="text-cyan">applicatives</span>
</div>

<div class="portal-grid portal-grid--2col" markdown>

<div class="portal-card portal-card--api" markdown>
<span class="portal-card__badge"><i class="fa-solid fa-plug"></i> BACKEND</span>

### API

API backend principale fournissant les endpoints REST et la logique métier.

- Authentification & gestion des utilisateurs
- Communications MySQL et Redis
- Endpoints REST documentés (Swagger)

[Voir la doc API →](api/index.md){ .portal-btn }
</div>

<div class="portal-card portal-card--admin" markdown>
<span class="portal-card__badge"><i class="fa-solid fa-desktop"></i> BACK-OFFICE</span>

### Administration

Interface interne dédiée à la gestion des données et de la configuration.

- Gestion des comptes et permissions
- Administration des données métiers
- Outils de configuration internes

[Voir la doc Admin →](admin/index.md){ .portal-btn }
</div>

<div class="portal-card portal-card--front" markdown>
<span class="portal-card__badge"><i class="fa-solid fa-window-maximize"></i> CLIENT WEB</span>

### Front

Portail public et interface utilisateur de la plateforme Afendar Games.

- Expérience joueur & pages communautaires
- Consommation de l'API Afendar
- Architecture des composants UI

[Voir la doc Front →](front/index.md){ .portal-btn }
</div>

<div class="portal-card portal-card--bugs" markdown>
<span class="portal-card__badge"><i class="fa-solid fa-bug"></i> TRACKING</span>

### Bugs

Application centrale de suivi des anomalies et remontées techniques.

- Centralisation et qualification des tickets
- Logs, états et informations de debug
- Suivi des correctifs et versions

[Voir la doc Bugs →](bugs/index.md){ .portal-btn }
</div>

</div>

<div class="portal-section-header" markdown>
## Projet & <span class="text-cyan">gouvernance</span>
</div>

<div class="portal-grid" markdown>

<div class="portal-card" markdown>
<span class="portal-card__badge"><i class="fa-solid fa-download"></i> DÉMARRAGE</span>

### Installation

Mise en place de l'environnement de développement local et déploiement de la stack web.

- Prérequis, dépendances et services (MySQL, Redis)
- Initialisation des dépôts et bases de données
- Lancement en local et environnement de production

[Guide d'installation →](install.md){ .portal-btn }
</div>

<div class="portal-card" markdown>
<span class="portal-card__badge"><i class="fa-solid fa-sliders"></i> PARAMÉTRAGE</span>

### Configuration

Variables d'environnement, secrets et configuration globale partagée entre les services.

- Fichiers `.env` et clés d'authentification
- Connexions inter-services (API, Front, Admin, Bugs)
- Paramètres réseau, CORS et sécurité

[Voir la configuration →](configuration.md){ .portal-btn }
</div>

<div class="portal-card" markdown>
<span class="portal-card__badge"><i class="fa-solid fa-map"></i> ÉVOLUTIONS</span>

### Roadmap

Feuille de route technique et fonctionnelle de l'écosystème web Afendar.

- Prochaines fonctionnalités de la plateforme
- Chantiers d'architecture et optimisations
- Suivi des jalons et priorités

[Consulter la roadmap →](roadmap.md){ .portal-btn }
</div>

</div>

</div>
