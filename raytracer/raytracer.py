"""Générer une image PPM de sphères à couleur uniforme.

Exécuter ce fichier avec Python 3.10 ou plus récent. La scène de test
et la caméra sont définies dans ce module.
"""

import math

largeur_canvas = 600
hauteur_canvas = 600
largeur_viewport = 1
hauteur_viewport = 1
distance_viewport = 1
fond = (0, 0, 0)


class Point3D:
    """Stocker trois coordonnées utilisées comme point ou vecteur."""

    def __init__(self, x, y, z):
        """Initialiser les coordonnées cartésiennes x, y et z."""
        self.x = x
        self.y = y
        self.z = z

    def __str__(self):
        """Afficher les trois coordonnées entre parenthèses."""
        return f"({self.x}, {self.y}, {self.z})"

    def __sub__(self, other):
        """Renvoyer la différence des coordonnées dans un nouveau Point3D."""
        if not isinstance(other, Point3D):
            return NotImplemented
        return Point3D(
            self.x - other.x,
            self.y - other.y,
            self.z - other.z,
        )

    def __add__(self, other):
        """Renvoyer la somme des coordonnées dans un nouveau Point3D."""
        if not isinstance(other, Point3D):
            return NotImplemented
        return Point3D(
            self.x + other.x,
            self.y + other.y,
            self.z + other.z,
        )

    def __mul__(self, other):
        """Multiplier chaque coordonnée par un scalaire."""
        if not isinstance(other, (int, float)):
            return NotImplemented
        return Point3D(
            self.x * other,
            self.y * other,
            self.z * other,
        )

    def __rmul__(self, other):
        """Permettre la multiplication d'un scalaire par un Point3D."""
        return self.__mul__(other)

    def __truediv__(self, other):
        """Diviser chaque coordonnée par un scalaire non nul."""
        if not isinstance(other, (int, float)):
            return NotImplemented
        return Point3D(
            self.x / other,
            self.y / other,
            self.z / other,
        )

    def __neg__(self):
        """Renvoyer le vecteur opposé en inversant chaque coordonnée."""
        return Point3D(
            self.x * (-1),
            self.y * (-1),
            self.z * (-1),
        )


class Position2D:
    """Représenter une position dans le plan."""

    def __init__(self, x, y):
        """Initialiser l’abscisse et l’ordonnée."""
        self.x = x
        self.y = y

    def __str__(self):
        """Afficher les deux coordonnées entre parenthèses."""
        return f"({self.x}, {self.y})"

    def __add__(self, other):
        """Additionner les coordonnées de deux positions."""
        if not isinstance(other, Position2D):
            return NotImplemented
        return Position2D(
            self.x + other.x,
            self.y + other.y,
        )

    def __sub__(self, other):
        """Soustraire les coordonnées de l’autre position."""
        if not isinstance(other, Position2D):
            return NotImplemented
        return Position2D(
            self.x - other.x,
            self.y - other.y,
        )

    def __mul__(self, other):
        """Multiplier chaque coordonnée par un entier ou un flottant."""
        if not isinstance(other, (int, float)):
            return NotImplemented
        return Position2D(
            self.x * other,
            self.y * other,
        )

    def __rmul__(self, other):
        """Accepter aussi le scalaire à gauche du signe de multiplication."""
        return self.__mul__(other)


class Sphere:
    """Décrire une sphère par son centre, son rayon et sa couleur."""

    def __init__(self, centre, rayon, couleur):
        """Associer un centre 3D, un rayon et un triplet RGB à la sphère."""
        self.centre = centre
        self.rayon = rayon
        self.couleur = couleur

    def __str__(self):
        """Afficher les propriétés de la sphère sur trois lignes."""
        return (
            f"centre : {self.centre}\n"
            f"rayon : {self.rayon}\n"
            f"couleur: {self.couleur}"
        )


class Lumiere:
    def __init__(self, type_lumiere, intensite,direction=None, position=None):
        self.type_lumiere = type_lumiere
        self.direction = direction
        self.intensite = intensite
        self.position = position

    def __str__(self):
        """Afficher les propriétés de la lumière sur quatre lignes."""
        return (
            f"type lumiere : {self.type_lumiere}\n"
            f"direction : {self.direction}\n"
            f"intensite: {self.intensite}\n"
            f"position: {self.position}\n"
        )


def canvas_to_viewport(x, y):
    """Convertir des coordonnées centrées en un point du viewport.

    Args:
        x: Abscisse en pixels par rapport au centre du canvas.
        y: Ordonnée en pixels par rapport au centre du canvas.

    Returns:
        Un Point3D situé sur le plan de la fenêtre virtuelle.
    """
    vx = x * (largeur_viewport / largeur_canvas)
    vy = y * (hauteur_viewport / hauteur_canvas)
    vz = distance_viewport

    return Point3D(vx, vy, vz)


def norme_vecteur(vecteur: Point3D) -> float:
    """Renvoyer la longueur euclidienne du vecteur en trois dimensions."""
    return math.sqrt(vecteur.x**2 + vecteur.y**2 + vecteur.z**2)


def produit_scalaire(a: Point3D, b: Point3D) -> float:
    """Renvoyer le produit scalaire des deux vecteurs a et b."""
    return a.x * b.x + a.y * b.y + a.z * b.z


def calcul_discriminant(a: int, b: int, c: int) -> float | None:
    """Renvoyer le discriminant de at² + bt + c, ou None s’il est négatif."""
    discriminant = (b * b) - (4 * a * c)
    if discriminant < 0:
        return None
    return discriminant


