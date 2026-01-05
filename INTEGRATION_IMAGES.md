# Guide d'intégration des images

## Images à intégrer

Vous avez 3 images à intégrer dans le document :

### 1. Image pour la page 2 (Section "Notre union fait votre force")
- **Fichier** : Image du joueur en action (vue de dessus)
- **Emplacement** : Ligne ~280 dans `dossier_partenaires.html`
- **Remplacement** : Remplacer le placeholder SVG par votre image

### 2. Image pour le club de Miribel (Page 3)
- **Fichier** : Image du terrain/joueur
- **Emplacement** : Ligne ~310 dans `dossier_partenaires.html`
- **Remplacement** : Remplacer le placeholder SVG par votre image

### 3. Images pour les clubs de Neyron et Tramoyes (Page 3)
- **Fichier** : Images des clubs respectifs
- **Emplacement** : Lignes ~340 et ~360 dans `dossier_partenaires.html`

## Comment intégrer les images

### Option 1 : Images locales
1. Placez vos images dans le même dossier que `dossier_partenaires.html`
2. Remplacez les placeholders par :
```html
<img src="nom-de-votre-image.jpg" alt="Description" class="section-image">
```

### Option 2 : Base64 (pour PDF autonome)
1. Convertissez vos images en Base64 (utilisez un outil en ligne)
2. Remplacez les placeholders par :
```html
<img src="data:image/jpeg;base64,VOTRE_CODE_BASE64" alt="Description" class="section-image">
```

## Emplacements exacts dans le code

### Page 2 - Image illustrative
Cherchez cette ligne et remplacez :
```html
<img src="data:image/svg+xml,..." alt="Joueur en action" class="section-image">
```

### Page 3 - Club Miribel
Cherchez cette ligne et remplacez :
```html
<img src="data:image/svg+xml,..." alt="Miribel Tennis Club" class="club-image">
```

### Page 3 - Clubs Neyron et Tramoyes
Même principe pour les deux autres clubs.

## Recommandations

- **Format** : JPG ou PNG
- **Résolution** : Minimum 800px de largeur pour une bonne qualité
- **Poids** : Optimisez les images (max 500KB chacune) pour un chargement rapide
- **Aspect ratio** : 
  - Images de section : 4:5 ou 3:4
  - Images de clubs : 16:9 ou 2:1

