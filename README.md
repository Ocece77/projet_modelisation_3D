# Modélisation 3D · Lancer de rayons en Python

> Brouillon de travail généré avec ChatGPT à partir de la branche `main`. Le sujet limite l’usage de l’IA aux erreurs, à la syntaxe Python et à la bibliothèque standard. L’équipe doit rédiger elle-même la documentation à rendre.

Le programme construit une image de 600 × 600 pixels à partir de trois sphères représentant la Terre, Mars et Vénus. Pour chaque pixel, la caméra lance un rayon. La première surface rencontrée détermine la couleur visible. Lorsqu’aucune sphère n’est touchée, le pixel reste noir.

## Lancer le prototype

Depuis la racine du dépôt, avec Python 3.10 ou plus récent et sa bibliothèque standard uniquement, exécuter

```bash
python3 raytracer/raytracer.py
```

Le programme crée ou remplace `sortie.ppm` dans le dossier courant. La caméra, les sphères et les lumières sont définies dans [raytracer/raytracer.py](raytracer/raytracer.py). Les fichiers `main.py` et `scene.txt` sont encore vides.

**Résultat du test.** Le programme termine et écrit les 360 000 triplets RVB attendus. Les pixels éclairés contiennent toutefois des décimales. Le format PPM texte (P3) attend ici des entiers entre 0 et 255. L’affichage peut donc échouer.

## Comment un pixel prend sa couleur

| Étape | Fonction | Rôle |
| --- | --- | --- |
| 1 | [`render_image()`](raytracer/raytracer.py#L317) | Parcourt les lignes et les colonnes, recentre les coordonnées et écrit chaque couleur dans le fichier. |
| 2 | [`canvas_to_viewport(x, y)`](raytracer/raytracer.py#L162) | Convertit les coordonnées centrées du pixel en un point de la fenêtre virtuelle. Comme la caméra est à l’origine, ces coordonnées donnent aussi la direction du rayon. |
| 3 | [`trace_ray(origine, direction, tmin, tmax)`](raytracer/raytracer.py#L233) | Compare les intersections des sphères, garde la plus proche dans l’intervalle autorisé et renvoie la couleur éclairée ou celle du fond. |
| 4 | [`intersect_ray_sphere(origine, direction, sphere)`](raytracer/raytracer.py#L207) | Examine une seule sphère. Renvoie deux valeurs de t sur la droite du rayon, ou deux infinis si elle manque la sphère. |
| 5 | [`compute_lighting(point_intersection, vecteur_normal)`](raytracer/raytracer.py#L286) | Additionne la lumière ambiante et l’éclairage diffus des sources ponctuelle et directionnelle. Renvoie une intensité utilisée par `trace_ray`. |

### Exemple vérifié au centre de l’image

À la colonne 300 et à la ligne 300, le rayon part droit devant la caméra et touche la Terre. Le point **P** indique où le rayon entre dans la sphère. La normale **N** est une flèche perpendiculaire à la surface, orientée vers l’extérieur. Elle indique si cette petite zone fait face à la lumière.

La Terre a pour couleur de base `(30, 144, 255)`. Au centre, le prototype produit environ `(19.17, 92.01, 162.94)`. Après arrondi, le triplet PPM attendu est `19 92 163`. Cet exemple permet de contrôler l’export après correction.

### Outils mathématiques

- `produit_scalaire(a, b)` mesure l’alignement de deux vecteurs en tenant compte de leurs longueurs.
- `norme_vecteur(vecteur)` donne la longueur du vecteur. Elle sert notamment à ramener la normale à une longueur de 1.
- `calcul_discriminant(a, b, c)` renvoie `None` si la droite manque la sphère. Une valeur nulle correspond à un contact tangent.
- `calcul_solution(a, b, discriminant)` renvoie les deux paramètres d’intersection. Ils sont égaux en cas de tangence.

### Objets du programme

| Classe | Données et usage |
| --- | --- |
| `Point3D` | Trois coordonnées utilisées pour les positions et les vecteurs. |
| `Sphere` | Centre, rayon et couleur RVB. |
| `Lumiere` | Type et intensité, avec une position ou une direction selon la source. |
| `Position2D` | Deux coordonnées dans le plan. La boucle de rendu actuelle utilise directement les variables x et y. |

## Travail restant et répartition proposée

| Responsable | Prochaines tâches | Vérification |
| --- | --- | --- |
| Océane | Corriger l’export PPM, vérifier le centrage, compléter le spéculaire et préparer le système solaire. | Ouvrir le PPM et contrôler les couleurs. Tester une image rectangulaire pour repérer l’inversion largeur/hauteur dans le centrage. |
| Sofiane | Ajouter les ombres et les réflexions avec une profondeur maximale. Préparer le studio de billes. | Comparer les rendus avec et sans obstacle, puis avec et sans reflet. |
| Djénéba | Charger une scène depuis un fichier, gérer les arguments et les erreurs, préparer la scène de référence et documenter le format. | Changer de scène sans modifier le Python et tester un fichier invalide. |

## Critères de validation

La commande finale demandée est encore à intégrer.

```bash
python raytracer.py scene.txt sortie.ppm
```

- [ ] Décrire le format de scène avec un exemple complet, les champs obligatoires et les valeurs acceptées.
- [ ] Reproduire la scène finale du chapitre 4 en 600 × 600 en moins d’une minute.
- [ ] Vérifier les ombres, les reflets et le spéculaire sur les trois scènes. Joindre chaque scène et son image.
- [ ] Vérifier que le dépôt est privé, partagé avec `copyme`, et que les contributions de chacun sont identifiables.
- [ ] Actualiser la répartition selon le travail effectué et ajouter le lien vers la vidéo de démonstration de 5 minutes maximum.

## Journal d’usage de l’IA

À compléter à partir des échanges réels. Cette ébauche de documentation a été produite par ChatGPT et n’a pas été intégrée au dépôt. Pour chaque usage, conserver la question, la réponse exacte, l’outil et le fichier ou la fonction concernés. Vérifier les usages autorisés avec l’enseignant avant remise.

## Référence

Gabriel Gambetta, [Computer Graphics from Scratch](https://gabrielgambetta.com/computer-graphics-from-scratch/), partie I, chapitres 2 à 4.
