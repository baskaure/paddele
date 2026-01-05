# Dossier Partenaires Padel Côtière 2025/2026

## 📄 Fichiers disponibles

- **dossier_partenaires.html** : Version HTML du dossier (à convertir en PDF)
- **generate_sponsor_pdf.py** : Script Python pour générer directement le PDF (nécessite Python et reportlab)

## 🖨️ Comment convertir en PDF

### Méthode 1 : Via votre navigateur (Recommandé)

1. Ouvrez le fichier `dossier_partenaires.html` dans votre navigateur (Chrome, Edge, Firefox)
2. Cliquez sur le bouton **"📄 Exporter en PDF"** en haut à droite
3. Ou utilisez `Ctrl+P` (Windows) / `Cmd+P` (Mac)
4. Dans les paramètres d'impression :
   - Destination : **Enregistrer au format PDF**
   - Format : **A4**
   - Marges : **Par défaut**
   - Options : Cochez **Graphiques d'arrière-plan**
5. Cliquez sur **Enregistrer**

### Méthode 2 : Via Python (si installé)

```bash
python -m pip install reportlab
python generate_sponsor_pdf.py
```

Le PDF sera généré sous le nom : `Dossier_Partenaires_Padel_Cotiere_2025_2026.pdf`

## 🎨 Personnalisation

### Ajouter les images

Le document contient des placeholders SVG pour les images. Remplacez-les par vos vraies images :

1. **Page 2 - Image illustrative** (ligne ~542) : Image du joueur en action
2. **Page 3 - Club Miribel** (ligne ~558) : Image du terrain/club
3. **Page 3 - Club Neyron** (ligne ~594) : Image du club
4. **Page 3 - Club Tramoyes** (ligne ~614) : Image du club

**Méthode simple** : Placez vos images dans le même dossier et remplacez :
```html
<img src="data:image/svg+xml,..." alt="..." class="...">
```
par :
```html
<img src="votre-image.jpg" alt="..." class="...">
```

**Pour un PDF autonome** : Convertissez vos images en Base64 et utilisez `data:image/jpeg;base64,...`

### Ajouter le logo

Remplacez le placeholder du logo (ligne ~505) par votre image :

```html
<img src="votre-logo.png" alt="Logo Padel Côtière" class="logo-placeholder" style="border: none; background: transparent; width: 140px; height: 140px; object-fit: contain;">
```

### Modifier les couleurs

Les couleurs sont définies dans la section `<style>` :
- Bleu foncé (principal) : `#0f172a`, `#1e3a8a`
- Bleu clair (secondaire) : `#3b82f6`
- Jaune doré (accent) : `#fbbf24`, `#f59e0b`

## 📝 Notes

- La page 3 contient des espaces réservés pour les clubs de Neyron et Tramoyes
- Les informations de contact sont à compléter en bas de la page 5
- Le document est optimisé pour l'impression en format A4

