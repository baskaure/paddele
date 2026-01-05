#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Générateur de PDF pour le dossier partenaires Padel Côtière 2025/2026
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Image
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
import os

# Couleurs de la charte graphique
COLOR_PRIMARY = HexColor('#1E3A8A')  # Bleu foncé
COLOR_SECONDARY = HexColor('#3B82F6')  # Bleu clair
COLOR_ACCENT = HexColor('#FBBF24')  # Jaune doré
COLOR_DARK = HexColor('#1F2937')  # Gris foncé
COLOR_LIGHT = HexColor('#F9FAFB')  # Gris clair

def create_pdf(filename='Dossier_Partenaires_Padel_Cotiere_2025_2026.pdf'):
    """Crée le PDF du dossier partenaires"""
    
    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        rightMargin=2*cm,
        leftMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )
    
    story = []
    
    # Styles personnalisés
    styles = getSampleStyleSheet()
    
    # Style titre principal
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=32,
        textColor=COLOR_PRIMARY,
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    # Style sous-titre
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Normal'],
        fontSize=18,
        textColor=COLOR_SECONDARY,
        spaceAfter=20,
        alignment=TA_CENTER,
        fontName='Helvetica'
    )
    
    # Style accroche
    tagline_style = ParagraphStyle(
        'CustomTagline',
        parent=styles['Normal'],
        fontSize=14,
        textColor=COLOR_DARK,
        spaceAfter=15,
        alignment=TA_CENTER,
        fontName='Helvetica-Oblique'
    )
    
    # Style section
    section_style = ParagraphStyle(
        'CustomSection',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=COLOR_PRIMARY,
        spaceAfter=20,
        spaceBefore=30,
        alignment=TA_LEFT,
        fontName='Helvetica-Bold'
    )
    
    # Style sous-section
    subsection_style = ParagraphStyle(
        'CustomSubsection',
        parent=styles['Heading2'],
        fontSize=18,
        textColor=COLOR_SECONDARY,
        spaceAfter=15,
        spaceBefore=20,
        alignment=TA_LEFT,
        fontName='Helvetica-Bold'
    )
    
    # Style texte normal
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=11,
        textColor=COLOR_DARK,
        spaceAfter=12,
        alignment=TA_JUSTIFY,
        fontName='Helvetica',
        leading=14
    )
    
    # Style texte important
    highlight_style = ParagraphStyle(
        'CustomHighlight',
        parent=styles['Normal'],
        fontSize=12,
        textColor=COLOR_PRIMARY,
        spaceAfter=10,
        alignment=TA_LEFT,
        fontName='Helvetica-Bold',
        leading=16
    )
    
    # Style liste
    bullet_style = ParagraphStyle(
        'CustomBullet',
        parent=styles['Normal'],
        fontSize=11,
        textColor=COLOR_DARK,
        spaceAfter=8,
        alignment=TA_LEFT,
        fontName='Helvetica',
        leftIndent=20,
        leading=14
    )
    
    # ========== PAGE 1 : COUVERTURE ==========
    story.append(Spacer(1, 4*cm))
    
    # Logo placeholder (sera remplacé par le vrai logo)
    # Pour l'instant, on crée un espace pour le logo
    story.append(Spacer(1, 2*cm))
    
    # Titre principal
    story.append(Paragraph("PADEL CÔTIÈRE", title_style))
    story.append(Spacer(1, 0.5*cm))
    story.append(Paragraph("DOSSIER PARTENAIRES 2025/2026", subtitle_style))
    story.append(Spacer(1, 1.5*cm))
    
    # Sous-titre
    story.append(Paragraph(
        "L'alliance du Tennis et du Padel<br/>au cœur de la Côtière",
        subtitle_style
    ))
    story.append(Spacer(1, 1.5*cm))
    
    # Accroche
    story.append(Paragraph(
        "Un territoire, trois clubs, une ambition commune :<br/>"
        "le sport comme moteur de votre visibilité locale.",
        tagline_style
    ))
    story.append(Spacer(1, 2*cm))
    
    # Lieu
    location_style = ParagraphStyle(
        'Location',
        parent=styles['Normal'],
        fontSize=16,
        textColor=COLOR_ACCENT,
        spaceAfter=0,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    story.append(Paragraph("Neyron • Miribel • Tramoyes", location_style))
    
    story.append(PageBreak())
    
    # ========== PAGE 2 : NOTRE UNION FAIT VOTRE FORCE ==========
    story.append(Paragraph("NOTRE UNION FAIT VOTRE FORCE", section_style))
    story.append(Spacer(1, 0.5*cm))
    
    story.append(Paragraph("Le mot du collectif", subsection_style))
    story.append(Paragraph(
        "Padel Côtière n'est pas qu'un regroupement sportif, c'est une initiative stratégique. "
        "En réunissant les clubs de Neyron, Miribel et Tramoyes, nous créons le premier réseau "
        "<b>\"Raquettes\"</b> du territoire. Pour vous, c'est l'assurance d'une visibilité multipliée "
        "par trois et d'un ancrage profond dans la vie économique locale.",
        normal_style
    ))
    story.append(Spacer(1, 0.5*cm))
    
    story.append(Paragraph("Pourquoi nous rejoindre ?", subsection_style))
    
    # Points clés avec icônes visuelles
    points = [
        ("<b>Rayonnement :</b> Touchez un bassin de vie dynamique entre l'Ain et Lyon."),
        ("<b>Performance :</b> Associez votre marque à l'essor fulgurant du Padel et à la tradition du Tennis."),
        ("<b>Engagement :</b> Soutenez un projet structurant qui favorise la santé, la jeunesse et le lien social."),
        ("<b>Réseau :</b> Intégrez un écosystème d'entreprises locales qui partagent vos valeurs.")
    ]
    
    for point in points:
        story.append(Paragraph(f"• {point}", bullet_style))
    
    story.append(PageBreak())
    
    # ========== PAGE 3 : ZOOM SUR LES CLUBS ==========
    story.append(Paragraph("ZOOM SUR NOS CLUBS", section_style))
    story.append(Spacer(1, 0.5*cm))
    
    # Club 1 : Miribel Tennis Club
    story.append(Paragraph("MIRIBEL TENNIS CLUB", subsection_style))
    story.append(Paragraph(
        "<b>Un pilier historique et dynamique</b><br/><br/>"
        "Fondé en 1984, le Miribel Tennis Club est aujourd'hui l'un des clubs les plus importants "
        "du département de l'Ain. Plus qu'un club, c'est un lieu de vie intergénérationnel.",
        normal_style
    ))
    story.append(Spacer(1, 0.3*cm))
    
    story.append(Paragraph("<b>Le club en chiffres :</b>", highlight_style))
    club1_stats = [
        "270 licenciés passionnés",
        "14 équipes engagées en compétition (7 masculines, 7 féminines)",
        "817 abonnés sur nos réseaux sociaux",
        "320 joueurs accueillis lors de nos tournois annuels (Mars et Septembre)"
    ]
    for stat in club1_stats:
        story.append(Paragraph(f"• {stat}", bullet_style))
    
    story.append(Spacer(1, 0.3*cm))
    story.append(Paragraph("<b>Nos fiertés récentes :</b>", highlight_style))
    club1_fiertes = [
        "Accueil du 3ème tournoi national de paratennis",
        "Installation d'un éclairage LED haute performance en 2025",
        "Une école de tennis et padel labellisée avec des éducateurs diplômés"
    ]
    for fierte in club1_fiertes:
        story.append(Paragraph(f"• {fierte}", bullet_style))
    
    story.append(Spacer(1, 1*cm))
    story.append(Paragraph("─" * 50, normal_style))
    story.append(Spacer(1, 1*cm))
    
    # Club 2 : Place pour un autre club
    story.append(Paragraph("CLUB DE NEYRON", subsection_style))
    story.append(Paragraph(
        "<b>À venir</b><br/><br/>"
        "Les informations détaillées sur le club de Neyron seront ajoutées ici.",
        normal_style
    ))
    story.append(Spacer(1, 0.3*cm))
    story.append(Paragraph("<b>Le club en chiffres :</b>", highlight_style))
    story.append(Paragraph("• Informations à compléter", bullet_style))
    
    story.append(Spacer(1, 1*cm))
    story.append(Paragraph("─" * 50, normal_style))
    story.append(Spacer(1, 1*cm))
    
    # Club 3 : Place pour un autre club
    story.append(Paragraph("CLUB DE TRAMOYES", subsection_style))
    story.append(Paragraph(
        "<b>À venir</b><br/><br/>"
        "Les informations détaillées sur le club de Tramoyes seront ajoutées ici.",
        normal_style
    ))
    story.append(Spacer(1, 0.3*cm))
    story.append(Paragraph("<b>Le club en chiffres :</b>", highlight_style))
    story.append(Paragraph("• Informations à compléter", bullet_style))
    
    story.append(PageBreak())
    
    # ========== PAGE 4 : SOLUTIONS DE VISIBILITÉ ==========
    story.append(Paragraph("VOS SOLUTIONS DE VISIBILITÉ", section_style))
    story.append(Spacer(1, 0.3*cm))
    story.append(Paragraph(
        "Choisissez le pack qui correspond à vos objectifs de croissance.",
        normal_style
    ))
    story.append(Spacer(1, 0.8*cm))
    
    # Pack Essentiel
    pack_style = ParagraphStyle(
        'PackTitle',
        parent=styles['Heading2'],
        fontSize=20,
        textColor=COLOR_PRIMARY,
        spaceAfter=10,
        spaceBefore=15,
        alignment=TA_LEFT,
        fontName='Helvetica-Bold',
        backColor=COLOR_LIGHT,
        borderPadding=10
    )
    
    price_style = ParagraphStyle(
        'Price',
        parent=styles['Normal'],
        fontSize=16,
        textColor=COLOR_ACCENT,
        spaceAfter=10,
        alignment=TA_LEFT,
        fontName='Helvetica-Bold'
    )
    
    story.append(Paragraph("PACK ESSENTIEL", pack_style))
    story.append(Paragraph("1 400 € / an", price_style))
    story.append(Paragraph("<b>L'entrée dans le réseau</b>", highlight_style))
    pack1_items = [
        "Votre logo au Club House et sur nos supports événementiels (barnum)",
        "Présence sur notre site web et 2 publications dédiées sur nos réseaux sociaux",
        "Visibilité garantie lors de tous nos tournois annuels"
    ]
    for item in pack1_items:
        story.append(Paragraph(f"• {item}", bullet_style))
    
    story.append(Spacer(1, 0.5*cm))
    
    # Pack Performance
    story.append(Paragraph("PACK PERFORMANCE", pack_style))
    story.append(Paragraph("3 200 € / an", price_style))
    story.append(Paragraph("<b>Une présence terrain immanquable</b>", highlight_style))
    pack2_items = [
        "<b>Incontournable :</b> Votre logo directement sur les filets ou les vitres des terrains",
        "<b>Digital :</b> 4 publications réseaux sociaux + 1 portrait/interview de votre entreprise",
        "<b>Relationnel :</b> Présence dans nos newsletters et invitations VIP aux finales"
    ]
    for item in pack2_items:
        story.append(Paragraph(f"• {item}", bullet_style))
    
    story.append(Spacer(1, 0.5*cm))
    
    # Pack Élite
    story.append(Paragraph("PACK ÉLITE", pack_style))
    story.append(Paragraph("6 000 € / an", price_style))
    story.append(Paragraph("<b>Devenez un partenaire majeur</b>", highlight_style))
    pack3_items = [
        "<b>Sur les joueurs :</b> Votre logo sur les maillots officiels des équipes de compétition",
        "<b>Naming :</b> Nommez un terrain à votre nom (visible sur l'app TenUp lors des réservations)",
        "<b>Impact :</b> Stand dédié lors des événements et accès privilégié au réseau Padel Côtière"
    ]
    for item in pack3_items:
        story.append(Paragraph(f"• {item}", bullet_style))
    
    story.append(Spacer(1, 0.5*cm))
    
    # Pack Naming Exclusif
    story.append(Paragraph("PACK NAMING EXCLUSIF", pack_style))
    story.append(Paragraph("À partir de 8 500 €", price_style))
    story.append(Paragraph("<b>L'influence maximale</b>", highlight_style))
    pack4_items = [
        "Devenez le partenaire titre d'un tournoi majeur (Ex: \"Le Tournoi [Votre Marque]\")",
        "Engagement sur 3 ans avec 20% de remise incluse",
        "Priorité absolue sur tous les supports de communication et presse locale"
    ]
    for item in pack4_items:
        story.append(Paragraph(f"• {item}", bullet_style))
    
    story.append(PageBreak())
    
    # ========== PAGE 5 : MÉCÉNAT & RSE ==========
    story.append(Paragraph("MÉCÉNAT & ENGAGEMENT RSE", section_style))
    story.append(Spacer(1, 0.5*cm))
    story.append(Paragraph(
        "Soutenez avec sens, bénéficiez avec intelligence.",
        highlight_style
    ))
    story.append(Spacer(1, 0.3*cm))
    story.append(Paragraph(
        "Vous souhaitez soutenir nos projets sans contrepartie commerciale directe ? "
        "Le mécénat est la solution idéale pour votre politique RSE.",
        normal_style
    ))
    story.append(Spacer(1, 0.5*cm))
    
    story.append(Paragraph("Les avantages fiscaux :", subsection_style))
    story.append(Paragraph(
        "Bénéficiez d'une réduction d'impôt de <b>60 %</b> du montant de votre don "
        "(dans la limite de 0,5 % de votre CA ou 20 000 €). Une convention de mécénat "
        "et un reçu fiscal vous seront fournis.",
        normal_style
    ))
    story.append(Spacer(1, 0.5*cm))
    
    story.append(Paragraph("Vos dons financent des projets à fort impact :", subsection_style))
    impact_projects = [
        ("<b>Inclusion :</b> Développement du paratennis et sport-santé"),
        ("<b>Jeunesse :</b> Équipements pédagogiques pour l'école de Padel"),
        ("<b>Écologie :</b> Transition vers l'éclairage LED et gestion éco-responsable des sites")
    ]
    for project in impact_projects:
        story.append(Paragraph(f"• {project}", bullet_style))
    
    story.append(Spacer(1, 2*cm))
    
    # Contact
    contact_style = ParagraphStyle(
        'Contact',
        parent=styles['Normal'],
        fontSize=12,
        textColor=COLOR_PRIMARY,
        spaceAfter=5,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    story.append(Paragraph("─" * 50, normal_style))
    story.append(Spacer(1, 0.5*cm))
    story.append(Paragraph("NOUS CONTACTER", contact_style))
    story.append(Paragraph("Padel Côtière", normal_style))
    story.append(Paragraph("Neyron • Miribel • Tramoyes", normal_style))
    story.append(Spacer(1, 0.3*cm))
    story.append(Paragraph("Contact à compléter", normal_style))
    
    # Génération du PDF
    doc.build(story)
    print(f"PDF généré avec succès : {filename}")

if __name__ == "__main__":
    create_pdf()