def calcul_solution(a: int, b: int, discriminant: int):
    """Renvoyer les deux racines réelles, égales en cas de racine double.

    Le coefficient a doit être non nul et le discriminant positif ou nul.
    """
    t1 = (-b + math.sqrt(discriminant)) / (2 * a)
    t2 = (-b - math.sqrt(discriminant)) / (2 * a)
    return t1, t2


def intersect_ray_sphere(
    origine: Point3D, direction: Point3D, sphere: Sphere
) -> tuple:
    """Chercher les intersections entre la droite du rayon et une sphère.

    Args:
        origine: Point de départ du rayon.
        direction: Vecteur directeur non nul.
        sphere: Sphère à examiner.

    Returns:
        Deux paramètres t, éventuellement négatifs ou égaux. En l’absence
        d’intersection, les deux valeurs valent l’infini positif.
    """
    r = sphere.rayon
    vecteur_os = origine - sphere.centre

    a = produit_scalaire(direction, direction)
    b = 2 * produit_scalaire(vecteur_os, direction)
    c = produit_scalaire(vecteur_os, vecteur_os) - (r * r)
    discriminant = calcul_discriminant(a, b, c)
    if discriminant is None:
        return float("inf"), float("inf")
    return calcul_solution(a, b, discriminant)


def trace_ray(
    origine: Point3D, direction: Point3D, tmin: int, tmax: int
) -> tuple:
    """Renvoyer la couleur de la première sphère visible sur le rayon.

    Args:
        origine: Point de départ du rayon.
        direction: Vecteur directeur non nul.
        tmin: Borne inférieure incluse du paramètre t.
        tmax: Borne supérieure incluse du paramètre t.

    Returns:
        Le triplet RGB de la sphère la plus proche dans cet intervalle,
        ou celui du fond si aucune sphère ne convient.
    """
    closest_t = float("inf")
    closest_sphere = None
    for sphere in scene:
        t1, t2 = intersect_ray_sphere(origine, direction, sphere)
        if t1 >= tmin and t1 <= tmax and t1 < closest_t:
            closest_t = t1
            closest_sphere = sphere
        if t2 >= tmin and t2 <= tmax and t2 < closest_t:
            closest_t = t2
            closest_sphere = sphere

    if closest_sphere is None:
        return fond
    point_intersection = origine + closest_t * direction # P = O +tD  -> il s'agit du point d'intersection
    normal_a_la_surface = point_intersection - closest_sphere.centre # Calcule de la normal
    normal_a_la_surface = normal_a_la_surface / norme_vecteur(normal_a_la_surface)
    r,g,b =  closest_sphere.couleur
    
    
    valeur_lumiere = compute_lighting(point_intersection , normal_a_la_surface)
    return (r*valeur_lumiere,
            g*valeur_lumiere,
            b*valeur_lumiere)

terre = Sphere(Point3D(0, 0, 3), 0.6, (30, 144, 255))
mars = Sphere(Point3D(-1, 0, 5), 0.6, (255, 10, 0))
venus = Sphere(Point3D(1, 0, 2), 0.6, 	(255, 200, 0))

scene = [terre, mars, venus]
camera = Point3D(0, 0, 0)

lumiere_ambiante = Lumiere("ambiante", 0.2, None, None)
lumiere_point = Lumiere("point", 0.6,None, Point3D(2, 1, 0))
lumiere_directional = Lumiere("directional", 0.2,  Point3D(1, 4, 4), None)
lumieres = [lumiere_ambiante, lumiere_directional, lumiere_point]



def compute_lighting(point_intersection, vecteur_normal):
    """
    Calcule l'intensité lumineuse reçue en un point de la surface.

    Parcourt les sources lumineuses de la scène et additionne les
    contributions de la lumière ambiante et de la réflexion diffuse
    provenant des sources ponctuelles et directionnelles.

    Args:
        point_intersection (Point3D): Point de la surface à éclairer.
        vecteur_normal (Point3D): Vecteur normal à la surface.

    Returns:
        float: Intensité lumineuse totale au point étudié.
    """
    i = 0.0
    for lumiere in lumieres :
        if lumiere.type_lumiere == 'ambiante' :
           i += lumiere.intensite
        else:
            if lumiere.type_lumiere == 'point':
               L = lumiere.position - point_intersection
            else:
               L = lumiere.direction
        
            n_dot_l = produit_scalaire(vecteur_normal, L)
            if n_dot_l > 0:
               i += lumiere.intensite * n_dot_l/(norme_vecteur(vecteur_normal) * norme_vecteur(L))
    return i


def render_image() -> None:
    """Écrire le rendu dans sortie.ppm au format texte PPM (P3).

    Pour chaque pixel, convertir les coordonnées vers le viewport,
    tracer un rayon et écrire les composantes rouge, verte et bleue.
    Le fichier est créé ou remplacé dans le répertoire courant.
    """
    with open("sortie.ppm", "w") as file:
        file.write(f"P3\n{largeur_canvas} {hauteur_canvas}\n255\n")

        for i in range(hauteur_canvas):
            for j in range(largeur_canvas):
                x = j - (hauteur_canvas / 2)
                y = (largeur_canvas / 2) - i
                
                distance = canvas_to_viewport(x, y)
                couleur_sphere = trace_ray(camera, distance, 1, float("inf"))
                                
                r, g, b = couleur_sphere
                file.write(f"{r} {g} {b} ")


if __name__ == "__main__":
    render_image()
