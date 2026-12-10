#!/usr/bin/env python3
"""Arangkada AI — Figma-Style UI/UX Wireframe PDF Generator"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm, cm
from reportlab.lib.colors import HexColor, Color, white, black
from reportlab.pdfgen import canvas
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
import math
import os

# ── Theme Colors ──
MIDNIGHT = HexColor('#0D0D0D')
ASPHALT = HexColor('#141414')
GUTTER = HexColor('#1A1A1A')
SIDEWALK = HexColor('#242424')
CONCRETE = HexColor('#2E2E2E')
NEON_MINT = HexColor('#00FF94')
CYBER_CYAN = HexColor('#00E5FF')
ELECTRIC_AMBER = HexColor('#FFB300')
HAZARD_RED = HexColor('#FF3D3D')
SIGNAL_WHITE = HexColor('#F5F5F5')
TEXT_PRIMARY = HexColor('#F5F5F5')
TEXT_SECONDARY = HexColor('#AAAAAA')
TEXT_MUTED = HexColor('#666666')
TEXT_DISABLED = HexColor('#444444')

# Light theme equivalents
LIGHT_BG = HexColor('#FAFAFA')
LIGHT_CARD = HexColor('#FFFFFF')
LIGHT_BORDER = HexColor('#E0E0E0')
LIGHT_TEXT = HexColor('#1A1A1A')
LIGHT_TEXT2 = HexColor('#666666')

# PDF page
W, H = A4
MARGIN = 20 * mm

OUT = os.path.expanduser("~/Desktop/tutorial claude/Arangkada_AI_Wireframe.pdf")

c = canvas.Canvas(OUT, pagesize=A4)
c.setTitle("Arangkada AI — UI/UX Wireframe")
c.setAuthor("James Earl Medrano")
c.setSubject("Mobile App UI/UX Design System & Wireframes")


def hex_to_rgb_tuple(hex_str):
    h = hex_str.lstrip('#')
    return tuple(int(h[i:i+2], 16)/255 for i in (0, 2, 4))


# ── Drawing Helpers ──
def draw_rounded_rect(x, y, w, h, r=4*mm, fill=None, stroke=None, stroke_width=0.5):
    c.saveState()
    if fill:
        c.setFillColor(fill)
    if stroke:
        c.setStrokeColor(stroke)
        c.setLineWidth(stroke_width)
    p = c.beginPath()
    p.moveTo(x + r, y)
    p.lineTo(x + w - r, y)
    p.arcTo(x + w - r, y, x + w, y + r, r)
    p.lineTo(x + w, y + h - r)
    p.arcTo(x + w, y + h - r, x + w - r, y + h, r)
    p.lineTo(x + r, y + h)
    p.arcTo(x + r, y + h, x, y + h - r, r)
    p.lineTo(x, y + r)
    p.arcTo(x, y + r, x + r, y, r)
    p.close()
    if fill and stroke:
        c.drawPath(p, fill=1, stroke=1)
    elif fill:
        c.drawPath(p, fill=1, stroke=0)
    elif stroke:
        c.drawPath(p, fill=0, stroke=1)
    c.restoreState()


def draw_circle(cx, cy, r, fill=None, stroke=None, stroke_width=0.5):
    c.saveState()
    if fill:
        c.setFillColor(fill)
    if stroke:
        c.setStrokeColor(stroke)
        c.setLineWidth(stroke_width)
    if fill and stroke:
        c.circle(cx, cy, r, fill=1, stroke=1)
    elif fill:
        c.circle(cx, cy, r, fill=1, stroke=0)
    elif stroke:
        c.circle(cx, cy, r, fill=0, stroke=1)
    c.restoreState()


def draw_text(text, x, y, size=10, color=LIGHT_TEXT, font="Helvetica", align="left"):
    c.saveState()
    c.setFont(font, size)
    c.setFillColor(color)
    if align == "center":
        c.drawCentredString(x, y, text)
    elif align == "right":
        c.drawRightString(x, y, text)
    else:
        c.drawString(x, y, text)
    c.restoreState()


def draw_phone_frame(x, y, w=65*mm, h=130*mm, label="", dark=True):
    """Draw an iPhone-style phone frame"""
    bg = MIDNIGHT if dark else LIGHT_BG
    border = SIDEWALK if dark else LIGHT_BORDER

    # Phone outer shell
    draw_rounded_rect(x, y, w, h, r=6*mm, fill=HexColor('#1A1A1A'), stroke=HexColor('#333333'), stroke_width=1.5)

    # Screen area (inset)
    sx, sy = x + 2*mm, y + 2*mm
    sw, sh = w - 4*mm, h - 4*mm
    draw_rounded_rect(sx, sy, sw, sh, r=5*mm, fill=bg)

    # Status bar area
    status_y = y + h - 8*mm
    c.saveState()
    c.setFillColor(TEXT_MUTED if dark else LIGHT_TEXT2)
    c.setFont("Helvetica", 4.5)
    c.drawString(sx + 4*mm, status_y, "9:41")
    c.drawRightString(sx + sw - 4*mm, status_y, "100%")
    c.restoreState()

    # Notch/Dynamic Island
    notch_w = 16*mm
    notch_h = 3*mm
    notch_x = x + (w - notch_w) / 2
    notch_y = y + h - 6*mm
    draw_rounded_rect(notch_x, notch_y, notch_w, notch_h, r=1.5*mm, fill=HexColor('#000000'))

    # Label below phone
    if label:
        draw_text(label, x + w/2, y - 5*mm, size=7, color=LIGHT_TEXT2, font="Helvetica-Bold", align="center")

    return sx, sy, sw, sh


def draw_page_header(title, subtitle="", page_num=1):
    # Top bar
    c.saveState()
    c.setFillColor(MIDNIGHT)
    c.rect(0, H - 18*mm, W, 18*mm, fill=1, stroke=0)

    # App name
    c.setFont("Helvetica-Bold", 9)
    c.setFillColor(NEON_MINT)
    c.drawString(MARGIN, H - 10*mm, "ARANGKADA AI")

    c.setFont("Helvetica", 7)
    c.setFillColor(TEXT_MUTED)
    c.drawString(MARGIN, H - 14*mm, "UI/UX Design System v0.05")

    # Page title right
    c.setFont("Helvetica-Bold", 9)
    c.setFillColor(SIGNAL_WHITE)
    c.drawRightString(W - MARGIN, H - 10*mm, title)

    if subtitle:
        c.setFont("Helvetica", 7)
        c.setFillColor(TEXT_MUTED)
        c.drawRightString(W - MARGIN, H - 14*mm, subtitle)

    # Page number
    c.setFont("Helvetica", 7)
    c.setFillColor(TEXT_MUTED)
    c.drawCentredString(W/2, 8*mm, f"Page {page_num}")

    # Thin neon line
    c.setStrokeColor(NEON_MINT)
    c.setLineWidth(0.5)
    c.line(MARGIN, H - 18*mm, W - MARGIN, H - 18*mm)
    c.restoreState()


def draw_section_title(title, y, color=NEON_MINT):
    c.saveState()
    # Accent bar
    c.setFillColor(color)
    c.rect(MARGIN, y - 1*mm, 3*mm, 5*mm, fill=1, stroke=0)
    # Title
    c.setFont("Helvetica-Bold", 11)
    c.setFillColor(LIGHT_TEXT)
    c.drawString(MARGIN + 6*mm, y, title)
    c.restoreState()


def draw_annotation(x, y, text, arrow_to=None, color=CYBER_CYAN):
    """Draw a small annotation callout"""
    c.saveState()
    # Draw arrow if specified
    if arrow_to:
        c.setStrokeColor(color)
        c.setLineWidth(0.4)
        c.setDash(2, 2)
        c.line(x, y + 2*mm, arrow_to[0], arrow_to[1])
        # Dot at target
        c.setFillColor(color)
        c.circle(arrow_to[0], arrow_to[1], 1*mm, fill=1, stroke=0)

    c.setFont("Helvetica", 5.5)
    c.setFillColor(color)
    c.drawString(x, y, text)
    c.restoreState()


# ════════════════════════════════════════
# PAGE 1: COVER
# ════════════════════════════════════════
def page_cover():
    # Full dark background
    c.setFillColor(MIDNIGHT)
    c.rect(0, 0, W, H, fill=1, stroke=0)

    # Subtle grid pattern
    c.saveState()
    c.setStrokeColor(HexColor('#1A1A1A'))
    c.setLineWidth(0.3)
    for x in range(0, int(W), int(8*mm)):
        c.line(x, 0, x, H)
    for y in range(0, int(H), int(8*mm)):
        c.line(0, y, W, y)
    c.restoreState()

    # Glow circle behind icon
    c.saveState()
    cx, cy = W/2, H * 0.62
    for i in range(5):
        r = 25*mm + i * 8*mm
        alpha = 0.08 - i * 0.015
        c.setFillColor(Color(0, 1, 0.58, alpha))
        c.circle(cx, cy, r, fill=1, stroke=0)
    c.restoreState()

    # Motorcycle icon circle
    draw_circle(cx, cy, 18*mm, fill=HexColor('#0D1A12'), stroke=NEON_MINT, stroke_width=1.5)

    # Motorcycle icon (simplified)
    c.saveState()
    c.setFillColor(NEON_MINT)
    c.setFont("Helvetica-Bold", 28)
    c.drawCentredString(cx, cy - 5*mm, "AI")
    c.setFont("Helvetica", 8)
    c.drawCentredString(cx, cy + 10*mm, "MOTO")
    c.restoreState()

    # App name
    c.saveState()
    c.setFont("Helvetica-Bold", 32)
    c.setFillColor(SIGNAL_WHITE)
    c.drawCentredString(W/2, H * 0.42, "ARANGKADA AI")

    # Tagline
    c.setFont("Helvetica", 11)
    c.setFillColor(TEXT_SECONDARY)
    c.drawCentredString(W/2, H * 0.42 - 8*mm, "Your 24/7 Rider Road Assistant")

    # Divider
    c.setStrokeColor(NEON_MINT)
    c.setLineWidth(0.8)
    divW = 60*mm
    c.line(W/2 - divW/2, H * 0.36, W/2 + divW/2, H * 0.36)

    # Subtitle
    c.setFont("Helvetica-Bold", 14)
    c.setFillColor(NEON_MINT)
    c.drawCentredString(W/2, H * 0.32, "UI/UX DESIGN SYSTEM")

    c.setFont("Helvetica", 10)
    c.setFillColor(TEXT_MUTED)
    c.drawCentredString(W/2, H * 0.32 - 7*mm, "Wireframes & Component Library")

    # Info cards at bottom
    info_y = H * 0.16
    infos = [
        ("PLATFORM", "iOS & Android (Flutter)"),
        ("VERSION", "v0.05"),
        ("SCREENS", "15 Screens"),
        ("THEME", "Malate Street Style"),
    ]
    card_w = 35*mm
    total_w = len(infos) * card_w + (len(infos) - 1) * 4*mm
    start_x = (W - total_w) / 2

    for i, (label, value) in enumerate(infos):
        ix = start_x + i * (card_w + 4*mm)
        draw_rounded_rect(ix, info_y, card_w, 18*mm, r=3*mm, fill=ASPHALT, stroke=SIDEWALK, stroke_width=0.5)
        c.setFont("Helvetica", 5.5)
        c.setFillColor(TEXT_MUTED)
        c.drawCentredString(ix + card_w/2, info_y + 12*mm, label)
        c.setFont("Helvetica-Bold", 7.5)
        c.setFillColor(SIGNAL_WHITE)
        c.drawCentredString(ix + card_w/2, info_y + 5*mm, value)

    # Designer credit
    c.setFont("Helvetica", 8)
    c.setFillColor(TEXT_MUTED)
    c.drawCentredString(W/2, H * 0.06, "Designed by James Earl Medrano")
    c.setFont("Helvetica", 7)
    c.drawCentredString(W/2, H * 0.06 - 5*mm, "June 2026")
    c.restoreState()

    c.showPage()


# ════════════════════════════════════════
# PAGE 2: TABLE OF CONTENTS + PROJECT OVERVIEW
# ════════════════════════════════════════
def page_toc():
    c.setFillColor(HexColor('#FAFAFA'))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    draw_page_header("Table of Contents", "Project Overview", 2)

    y = H - 28*mm
    draw_section_title("Project Overview", y)

    y -= 10*mm
    overview = [
        "Arangkada AI is a Filipino motorcycle rider navigation app designed for",
        "angkas/habal-habal/grab riders in Metro Manila. The app provides offline-first",
        "navigation, real-time weather alerts, fare estimation, voice commands, and",
        "AI-powered route assistance — all optimized for zero-budget deployment.",
    ]
    c.setFont("Helvetica", 8.5)
    c.setFillColor(LIGHT_TEXT)
    for line in overview:
        c.drawString(MARGIN + 6*mm, y, line)
        y -= 5*mm

    y -= 8*mm
    draw_section_title("Contents", y, color=ELECTRIC_AMBER)

    y -= 12*mm
    toc_items = [
        ("01", "Design System", "Colors, Typography, Components", "Page 3"),
        ("02", "Splash Screen", "Loading & Brand Entry", "Page 4"),
        ("03", "Home Screen", "Map, Search, Weather, POI", "Page 4"),
        ("04", "Search Screen", "Location Search & Selection", "Page 5"),
        ("05", "Navigation Screen", "Turn-by-Turn Guidance", "Page 5"),
        ("06", "Fare Estimator", "Trip Worth Calculator", "Page 6"),
        ("07", "Hazard Reporting", "Crowd-Sourced Road Alerts", "Page 6"),
        ("08", "Dashboard", "Ride Stats & AI Assistant", "Page 7"),
        ("09", "Earnings", "Income Tracking & Charts", "Page 7"),
        ("10", "Settings", "App Configuration", "Page 8"),
        ("11", "Voice Commands", "Hands-Free Control Overlay", "Page 8"),
        ("12", "User Flow Diagram", "Navigation Architecture", "Page 9"),
        ("13", "Component Library", "Reusable UI Components", "Page 10"),
    ]

    for num, title, desc, page in toc_items:
        # Number
        draw_rounded_rect(MARGIN + 6*mm, y - 2*mm, 10*mm, 7*mm, r=2*mm, fill=MIDNIGHT)
        c.setFont("Helvetica-Bold", 7)
        c.setFillColor(NEON_MINT)
        c.drawCentredString(MARGIN + 11*mm, y, num)

        # Title
        c.setFont("Helvetica-Bold", 9)
        c.setFillColor(LIGHT_TEXT)
        c.drawString(MARGIN + 20*mm, y + 1*mm, title)

        # Description
        c.setFont("Helvetica", 7)
        c.setFillColor(LIGHT_TEXT2)
        c.drawString(MARGIN + 20*mm, y - 4*mm, desc)

        # Page reference
        c.setFont("Helvetica", 7)
        c.setFillColor(TEXT_MUTED)
        c.drawRightString(W - MARGIN, y, page)

        # Dotted line
        c.saveState()
        c.setStrokeColor(LIGHT_BORDER)
        c.setLineWidth(0.3)
        c.setDash(1, 2)
        tw = c.stringWidth(title, "Helvetica-Bold", 9)
        c.line(MARGIN + 22*mm + tw, y + 1*mm, W - MARGIN - 20*mm, y + 1*mm)
        c.restoreState()

        y -= 14*mm

    # Tech stack badges at bottom
    y -= 5*mm
    draw_section_title("Tech Stack", y, color=CYBER_CYAN)
    y -= 10*mm

    techs = [
        ("Flutter", CYBER_CYAN), ("Dart", CYBER_CYAN), ("SQLite", ELECTRIC_AMBER),
        ("OSRM", NEON_MINT), ("Open-Meteo", NEON_MINT), ("Provider", ELECTRIC_AMBER),
        ("Mapbox", CYBER_CYAN), ("Firebase", ELECTRIC_AMBER), ("speech_to_text", HAZARD_RED),
    ]
    tx = MARGIN + 6*mm
    for name, color in techs:
        bw = c.stringWidth(name, "Helvetica-Bold", 6.5) + 8*mm
        draw_rounded_rect(tx, y, bw, 6*mm, r=2*mm, fill=MIDNIGHT, stroke=color, stroke_width=0.5)
        c.setFont("Helvetica-Bold", 6.5)
        c.setFillColor(color)
        c.drawCentredString(tx + bw/2, y + 1.5*mm, name)
        tx += bw + 2*mm
        if tx > W - MARGIN - 20*mm:
            tx = MARGIN + 6*mm
            y -= 9*mm

    c.showPage()


# ════════════════════════════════════════
# PAGE 3: DESIGN SYSTEM
# ════════════════════════════════════════
def page_design_system():
    c.setFillColor(HexColor('#FAFAFA'))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    draw_page_header("Design System", "Malate Street Style Theme", 3)

    y = H - 28*mm
    draw_section_title("Color Palette", y)

    # Color swatches
    y -= 14*mm

    # Core backgrounds
    c.setFont("Helvetica-Bold", 7)
    c.setFillColor(LIGHT_TEXT2)
    c.drawString(MARGIN + 6*mm, y + 4*mm, "CORE BACKGROUNDS")
    y -= 2*mm

    bg_colors = [
        ("Midnight", "#0D0D0D"), ("Asphalt", "#141414"), ("Gutter", "#1A1A1A"),
        ("Sidewalk", "#242424"), ("Concrete", "#2E2E2E"),
    ]
    sx = MARGIN + 6*mm
    for name, hex_val in bg_colors:
        draw_rounded_rect(sx, y - 10*mm, 14*mm, 14*mm, r=2*mm, fill=HexColor(hex_val), stroke=LIGHT_BORDER, stroke_width=0.3)
        c.setFont("Helvetica-Bold", 5.5)
        c.setFillColor(LIGHT_TEXT)
        c.drawCentredString(sx + 7*mm, y - 14*mm, name)
        c.setFont("Helvetica", 5)
        c.setFillColor(LIGHT_TEXT2)
        c.drawCentredString(sx + 7*mm, y - 18*mm, hex_val)
        sx += 18*mm

    # Neon accents
    y -= 28*mm
    c.setFont("Helvetica-Bold", 7)
    c.setFillColor(LIGHT_TEXT2)
    c.drawString(MARGIN + 6*mm, y + 4*mm, "NEON ACCENTS")
    y -= 2*mm

    accent_colors = [
        ("Neon Mint", "#00FF94", "Primary / Success"),
        ("Cyber Cyan", "#00E5FF", "Info / Links"),
        ("Electric Amber", "#FFB300", "Warning / Action"),
        ("Hazard Red", "#FF3D3D", "Error / Danger"),
        ("Signal White", "#F5F5F5", "Text Primary"),
    ]
    sx = MARGIN + 6*mm
    for name, hex_val, usage in accent_colors:
        draw_rounded_rect(sx, y - 10*mm, 14*mm, 14*mm, r=2*mm, fill=HexColor(hex_val), stroke=LIGHT_BORDER, stroke_width=0.3)
        c.setFont("Helvetica-Bold", 5.5)
        c.setFillColor(LIGHT_TEXT)
        c.drawCentredString(sx + 7*mm, y - 14*mm, name)
        c.setFont("Helvetica", 4.5)
        c.setFillColor(LIGHT_TEXT2)
        c.drawCentredString(sx + 7*mm, y - 18*mm, hex_val)
        c.setFont("Helvetica", 4)
        c.setFillColor(TEXT_MUTED)
        c.drawCentredString(sx + 7*mm, y - 22*mm, usage)
        sx += 18*mm

    # Light theme colors
    y -= 34*mm
    c.setFont("Helvetica-Bold", 7)
    c.setFillColor(LIGHT_TEXT2)
    c.drawString(MARGIN + 6*mm, y + 4*mm, "LIGHT THEME OVERRIDES")
    y -= 2*mm

    light_colors = [
        ("Background", "#FAFAFA"), ("Card", "#FFFFFF"), ("Border", "#E0E0E0"),
        ("Text", "#1A1A1A"), ("Text Muted", "#666666"),
    ]
    sx = MARGIN + 6*mm
    for name, hex_val in light_colors:
        draw_rounded_rect(sx, y - 10*mm, 14*mm, 14*mm, r=2*mm, fill=HexColor(hex_val), stroke=LIGHT_BORDER, stroke_width=0.5)
        c.setFont("Helvetica-Bold", 5.5)
        c.setFillColor(LIGHT_TEXT)
        c.drawCentredString(sx + 7*mm, y - 14*mm, name)
        c.setFont("Helvetica", 5)
        c.setFillColor(LIGHT_TEXT2)
        c.drawCentredString(sx + 7*mm, y - 18*mm, hex_val)
        sx += 18*mm

    # Typography
    y -= 34*mm
    draw_section_title("Typography", y, color=ELECTRIC_AMBER)
    y -= 12*mm

    type_samples = [
        ("Headline Large", "Helvetica-Bold", 16, "Nakarating ka na!"),
        ("Headline Small", "Helvetica-Bold", 12, "Route Overview"),
        ("Body Large", "Helvetica", 10, "Saan ka pupunta, rider?"),
        ("Body Medium", "Helvetica", 9, "You have arrived at your destination."),
        ("Body Small", "Helvetica", 8, "Last synced: 2 minutes ago"),
        ("Label Large", "Helvetica-Bold", 10, "START NAVIGATION"),
        ("Label Medium", "Helvetica-Bold", 8, "FLOOD ZONE AHEAD"),
        ("Label Small", "Helvetica", 7, "CACHED  |  NAV  |  ONLINE"),
    ]

    for label, font, size, sample in type_samples:
        # Label
        c.setFont("Helvetica", 6)
        c.setFillColor(TEXT_MUTED)
        c.drawString(MARGIN + 6*mm, y + 1*mm, label)

        # Sample
        c.setFont(font, min(size, 14))
        c.setFillColor(LIGHT_TEXT)
        c.drawString(MARGIN + 40*mm, y, sample)

        # Size note
        c.setFont("Helvetica", 5.5)
        c.setFillColor(LIGHT_TEXT2)
        c.drawRightString(W - MARGIN, y + 1*mm, f"{size}pt {font}")

        y -= 8*mm

    # Spacing & Radius
    y -= 5*mm
    draw_section_title("Spacing & Radius", y, color=CYBER_CYAN)
    y -= 12*mm

    # Radius examples
    radii = [("4px", 1*mm), ("8px", 2*mm), ("12px", 3*mm), ("14px", 3.5*mm), ("20px", 5*mm), ("Full", 8*mm)]
    sx = MARGIN + 6*mm
    for label, r in radii:
        draw_rounded_rect(sx, y - 10*mm, 16*mm, 10*mm, r=r, fill=MIDNIGHT, stroke=NEON_MINT, stroke_width=0.5)
        c.setFont("Helvetica", 5.5)
        c.setFillColor(LIGHT_TEXT2)
        c.drawCentredString(sx + 8*mm, y - 14*mm, label)
        sx += 20*mm

    # Glow effects example
    y -= 22*mm
    c.setFont("Helvetica-Bold", 7)
    c.setFillColor(LIGHT_TEXT2)
    c.drawString(MARGIN + 6*mm, y, "NEON GLOW EFFECTS")
    y -= 8*mm

    glow_colors = [("neonGlow", NEON_MINT), ("subtleGlow", CYBER_CYAN), ("warningGlow", ELECTRIC_AMBER)]
    sx = MARGIN + 6*mm
    for label, clr in glow_colors:
        # Glow circle
        for i in range(3):
            ri = 6*mm + i * 2*mm
            alpha = 0.15 - i * 0.04
            c.saveState()
            c.setFillColor(Color(clr.red, clr.green, clr.blue, alpha))
            c.circle(sx + 8*mm, y + 3*mm, ri, fill=1, stroke=0)
            c.restoreState()
        draw_circle(sx + 8*mm, y + 3*mm, 5*mm, fill=clr)
        c.setFont("Helvetica", 5.5)
        c.setFillColor(LIGHT_TEXT)
        c.drawCentredString(sx + 8*mm, y - 6*mm, label)
        sx += 30*mm

    c.showPage()


# ════════════════════════════════════════
# PAGE 4: SPLASH + HOME SCREEN
# ════════════════════════════════════════
def draw_splash_wireframe(x, y, w, h):
    """Draw splash screen content inside phone frame"""
    cx = x + w/2

    # Center circle icon
    icon_y = y + h * 0.6
    draw_circle(cx, icon_y, 8*mm, fill=HexColor('#0D1A12'), stroke=NEON_MINT, stroke_width=1)
    c.setFont("Helvetica-Bold", 10)
    c.setFillColor(NEON_MINT)
    c.drawCentredString(cx, icon_y - 3*mm, "M")

    # App name
    c.setFont("Helvetica-Bold", 7)
    c.setFillColor(NEON_MINT)
    c.drawCentredString(cx, icon_y - 15*mm, "ARANGKADA AI")

    # Tagline
    c.setFont("Helvetica", 4)
    c.setFillColor(TEXT_MUTED)
    c.drawCentredString(cx, icon_y - 20*mm, "YOUR 24/7 RIDER ROAD ASSISTANT")

    # Loading spinner (circle)
    draw_circle(cx, icon_y - 28*mm, 2*mm, stroke=NEON_MINT, stroke_width=0.5)

    # Version
    c.setFont("Helvetica", 4)
    c.setFillColor(TEXT_DISABLED)
    c.drawCentredString(cx, y + 8*mm, "v0.05")


def draw_home_wireframe(x, y, w, h):
    """Draw home screen content inside phone frame"""
    # Map background (grid pattern to suggest map)
    c.saveState()
    c.setStrokeColor(HexColor('#1E1E1E'))
    c.setLineWidth(0.2)
    map_y = y + 3*mm
    map_h = h - 6*mm
    for mx in range(int(x + 3*mm), int(x + w - 3*mm), int(3*mm)):
        c.line(mx, map_y, mx, y + map_h)
    for my in range(int(map_y), int(y + map_h), int(3*mm)):
        c.line(x + 3*mm, my, x + w - 3*mm, my)
    c.restoreState()

    # Search bar at top
    sb_y = y + h - 16*mm
    draw_rounded_rect(x + 4*mm, sb_y, w - 8*mm, 7*mm, r=2*mm, fill=ASPHALT, stroke=SIDEWALK, stroke_width=0.3)
    c.setFont("Helvetica", 4)
    c.setFillColor(TEXT_MUTED)
    c.drawString(x + 8*mm, sb_y + 2.5*mm, "Saan ka pupunta, rider?")

    # Signal indicator + brand
    c.setFont("Helvetica", 3.5)
    c.setFillColor(NEON_MINT)
    c.drawString(x + 4*mm, sb_y - 4*mm, "ONLINE")
    c.setFillColor(HexColor('#335533'))
    c.drawRightString(x + w - 4*mm, sb_y - 4*mm, "ARANGKADA AI")

    # Weather widget
    wx_y = sb_y - 12*mm
    draw_rounded_rect(x + 4*mm, wx_y, 30*mm, 7*mm, r=2*mm, fill=ASPHALT, stroke=CYBER_CYAN, stroke_width=0.3)
    c.setFont("Helvetica-Bold", 5)
    c.setFillColor(ELECTRIC_AMBER)
    c.drawString(x + 7*mm, wx_y + 3*mm, "28C")
    c.setFont("Helvetica", 3.5)
    c.setFillColor(TEXT_SECONDARY)
    c.drawString(x + 16*mm, wx_y + 3*mm, "Mainly clear")

    # POI chips row
    chip_y = wx_y - 7*mm
    chips = ["Cafe", "Gas", "Bank", "Food"]
    cx = x + 4*mm
    for chip in chips:
        cw = 11*mm
        draw_rounded_rect(cx, chip_y, cw, 5*mm, r=2.5*mm, fill=ASPHALT, stroke=SIDEWALK, stroke_width=0.3)
        c.setFont("Helvetica", 3.5)
        c.setFillColor(TEXT_SECONDARY)
        c.drawCentredString(cx + cw/2, chip_y + 1.5*mm, chip)
        cx += cw + 1.5*mm

    # Current location marker
    draw_circle(x + w/2, y + h * 0.4, 2*mm, fill=NEON_MINT, stroke=white, stroke_width=0.5)

    # POI markers
    draw_circle(x + w * 0.3, y + h * 0.5, 1.2*mm, fill=HexColor('#FF6B35'), stroke=ASPHALT, stroke_width=0.3)
    draw_circle(x + w * 0.7, y + h * 0.45, 1.2*mm, fill=CYBER_CYAN, stroke=ASPHALT, stroke_width=0.3)

    # Right FABs
    fab_x = x + w - 10*mm
    fabs = [(ELECTRIC_AMBER, "C"), (ELECTRIC_AMBER, "!"), (NEON_MINT, "O")]
    for i, (clr, icon) in enumerate(fabs):
        fy = y + 30*mm + i * 9*mm
        draw_rounded_rect(fab_x, fy, 7*mm, 7*mm, r=2*mm, fill=ASPHALT, stroke=clr, stroke_width=0.3)
        c.setFont("Helvetica-Bold", 5)
        c.setFillColor(clr)
        c.drawCentredString(fab_x + 3.5*mm, fy + 2*mm, icon)

    # Left voice FAB
    draw_circle(x + 7*mm, y + 34*mm, 4*mm, fill=ASPHALT, stroke=CYBER_CYAN, stroke_width=0.3)
    c.setFont("Helvetica-Bold", 5)
    c.setFillColor(CYBER_CYAN)
    c.drawCentredString(x + 7*mm, y + 33*mm, "MIC")

    # Bottom nav bar
    nav_y = y + 3*mm
    draw_rounded_rect(x + 2*mm, nav_y, w - 4*mm, 10*mm, r=0, fill=ASPHALT)
    nav_items = [("Map", True), ("Dash", False), ("Earn", False), ("Set", False)]
    nw = (w - 4*mm) / len(nav_items)
    for i, (label, active) in enumerate(nav_items):
        nix = x + 2*mm + i * nw
        clr = NEON_MINT if active else TEXT_MUTED
        if active:
            c.saveState()
            c.setFillColor(NEON_MINT)
            c.rect(nix + 4*mm, nav_y + 8.5*mm, nw - 8*mm, 1*mm, fill=1, stroke=0)
            c.restoreState()
        c.setFont("Helvetica-Bold" if active else "Helvetica", 3.5)
        c.setFillColor(clr)
        c.drawCentredString(nix + nw/2, nav_y + 2.5*mm, label)


def page_splash_home():
    c.setFillColor(HexColor('#FAFAFA'))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    draw_page_header("Core Screens", "Splash & Home", 4)

    y = H - 28*mm

    # ── Splash Screen ──
    draw_section_title("Splash Screen", y)
    y -= 6*mm
    c.setFont("Helvetica", 7)
    c.setFillColor(LIGHT_TEXT2)
    c.drawString(MARGIN + 6*mm, y, "2.5s animated intro with neon glow pulse, fades to Main Shell")

    y -= 4*mm
    phone_x1 = MARGIN + 8*mm
    sx, sy, sw, sh = draw_phone_frame(phone_x1, y - 130*mm, label="Splash Screen")
    draw_splash_wireframe(sx, sy, sw, sh)

    # Annotations for splash
    draw_annotation(phone_x1 + 70*mm, y - 20*mm, "Animated neon glow circle",
                    arrow_to=(phone_x1 + 55*mm, y - 45*mm), color=NEON_MINT)
    draw_annotation(phone_x1 + 70*mm, y - 30*mm, "App icon: two_wheeler",
                    arrow_to=(phone_x1 + 52*mm, y - 50*mm), color=CYBER_CYAN)
    draw_annotation(phone_x1 + 70*mm, y - 40*mm, "Brand name: letterSpacing 4",
                    arrow_to=(phone_x1 + 52*mm, y - 62*mm), color=ELECTRIC_AMBER)
    draw_annotation(phone_x1 + 70*mm, y - 50*mm, "Circular progress indicator",
                    arrow_to=(phone_x1 + 52*mm, y - 78*mm), color=HAZARD_RED)
    draw_annotation(phone_x1 + 70*mm, y - 60*mm, "Version: v0.05",
                    arrow_to=(phone_x1 + 52*mm, y - 110*mm), color=TEXT_MUTED)

    # ── Home Screen ──
    y2 = y - 145*mm
    draw_section_title("Home Screen — Map View", y2)
    y2 -= 6*mm
    c.setFont("Helvetica", 7)
    c.setFillColor(LIGHT_TEXT2)
    c.drawString(MARGIN + 6*mm, y2, "Full-screen map with search, weather widget, POI chips, voice FAB, and action buttons")

    y2 -= 4*mm
    sx2, sy2, sw2, sh2 = draw_phone_frame(phone_x1, y2 - 130*mm, label="Home Screen")
    draw_home_wireframe(sx2, sy2, sw2, sh2)

    # Annotations for home
    ann_x = phone_x1 + 70*mm
    draw_annotation(ann_x, y2 - 10*mm, "Search bar: tap to open SearchScreen",
                    arrow_to=(phone_x1 + 48*mm, y2 - 14*mm), color=NEON_MINT)
    draw_annotation(ann_x, y2 - 18*mm, "Weather widget: Open-Meteo data",
                    arrow_to=(phone_x1 + 34*mm, y2 - 28*mm), color=CYBER_CYAN)
    draw_annotation(ann_x, y2 - 26*mm, "POI category chips (scrollable)",
                    arrow_to=(phone_x1 + 30*mm, y2 - 35*mm), color=ELECTRIC_AMBER)
    draw_annotation(ann_x, y2 - 34*mm, "Fare Calculator FAB",
                    arrow_to=(phone_x1 + 58*mm, y2 - 88*mm), color=ELECTRIC_AMBER)
    draw_annotation(ann_x, y2 - 42*mm, "Hazard Report FAB",
                    arrow_to=(phone_x1 + 58*mm, y2 - 97*mm), color=HAZARD_RED)
    draw_annotation(ann_x, y2 - 50*mm, "My Location FAB",
                    arrow_to=(phone_x1 + 58*mm, y2 - 106*mm), color=NEON_MINT)
    draw_annotation(ann_x, y2 - 58*mm, "Voice command mic (pulsing)",
                    arrow_to=(phone_x1 + 10*mm, y2 - 98*mm), color=CYBER_CYAN)
    draw_annotation(ann_x, y2 - 66*mm, "Bottom nav: Map | Dashboard | Earnings | Settings",
                    arrow_to=(phone_x1 + 35*mm, y2 - 122*mm), color=TEXT_MUTED)

    c.showPage()


# ════════════════════════════════════════
# PAGE 5: SEARCH + NAVIGATION
# ════════════════════════════════════════
def draw_search_wireframe(x, y, w, h):
    # Header
    hdr_y = y + h - 14*mm
    c.setFont("Helvetica-Bold", 5.5)
    c.setFillColor(SIGNAL_WHITE)
    c.drawString(x + 4*mm, hdr_y + 1*mm, "< Back")
    c.drawCentredString(x + w/2, hdr_y + 1*mm, "Search")

    # Origin field
    oy = hdr_y - 8*mm
    draw_rounded_rect(x + 4*mm, oy, w - 8*mm, 7*mm, r=2*mm, fill=ASPHALT, stroke=NEON_MINT, stroke_width=0.3)
    c.setFont("Helvetica", 4)
    c.setFillColor(NEON_MINT)
    c.drawString(x + 7*mm, oy + 2.5*mm, "Current Location")

    # Destination field
    dy = oy - 9*mm
    draw_rounded_rect(x + 4*mm, dy, w - 8*mm, 7*mm, r=2*mm, fill=ASPHALT, stroke=SIDEWALK, stroke_width=0.3)
    c.setFont("Helvetica", 4)
    c.setFillColor(TEXT_MUTED)
    c.drawString(x + 7*mm, dy + 2.5*mm, "Where to?")

    # Recent searches
    ry = dy - 10*mm
    c.setFont("Helvetica-Bold", 4.5)
    c.setFillColor(TEXT_SECONDARY)
    c.drawString(x + 4*mm, ry, "RECENT SEARCHES")

    recents = ["SM North EDSA", "BGC High Street", "Makati Medical Center", "NAIA Terminal 3", "UP Diliman"]
    for i, place in enumerate(recents):
        iy = ry - 8*mm - i * 9*mm
        draw_rounded_rect(x + 4*mm, iy, w - 8*mm, 7*mm, r=2*mm, fill=ASPHALT, stroke=SIDEWALK, stroke_width=0.2)
        c.setFont("Helvetica", 4)
        c.setFillColor(TEXT_PRIMARY)
        c.drawString(x + 8*mm, iy + 2.5*mm, place)
        c.setFont("Helvetica", 3)
        c.setFillColor(TEXT_MUTED)
        c.drawRightString(x + w - 6*mm, iy + 2.5*mm, "2.3 km")


def draw_navigation_wireframe(x, y, w, h):
    # Map background
    c.saveState()
    c.setStrokeColor(HexColor('#1E1E1E'))
    c.setLineWidth(0.2)
    for mx in range(int(x + 3*mm), int(x + w - 3*mm), int(3*mm)):
        c.line(mx, y + 3*mm, mx, y + h - 3*mm)
    for my in range(int(y + 3*mm), int(y + h - 3*mm), int(3*mm)):
        c.line(x + 3*mm, my, x + w - 3*mm, my)
    c.restoreState()

    # Route line (curved)
    c.saveState()
    c.setStrokeColor(NEON_MINT)
    c.setLineWidth(1.5)
    p = c.beginPath()
    p.moveTo(x + w * 0.3, y + h * 0.3)
    p.curveTo(x + w * 0.4, y + h * 0.5, x + w * 0.6, y + h * 0.55, x + w * 0.7, y + h * 0.7)
    c.drawPath(p, fill=0, stroke=1)
    c.restoreState()

    # Rider dot
    draw_circle(x + w * 0.3, y + h * 0.3, 2*mm, fill=NEON_MINT, stroke=white, stroke_width=0.5)

    # Destination pin
    c.setFont("Helvetica-Bold", 8)
    c.setFillColor(HAZARD_RED)
    c.drawCentredString(x + w * 0.7, y + h * 0.72, "V")

    # Top strip — street name
    strip_y = y + h - 16*mm
    draw_rounded_rect(x + 4*mm, strip_y, w - 8*mm, 7*mm, r=2*mm, fill=Color(0.08, 0.08, 0.08, 0.9), stroke=SIDEWALK, stroke_width=0.3)
    c.setFont("Helvetica-Bold", 4.5)
    c.setFillColor(SIGNAL_WHITE)
    c.drawString(x + 8*mm, strip_y + 2.5*mm, "Taft Ave")
    draw_rounded_rect(x + w - 16*mm, strip_y + 1*mm, 10*mm, 5*mm, r=1.5*mm, fill=HexColor('#0D1A12'))
    c.setFont("Helvetica-Bold", 3.5)
    c.setFillColor(NEON_MINT)
    c.drawCentredString(x + w - 11*mm, strip_y + 2.5*mm, "NAV")

    # Right control buttons
    ctrl_x = x + w - 10*mm
    ctrls = [("VOL", CYBER_CYAN), ("LOC", NEON_MINT), ("FIT", CYBER_CYAN), ("X", HAZARD_RED)]
    for i, (label, clr) in enumerate(ctrls):
        cy = strip_y - 8*mm - i * 9*mm
        draw_rounded_rect(ctrl_x, cy, 7*mm, 7*mm, r=2*mm, fill=ASPHALT, stroke=clr, stroke_width=0.3)
        c.setFont("Helvetica-Bold", 3.5)
        c.setFillColor(clr)
        c.drawCentredString(ctrl_x + 3.5*mm, cy + 2*mm, label)

    # Voice FAB left
    draw_circle(x + 7*mm, y + 28*mm, 4*mm, fill=ASPHALT, stroke=CYBER_CYAN, stroke_width=0.3)
    c.setFont("Helvetica-Bold", 4)
    c.setFillColor(CYBER_CYAN)
    c.drawCentredString(x + 7*mm, y + 27*mm, "MIC")

    # Bottom instruction card
    card_y = y + 4*mm
    draw_rounded_rect(x + 3*mm, card_y, w - 6*mm, 18*mm, r=3*mm, fill=ASPHALT, stroke=SIDEWALK, stroke_width=0.3)
    c.setFont("Helvetica-Bold", 5)
    c.setFillColor(NEON_MINT)
    c.drawString(x + 7*mm, card_y + 12*mm, "Turn left onto")
    c.setFont("Helvetica-Bold", 6)
    c.setFillColor(SIGNAL_WHITE)
    c.drawString(x + 7*mm, card_y + 7*mm, "Pedro Gil St")
    c.setFont("Helvetica", 4)
    c.setFillColor(TEXT_MUTED)
    c.drawString(x + 7*mm, card_y + 3*mm, "200m  |  12 min remaining")

    # Direction arrow
    c.setFont("Helvetica-Bold", 10)
    c.setFillColor(NEON_MINT)
    c.drawRightString(x + w - 7*mm, card_y + 8*mm, "<")


def page_search_nav():
    c.setFillColor(HexColor('#FAFAFA'))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    draw_page_header("Core Screens", "Search & Navigation", 5)

    y = H - 28*mm

    # Search Screen
    draw_section_title("Search Screen", y)
    y -= 6*mm
    c.setFont("Helvetica", 7)
    c.setFillColor(LIGHT_TEXT2)
    c.drawString(MARGIN + 6*mm, y, "Origin + destination fields, Nominatim geocoding, recent searches")

    y -= 4*mm
    phone_x = MARGIN + 8*mm
    sx, sy, sw, sh = draw_phone_frame(phone_x, y - 130*mm, label="Search Screen")
    draw_search_wireframe(sx, sy, sw, sh)

    # Annotations
    ann_x = phone_x + 70*mm
    draw_annotation(ann_x, y - 12*mm, "Origin: defaults to GPS location",
                    arrow_to=(phone_x + 40*mm, y - 16*mm), color=NEON_MINT)
    draw_annotation(ann_x, y - 20*mm, "Destination: Nominatim search",
                    arrow_to=(phone_x + 40*mm, y - 25*mm), color=CYBER_CYAN)
    draw_annotation(ann_x, y - 28*mm, "Results list with distance badges",
                    arrow_to=(phone_x + 40*mm, y - 45*mm), color=ELECTRIC_AMBER)

    # Navigation Screen
    y2 = y - 145*mm
    draw_section_title("Navigation Screen", y2)
    y2 -= 6*mm
    c.setFont("Helvetica", 7)
    c.setFillColor(LIGHT_TEXT2)
    c.drawString(MARGIN + 6*mm, y2, "Turn-by-turn with voice, flood warnings, arrived celebration")

    y2 -= 4*mm
    sx2, sy2, sw2, sh2 = draw_phone_frame(phone_x, y2 - 130*mm, label="Navigation Screen")
    draw_navigation_wireframe(sx2, sy2, sw2, sh2)

    ann_x2 = phone_x + 70*mm
    draw_annotation(ann_x2, y2 - 10*mm, "Street name bar with NAV badge",
                    arrow_to=(phone_x + 40*mm, y2 - 16*mm), color=NEON_MINT)
    draw_annotation(ann_x2, y2 - 18*mm, "Control buttons: volume/locate/fit/exit",
                    arrow_to=(phone_x + 58*mm, y2 - 45*mm), color=CYBER_CYAN)
    draw_annotation(ann_x2, y2 - 26*mm, "Neon mint route polyline",
                    arrow_to=(phone_x + 35*mm, y2 - 65*mm), color=NEON_MINT)
    draw_annotation(ann_x2, y2 - 34*mm, "Rider position (green dot + white border)",
                    arrow_to=(phone_x + 25*mm, y2 - 85*mm), color=NEON_MINT)
    draw_annotation(ann_x2, y2 - 42*mm, "Voice mic FAB (bottom left)",
                    arrow_to=(phone_x + 10*mm, y2 - 103*mm), color=CYBER_CYAN)
    draw_annotation(ann_x2, y2 - 50*mm, "Turn instruction card with ETA",
                    arrow_to=(phone_x + 35*mm, y2 - 118*mm), color=ELECTRIC_AMBER)
    draw_annotation(ann_x2, y2 - 58*mm, "FLOOD ZONE banner (when applicable)",
                    color=HAZARD_RED)

    c.showPage()


# ════════════════════════════════════════
# PAGE 6: FARE ESTIMATOR + HAZARD REPORT
# ════════════════════════════════════════
def draw_fare_wireframe(x, y, w, h):
    # Header
    hdr_y = y + h - 14*mm
    c.setFont("Helvetica-Bold", 5.5)
    c.setFillColor(SIGNAL_WHITE)
    c.drawString(x + 4*mm, hdr_y, "< Back")
    c.setFont("Helvetica-Bold", 6)
    c.drawCentredString(x + w/2, hdr_y, "Fare Estimator")

    # Pickup field
    fy = hdr_y - 10*mm
    draw_rounded_rect(x + 4*mm, fy, w - 8*mm, 7*mm, r=2*mm, fill=ASPHALT, stroke=NEON_MINT, stroke_width=0.3)
    c.setFont("Helvetica", 4)
    c.setFillColor(NEON_MINT)
    c.drawString(x + 7*mm, fy + 2.5*mm, "Makati City Hall")

    # Destination field
    dy = fy - 9*mm
    draw_rounded_rect(x + 4*mm, dy, w - 8*mm, 7*mm, r=2*mm, fill=ASPHALT, stroke=HAZARD_RED, stroke_width=0.3)
    c.setFont("Helvetica", 4)
    c.setFillColor(HAZARD_RED)
    c.drawString(x + 7*mm, dy + 2.5*mm, "SM North EDSA, QC")

    # Trip Details Card
    td_y = dy - 14*mm
    draw_rounded_rect(x + 4*mm, td_y, w - 8*mm, 12*mm, r=2*mm, fill=ASPHALT, stroke=SIDEWALK, stroke_width=0.3)
    c.setFont("Helvetica-Bold", 4.5)
    c.setFillColor(CYBER_CYAN)
    c.drawString(x + 7*mm, td_y + 8*mm, "TRIP DETAILS")

    c.setFont("Helvetica", 3.5)
    c.setFillColor(TEXT_SECONDARY)
    c.drawString(x + 7*mm, td_y + 4*mm, "Distance: 18.2 km")
    c.drawString(x + 28*mm, td_y + 4*mm, "Time: 45 min")
    c.setFillColor(TEXT_MUTED)
    c.drawString(x + 7*mm, td_y + 1*mm, "w/ traffic: ~59 min")

    # Cost Analysis Card
    ca_y = td_y - 14*mm
    draw_rounded_rect(x + 4*mm, ca_y, w - 8*mm, 12*mm, r=2*mm, fill=ASPHALT, stroke=SIDEWALK, stroke_width=0.3)
    c.setFont("Helvetica-Bold", 4.5)
    c.setFillColor(ELECTRIC_AMBER)
    c.drawString(x + 7*mm, ca_y + 8*mm, "COST ANALYSIS")

    c.setFont("Helvetica", 3.5)
    c.setFillColor(TEXT_SECONDARY)
    c.drawString(x + 7*mm, ca_y + 4*mm, "Fuel: 0.52L = P35.67")
    c.drawString(x + 7*mm, ca_y + 1*mm, "Cost/km: P1.96")

    # Fare input
    fi_y = ca_y - 10*mm
    draw_rounded_rect(x + 4*mm, fi_y, w - 8*mm, 7*mm, r=2*mm, fill=ASPHALT, stroke=ELECTRIC_AMBER, stroke_width=0.3)
    c.setFont("Helvetica", 4)
    c.setFillColor(ELECTRIC_AMBER)
    c.drawString(x + 7*mm, fi_y + 2.5*mm, "P  150")

    # Verdict card — SULIT
    vd_y = fi_y - 16*mm
    draw_rounded_rect(x + 4*mm, vd_y, w - 8*mm, 14*mm, r=2*mm, fill=HexColor('#0D1A12'), stroke=NEON_MINT, stroke_width=0.5)
    c.setFont("Helvetica-Bold", 8)
    c.setFillColor(NEON_MINT)
    c.drawCentredString(x + w/2, vd_y + 7*mm, "SULIT!")
    c.setFont("Helvetica", 3.5)
    c.setFillColor(TEXT_SECONDARY)
    c.drawCentredString(x + w/2, vd_y + 3*mm, "Net: P114.33  |  P116/hr")

    # Navigate button
    btn_y = vd_y - 10*mm
    draw_rounded_rect(x + 4*mm, btn_y, w - 8*mm, 7*mm, r=2*mm, fill=NEON_MINT)
    c.setFont("Helvetica-Bold", 5)
    c.setFillColor(MIDNIGHT)
    c.drawCentredString(x + w/2, btn_y + 2.5*mm, "NAVIGATE")


def draw_hazard_wireframe(x, y, w, h):
    # Header
    hdr_y = y + h - 14*mm
    c.setFont("Helvetica-Bold", 5.5)
    c.setFillColor(SIGNAL_WHITE)
    c.drawString(x + 4*mm, hdr_y, "< Back")
    c.setFont("Helvetica-Bold", 6)
    c.drawCentredString(x + w/2, hdr_y, "Report Hazard")

    # Location display
    loc_y = hdr_y - 10*mm
    draw_rounded_rect(x + 4*mm, loc_y, w - 8*mm, 7*mm, r=2*mm, fill=ASPHALT, stroke=SIDEWALK, stroke_width=0.3)
    c.setFont("Helvetica", 4)
    c.setFillColor(TEXT_SECONDARY)
    c.drawString(x + 7*mm, loc_y + 2.5*mm, "Near: Taft Ave, Manila")

    # Grid of hazard types (4x2)
    grid_y = loc_y - 10*mm
    c.setFont("Helvetica-Bold", 4.5)
    c.setFillColor(TEXT_SECONDARY)
    c.drawString(x + 4*mm, grid_y, "SELECT HAZARD TYPE")

    hazards = [
        ("Pothole", ELECTRIC_AMBER), ("Accident", HAZARD_RED),
        ("Road Work", ELECTRIC_AMBER), ("Flood Ankle", CYBER_CYAN),
        ("Flood Knee", HexColor('#2196F3')), ("Flood Deep", HexColor('#1565C0')),
        ("Stalled", ELECTRIC_AMBER), ("Illegal Park", HAZARD_RED),
    ]

    cols = 2
    cell_w = (w - 12*mm) / cols
    cell_h = 8*mm
    for i, (name, clr) in enumerate(hazards):
        row = i // cols
        col = i % cols
        cx = x + 4*mm + col * (cell_w + 2*mm)
        cy = grid_y - 8*mm - row * (cell_h + 2*mm)
        draw_rounded_rect(cx, cy, cell_w, cell_h, r=2*mm, fill=ASPHALT, stroke=clr, stroke_width=0.3)
        c.setFont("Helvetica-Bold", 4)
        c.setFillColor(clr)
        c.drawCentredString(cx + cell_w/2, cy + 2.5*mm, name)

    # Description field
    desc_y = grid_y - 8*mm - 4 * (cell_h + 2*mm) - 4*mm
    draw_rounded_rect(x + 4*mm, desc_y, w - 8*mm, 12*mm, r=2*mm, fill=ASPHALT, stroke=SIDEWALK, stroke_width=0.3)
    c.setFont("Helvetica", 4)
    c.setFillColor(TEXT_MUTED)
    c.drawString(x + 7*mm, desc_y + 8*mm, "Optional description...")

    # Submit button
    btn_y = desc_y - 10*mm
    draw_rounded_rect(x + 4*mm, btn_y, w - 8*mm, 7*mm, r=2*mm, fill=ELECTRIC_AMBER)
    c.setFont("Helvetica-Bold", 5)
    c.setFillColor(MIDNIGHT)
    c.drawCentredString(x + w/2, btn_y + 2.5*mm, "REPORT HAZARD")


def page_fare_hazard():
    c.setFillColor(HexColor('#FAFAFA'))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    draw_page_header("Feature Screens", "Fare Estimator & Hazard Report", 6)

    y = H - 28*mm

    # Fare Estimator
    draw_section_title("Fare Estimator", y)
    y -= 6*mm
    c.setFont("Helvetica", 7)
    c.setFillColor(LIGHT_TEXT2)
    c.drawString(MARGIN + 6*mm, y, "Calculate if a booking is worth taking — SULIT / PUWEDE NA / LUGI verdict")

    y -= 4*mm
    phone_x = MARGIN + 8*mm
    sx, sy, sw, sh = draw_phone_frame(phone_x, y - 130*mm, label="Fare Estimator")
    draw_fare_wireframe(sx, sy, sw, sh)

    ann_x = phone_x + 70*mm
    draw_annotation(ann_x, y - 10*mm, "Pickup location (green border)",
                    arrow_to=(phone_x + 40*mm, y - 15*mm), color=NEON_MINT)
    draw_annotation(ann_x, y - 18*mm, "Destination (red border)",
                    arrow_to=(phone_x + 40*mm, y - 24*mm), color=HAZARD_RED)
    draw_annotation(ann_x, y - 26*mm, "Auto-calculated distance + time",
                    arrow_to=(phone_x + 40*mm, y - 40*mm), color=CYBER_CYAN)
    draw_annotation(ann_x, y - 34*mm, "Fuel cost analysis",
                    arrow_to=(phone_x + 40*mm, y - 53*mm), color=ELECTRIC_AMBER)
    draw_annotation(ann_x, y - 42*mm, "Fare input (rider enters amount)",
                    arrow_to=(phone_x + 40*mm, y - 65*mm), color=ELECTRIC_AMBER)
    draw_annotation(ann_x, y - 50*mm, "Verdict: SULIT! / PUWEDE NA / LUGI!",
                    arrow_to=(phone_x + 40*mm, y - 78*mm), color=NEON_MINT)
    draw_annotation(ann_x, y - 58*mm, "One-tap navigate to start trip",
                    arrow_to=(phone_x + 40*mm, y - 90*mm), color=NEON_MINT)

    # Verdict legend
    draw_annotation(ann_x, y - 70*mm, "SULIT! = green (good deal)", color=NEON_MINT)
    draw_annotation(ann_x, y - 76*mm, "PUWEDE NA = amber (break-even)", color=ELECTRIC_AMBER)
    draw_annotation(ann_x, y - 82*mm, "LUGI! = red (losing money)", color=HAZARD_RED)

    # Hazard Report
    y2 = y - 145*mm
    draw_section_title("Hazard Report Screen", y2)
    y2 -= 6*mm
    c.setFont("Helvetica", 7)
    c.setFillColor(LIGHT_TEXT2)
    c.drawString(MARGIN + 6*mm, y2, "Crowd-sourced road hazard reporting with 8 types including 3 flood levels")

    y2 -= 4*mm
    sx2, sy2, sw2, sh2 = draw_phone_frame(phone_x, y2 - 130*mm, label="Hazard Report")
    draw_hazard_wireframe(sx2, sy2, sw2, sh2)

    ann_x2 = phone_x + 70*mm
    draw_annotation(ann_x2, y2 - 10*mm, "Current location display",
                    arrow_to=(phone_x + 40*mm, y2 - 15*mm), color=NEON_MINT)
    draw_annotation(ann_x2, y2 - 18*mm, "8 hazard types in 4x2 grid",
                    arrow_to=(phone_x + 30*mm, y2 - 40*mm), color=ELECTRIC_AMBER)
    draw_annotation(ann_x2, y2 - 26*mm, "3 flood severity levels:",
                    color=CYBER_CYAN)
    draw_annotation(ann_x2, y2 - 32*mm, "  Ankle = cyan, Knee = blue, Deep = dark blue",
                    color=CYBER_CYAN)
    draw_annotation(ann_x2, y2 - 40*mm, "Optional description field",
                    arrow_to=(phone_x + 40*mm, y2 - 85*mm), color=TEXT_MUTED)
    draw_annotation(ann_x2, y2 - 48*mm, "Submit with location auto-tagged",
                    arrow_to=(phone_x + 40*mm, y2 - 95*mm), color=ELECTRIC_AMBER)

    c.showPage()


# ════════════════════════════════════════
# PAGE 7: DASHBOARD + EARNINGS
# ════════════════════════════════════════
def draw_dashboard_wireframe(x, y, w, h):
    hdr_y = y + h - 14*mm
    c.setFont("Helvetica-Bold", 6)
    c.setFillColor(SIGNAL_WHITE)
    c.drawCentredString(x + w/2, hdr_y, "Dashboard")

    # Stats cards row
    sy = hdr_y - 12*mm
    stats = [("12", "Rides"), ("P1,450", "Today"), ("89%", "Online")]
    sw_each = (w - 12*mm) / 3
    for i, (val, label) in enumerate(stats):
        sx = x + 4*mm + i * (sw_each + 1*mm)
        draw_rounded_rect(sx, sy, sw_each, 12*mm, r=2*mm, fill=ASPHALT, stroke=SIDEWALK, stroke_width=0.3)
        c.setFont("Helvetica-Bold", 6)
        c.setFillColor(NEON_MINT)
        c.drawCentredString(sx + sw_each/2, sy + 6*mm, val)
        c.setFont("Helvetica", 3.5)
        c.setFillColor(TEXT_MUTED)
        c.drawCentredString(sx + sw_each/2, sy + 2*mm, label)

    # AI section
    ai_y = sy - 14*mm
    c.setFont("Helvetica-Bold", 4.5)
    c.setFillColor(CYBER_CYAN)
    c.drawString(x + 4*mm, ai_y, "AI ASSISTANT")

    # Chat bubbles
    msgs = [
        ("How's my route to Makati?", True),
        ("Traffic moderate. ETA 25min via EDSA.", False),
    ]
    my = ai_y - 8*mm
    for msg, is_user in msgs:
        bw = min(w - 16*mm, 38*mm)
        bx = x + w - 6*mm - bw if is_user else x + 6*mm
        clr = HexColor('#0D1A12') if is_user else ASPHALT
        border_clr = NEON_MINT if is_user else SIDEWALK
        draw_rounded_rect(bx, my, bw, 7*mm, r=2*mm, fill=clr, stroke=border_clr, stroke_width=0.3)
        c.setFont("Helvetica", 3.5)
        c.setFillColor(SIGNAL_WHITE)
        c.drawString(bx + 2*mm, my + 2.5*mm, msg)
        my -= 10*mm

    # Quick actions
    qa_y = my - 4*mm
    c.setFont("Helvetica-Bold", 4.5)
    c.setFillColor(ELECTRIC_AMBER)
    c.drawString(x + 4*mm, qa_y, "QUICK ACTIONS")

    actions = ["Fuel Calc", "Offline Maps", "Hotspots", "Safety"]
    ax = x + 4*mm
    for act in actions:
        aw = 12*mm
        draw_rounded_rect(ax, qa_y - 8*mm, aw, 7*mm, r=2*mm, fill=ASPHALT, stroke=SIDEWALK, stroke_width=0.3)
        c.setFont("Helvetica", 3.5)
        c.setFillColor(TEXT_SECONDARY)
        c.drawCentredString(ax + aw/2, qa_y - 5.5*mm, act)
        ax += aw + 2*mm

    # Bottom nav
    nav_y = y + 3*mm
    draw_rounded_rect(x + 2*mm, nav_y, w - 4*mm, 10*mm, r=0, fill=ASPHALT)
    nav_items = [("Map", False), ("Dash", True), ("Earn", False), ("Set", False)]
    nw = (w - 4*mm) / len(nav_items)
    for i, (label, active) in enumerate(nav_items):
        nix = x + 2*mm + i * nw
        clr = NEON_MINT if active else TEXT_MUTED
        if active:
            c.setFillColor(NEON_MINT)
            c.rect(nix + 4*mm, nav_y + 8.5*mm, nw - 8*mm, 1*mm, fill=1, stroke=0)
        c.setFont("Helvetica-Bold" if active else "Helvetica", 3.5)
        c.setFillColor(clr)
        c.drawCentredString(nix + nw/2, nav_y + 2.5*mm, label)


def draw_earnings_wireframe(x, y, w, h):
    hdr_y = y + h - 14*mm
    c.setFont("Helvetica-Bold", 6)
    c.setFillColor(SIGNAL_WHITE)
    c.drawCentredString(x + w/2, hdr_y, "Earnings")

    # Total earnings card
    te_y = hdr_y - 14*mm
    draw_rounded_rect(x + 4*mm, te_y, w - 8*mm, 14*mm, r=3*mm, fill=ASPHALT, stroke=NEON_MINT, stroke_width=0.5)
    c.setFont("Helvetica", 4)
    c.setFillColor(TEXT_MUTED)
    c.drawString(x + 7*mm, te_y + 10*mm, "TODAY'S EARNINGS")
    c.setFont("Helvetica-Bold", 10)
    c.setFillColor(NEON_MINT)
    c.drawString(x + 7*mm, te_y + 3*mm, "P 1,450")
    c.setFont("Helvetica", 4)
    c.setFillColor(TEXT_SECONDARY)
    c.drawRightString(x + w - 7*mm, te_y + 3*mm, "12 rides")

    # Period selector
    ps_y = te_y - 9*mm
    periods = ["Today", "Week", "Month"]
    pw = (w - 12*mm) / 3
    for i, p in enumerate(periods):
        px = x + 4*mm + i * (pw + 1*mm)
        active = i == 0
        fill = NEON_MINT if active else ASPHALT
        draw_rounded_rect(px, ps_y, pw, 5*mm, r=2.5*mm, fill=fill, stroke=SIDEWALK if not active else NEON_MINT, stroke_width=0.3)
        c.setFont("Helvetica-Bold", 4)
        c.setFillColor(MIDNIGHT if active else TEXT_SECONDARY)
        c.drawCentredString(px + pw/2, ps_y + 1.5*mm, p)

    # Chart area (bar chart mockup)
    chart_y = ps_y - 28*mm
    draw_rounded_rect(x + 4*mm, chart_y, w - 8*mm, 24*mm, r=2*mm, fill=ASPHALT, stroke=SIDEWALK, stroke_width=0.3)

    bars = [0.3, 0.7, 0.5, 0.9, 0.6, 0.8, 0.4]
    days = ["M", "T", "W", "T", "F", "S", "S"]
    bar_w = 4*mm
    gap = ((w - 16*mm) - 7 * bar_w) / 6
    for i in range(7):
        bx = x + 8*mm + i * (bar_w + gap)
        bh = bars[i] * 16*mm
        draw_rounded_rect(bx, chart_y + 4*mm, bar_w, bh, r=1*mm, fill=NEON_MINT)
        c.setFont("Helvetica", 3)
        c.setFillColor(TEXT_MUTED)
        c.drawCentredString(bx + bar_w/2, chart_y + 1*mm, days[i])

    # Ride log list
    rl_y = chart_y - 8*mm
    c.setFont("Helvetica-Bold", 4.5)
    c.setFillColor(TEXT_SECONDARY)
    c.drawString(x + 4*mm, rl_y, "RECENT RIDES")

    rides = [("Grab", "P120", "3.2km"), ("Angkas", "P85", "2.1km"), ("Grab", "P200", "8.5km")]
    for i, (platform, fare, dist) in enumerate(rides):
        ry = rl_y - 8*mm - i * 9*mm
        draw_rounded_rect(x + 4*mm, ry, w - 8*mm, 7*mm, r=2*mm, fill=ASPHALT, stroke=SIDEWALK, stroke_width=0.2)
        c.setFont("Helvetica-Bold", 4)
        c.setFillColor(TEXT_PRIMARY)
        c.drawString(x + 7*mm, ry + 3*mm, platform)
        c.setFont("Helvetica-Bold", 4)
        c.setFillColor(NEON_MINT)
        c.drawRightString(x + w - 7*mm, ry + 3*mm, fare)
        c.setFont("Helvetica", 3)
        c.setFillColor(TEXT_MUTED)
        c.drawString(x + 20*mm, ry + 3*mm, dist)

    # Bottom nav
    nav_y = y + 3*mm
    draw_rounded_rect(x + 2*mm, nav_y, w - 4*mm, 10*mm, r=0, fill=ASPHALT)
    nav_items = [("Map", False), ("Dash", False), ("Earn", True), ("Set", False)]
    nw = (w - 4*mm) / len(nav_items)
    for i, (label, active) in enumerate(nav_items):
        nix = x + 2*mm + i * nw
        clr = NEON_MINT if active else TEXT_MUTED
        if active:
            c.setFillColor(NEON_MINT)
            c.rect(nix + 4*mm, nav_y + 8.5*mm, nw - 8*mm, 1*mm, fill=1, stroke=0)
        c.setFont("Helvetica-Bold" if active else "Helvetica", 3.5)
        c.setFillColor(clr)
        c.drawCentredString(nix + nw/2, nav_y + 2.5*mm, label)


def page_dashboard_earnings():
    c.setFillColor(HexColor('#FAFAFA'))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    draw_page_header("Core Screens", "Dashboard & Earnings", 7)

    y = H - 28*mm

    # Dashboard
    draw_section_title("Dashboard Screen", y)
    y -= 6*mm
    c.setFont("Helvetica", 7)
    c.setFillColor(LIGHT_TEXT2)
    c.drawString(MARGIN + 6*mm, y, "Daily stats, AI assistant chat, quick actions grid")

    y -= 4*mm
    phone_x = MARGIN + 8*mm
    sx, sy, sw, sh = draw_phone_frame(phone_x, y - 130*mm, label="Dashboard")
    draw_dashboard_wireframe(sx, sy, sw, sh)

    ann_x = phone_x + 70*mm
    draw_annotation(ann_x, y - 10*mm, "Stats cards: rides, earnings, online %",
                    arrow_to=(phone_x + 35*mm, y - 18*mm), color=NEON_MINT)
    draw_annotation(ann_x, y - 18*mm, "3-tier AI chat (Gemini + LLM + KB)",
                    arrow_to=(phone_x + 35*mm, y - 42*mm), color=CYBER_CYAN)
    draw_annotation(ann_x, y - 26*mm, "Quick action tiles: Fuel, Maps, Safety...",
                    arrow_to=(phone_x + 35*mm, y - 72*mm), color=ELECTRIC_AMBER)

    # Earnings
    y2 = y - 145*mm
    draw_section_title("Earnings Screen", y2)
    y2 -= 6*mm
    c.setFont("Helvetica", 7)
    c.setFillColor(LIGHT_TEXT2)
    c.drawString(MARGIN + 6*mm, y2, "Income tracking with charts, period filters, ride history log")

    y2 -= 4*mm
    sx2, sy2, sw2, sh2 = draw_phone_frame(phone_x, y2 - 130*mm, label="Earnings")
    draw_earnings_wireframe(sx2, sy2, sw2, sh2)

    ann_x2 = phone_x + 70*mm
    draw_annotation(ann_x2, y2 - 10*mm, "Total earnings card with neon border",
                    arrow_to=(phone_x + 35*mm, y2 - 18*mm), color=NEON_MINT)
    draw_annotation(ann_x2, y2 - 18*mm, "Period filter: Today / Week / Month",
                    arrow_to=(phone_x + 35*mm, y2 - 30*mm), color=CYBER_CYAN)
    draw_annotation(ann_x2, y2 - 26*mm, "Bar chart: daily earnings breakdown",
                    arrow_to=(phone_x + 35*mm, y2 - 50*mm), color=ELECTRIC_AMBER)
    draw_annotation(ann_x2, y2 - 34*mm, "Ride log with platform, fare, distance",
                    arrow_to=(phone_x + 35*mm, y2 - 78*mm), color=TEXT_MUTED)

    c.showPage()


# ════════════════════════════════════════
# PAGE 8: SETTINGS + VOICE COMMANDS
# ════════════════════════════════════════
def draw_settings_wireframe(x, y, w, h):
    hdr_y = y + h - 14*mm
    c.setFont("Helvetica-Bold", 6)
    c.setFillColor(SIGNAL_WHITE)
    c.drawCentredString(x + w/2, hdr_y, "Settings")

    # Profile section
    py = hdr_y - 12*mm
    draw_rounded_rect(x + 4*mm, py, w - 8*mm, 10*mm, r=2*mm, fill=ASPHALT, stroke=SIDEWALK, stroke_width=0.3)
    draw_circle(x + 10*mm, py + 5*mm, 3*mm, fill=NEON_MINT)
    c.setFont("Helvetica-Bold", 4.5)
    c.setFillColor(TEXT_PRIMARY)
    c.drawString(x + 15*mm, py + 6*mm, "James Earl")
    c.setFont("Helvetica", 3.5)
    c.setFillColor(TEXT_MUTED)
    c.drawString(x + 15*mm, py + 2.5*mm, "Rider since 2026")

    # Vehicle section
    vy = py - 10*mm
    c.setFont("Helvetica-Bold", 4.5)
    c.setFillColor(TEXT_MUTED)
    c.drawString(x + 4*mm, vy, "VEHICLE")

    vehicle_items = [("Fuel Price", "P 68.50/L"), ("Km per Liter", "35 km/L"), ("Hourly Target", "P 100/hr")]
    for i, (label, value) in enumerate(vehicle_items):
        iy = vy - 7*mm - i * 8*mm
        draw_rounded_rect(x + 4*mm, iy, w - 8*mm, 6*mm, r=1.5*mm, fill=ASPHALT, stroke=SIDEWALK, stroke_width=0.2)
        c.setFont("Helvetica", 3.5)
        c.setFillColor(TEXT_SECONDARY)
        c.drawString(x + 7*mm, iy + 2*mm, label)
        c.setFont("Helvetica-Bold", 3.5)
        c.setFillColor(NEON_MINT)
        c.drawRightString(x + w - 7*mm, iy + 2*mm, value)

    # App section
    ay = vy - 7*mm - 3 * 8*mm - 4*mm
    c.setFont("Helvetica-Bold", 4.5)
    c.setFillColor(TEXT_MUTED)
    c.drawString(x + 4*mm, ay, "APP")

    app_items = [("Theme", "Dark"), ("AI Model", "Qwen 0.5B"), ("Offline Maps", "Metro Manila")]
    for i, (label, value) in enumerate(app_items):
        iy = ay - 7*mm - i * 8*mm
        draw_rounded_rect(x + 4*mm, iy, w - 8*mm, 6*mm, r=1.5*mm, fill=ASPHALT, stroke=SIDEWALK, stroke_width=0.2)
        c.setFont("Helvetica", 3.5)
        c.setFillColor(TEXT_SECONDARY)
        c.drawString(x + 7*mm, iy + 2*mm, label)
        c.setFont("Helvetica-Bold", 3.5)
        c.setFillColor(CYBER_CYAN)
        c.drawRightString(x + w - 7*mm, iy + 2*mm, value)

    # Version at bottom
    c.setFont("Helvetica", 3.5)
    c.setFillColor(TEXT_DISABLED)
    c.drawCentredString(x + w/2, y + 16*mm, "Arangkada AI v0.05")

    # Bottom nav
    nav_y = y + 3*mm
    draw_rounded_rect(x + 2*mm, nav_y, w - 4*mm, 10*mm, r=0, fill=ASPHALT)
    nav_items = [("Map", False), ("Dash", False), ("Earn", False), ("Set", True)]
    nw = (w - 4*mm) / len(nav_items)
    for i, (label, active) in enumerate(nav_items):
        nix = x + 2*mm + i * nw
        clr = NEON_MINT if active else TEXT_MUTED
        if active:
            c.setFillColor(NEON_MINT)
            c.rect(nix + 4*mm, nav_y + 8.5*mm, nw - 8*mm, 1*mm, fill=1, stroke=0)
        c.setFont("Helvetica-Bold" if active else "Helvetica", 3.5)
        c.setFillColor(clr)
        c.drawCentredString(nix + nw/2, nav_y + 2.5*mm, label)


def draw_voice_wireframe(x, y, w, h):
    # Dark overlay on map
    c.saveState()
    c.setStrokeColor(HexColor('#1E1E1E'))
    c.setLineWidth(0.2)
    for mx in range(int(x + 3*mm), int(x + w - 3*mm), int(3*mm)):
        c.line(mx, y + 3*mm, mx, y + h - 3*mm)
    for my in range(int(y + 3*mm), int(y + h - 3*mm), int(3*mm)):
        c.line(x + 3*mm, my, x + w - 3*mm, my)
    c.restoreState()

    # Semi-transparent overlay
    c.saveState()
    c.setFillColor(Color(0.05, 0.05, 0.05, 0.6))
    c.rect(x + 2*mm, y + 2*mm, w - 4*mm, h - 4*mm, fill=1, stroke=0)
    c.restoreState()

    # Transcript bubble above mic
    trans_y = y + h * 0.4
    draw_rounded_rect(x + 6*mm, trans_y, w - 12*mm, 10*mm, r=3*mm, fill=ASPHALT, stroke=CYBER_CYAN, stroke_width=0.5)
    c.setFont("Helvetica", 4.5)
    c.setFillColor(SIGNAL_WHITE)
    c.drawCentredString(x + w/2, trans_y + 5*mm, '"navigate to SM North EDSA"')
    c.setFont("Helvetica", 3.5)
    c.setFillColor(NEON_MINT)
    c.drawCentredString(x + w/2, trans_y + 1.5*mm, "Setting destination...")

    # Pulsing mic button (large)
    mic_cx = x + w/2
    mic_cy = y + h * 0.25

    # Pulse rings
    for i in range(3):
        ri = 8*mm + i * 4*mm
        alpha = 0.2 - i * 0.06
        c.saveState()
        c.setFillColor(Color(0, 0.9, 1, alpha))
        c.circle(mic_cx, mic_cy, ri, fill=1, stroke=0)
        c.restoreState()

    draw_circle(mic_cx, mic_cy, 7*mm, fill=CYBER_CYAN, stroke=white, stroke_width=0.5)
    c.setFont("Helvetica-Bold", 8)
    c.setFillColor(MIDNIGHT)
    c.drawCentredString(mic_cx, mic_cy - 2.5*mm, "MIC")

    # State indicator
    c.setFont("Helvetica-Bold", 4)
    c.setFillColor(NEON_MINT)
    c.drawCentredString(mic_cx, mic_cy - 12*mm, "LISTENING...")

    # Command hints
    hints_y = y + 8*mm
    c.setFont("Helvetica", 3.5)
    c.setFillColor(TEXT_MUTED)
    hints = ['"papunta sa..."', '"log ride Grab 150"', '"report lubak"', '"earnings today"']
    c.drawCentredString(x + w/2, hints_y + 3*mm, "Try saying:")
    c.drawCentredString(x + w/2, hints_y - 1*mm, "  |  ".join(hints[:2]))


def page_settings_voice():
    c.setFillColor(HexColor('#FAFAFA'))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    draw_page_header("Utility Screens", "Settings & Voice Commands", 8)

    y = H - 28*mm

    # Settings
    draw_section_title("Settings Screen", y)
    y -= 6*mm
    c.setFont("Helvetica", 7)
    c.setFillColor(LIGHT_TEXT2)
    c.drawString(MARGIN + 6*mm, y, "Profile, vehicle config, theme toggle, AI model, offline maps")

    y -= 4*mm
    phone_x = MARGIN + 8*mm
    sx, sy, sw, sh = draw_phone_frame(phone_x, y - 130*mm, label="Settings")
    draw_settings_wireframe(sx, sy, sw, sh)

    ann_x = phone_x + 70*mm
    draw_annotation(ann_x, y - 10*mm, "User profile card with avatar",
                    arrow_to=(phone_x + 35*mm, y - 18*mm), color=NEON_MINT)
    draw_annotation(ann_x, y - 18*mm, "Vehicle settings: fuel price, km/L",
                    arrow_to=(phone_x + 35*mm, y - 38*mm), color=ELECTRIC_AMBER)
    draw_annotation(ann_x, y - 26*mm, "App settings: theme, AI, offline",
                    arrow_to=(phone_x + 35*mm, y - 68*mm), color=CYBER_CYAN)
    draw_annotation(ann_x, y - 34*mm, "Dark/Light theme toggle",
                    color=TEXT_MUTED)

    # Voice Commands
    y2 = y - 145*mm
    draw_section_title("Voice Command Overlay", y2)
    y2 -= 6*mm
    c.setFont("Helvetica", 7)
    c.setFillColor(LIGHT_TEXT2)
    c.drawString(MARGIN + 6*mm, y2, "Hands-free control — speech-to-text with animated pulsing mic")

    y2 -= 4*mm
    sx2, sy2, sw2, sh2 = draw_phone_frame(phone_x, y2 - 130*mm, label="Voice Command (Active)")
    draw_voice_wireframe(sx2, sy2, sw2, sh2)

    ann_x2 = phone_x + 70*mm
    draw_annotation(ann_x2, y2 - 10*mm, "Live transcript with recognition",
                    arrow_to=(phone_x + 35*mm, y2 - 62*mm), color=CYBER_CYAN)
    draw_annotation(ann_x2, y2 - 18*mm, "Pulsing mic with neon glow rings",
                    arrow_to=(phone_x + 35*mm, y2 - 85*mm), color=NEON_MINT)
    draw_annotation(ann_x2, y2 - 26*mm, "States: idle / listening / processing / error",
                    color=ELECTRIC_AMBER)
    draw_annotation(ann_x2, y2 - 34*mm, "Supported commands:",
                    color=TEXT_MUTED)
    draw_annotation(ann_x2, y2 - 40*mm, '  "navigate to..." / "papunta sa..."',
                    color=NEON_MINT)
    draw_annotation(ann_x2, y2 - 46*mm, '  "log ride [platform] [amount]"',
                    color=NEON_MINT)
    draw_annotation(ann_x2, y2 - 52*mm, '  "report [hazard]" / "baha" / "lubak"',
                    color=ELECTRIC_AMBER)
    draw_annotation(ann_x2, y2 - 58*mm, '  "earnings today" / "kita ko"',
                    color=CYBER_CYAN)

    c.showPage()


# ════════════════════════════════════════
# PAGE 9: USER FLOW DIAGRAM
# ════════════════════════════════════════
def page_user_flow():
    c.setFillColor(HexColor('#FAFAFA'))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    draw_page_header("Information Architecture", "User Flow & Navigation Map", 9)

    y = H - 28*mm
    draw_section_title("App Navigation Flow", y)

    y -= 8*mm
    c.setFont("Helvetica", 7)
    c.setFillColor(LIGHT_TEXT2)
    c.drawString(MARGIN + 6*mm, y, "Complete screen navigation architecture — arrows show user flow between screens")

    # Flow diagram
    def draw_flow_box(x, y, label, color=NEON_MINT, w=30*mm, h=10*mm):
        draw_rounded_rect(x, y, w, h, r=2*mm, fill=MIDNIGHT, stroke=color, stroke_width=0.8)
        c.setFont("Helvetica-Bold", 6)
        c.setFillColor(color)
        c.drawCentredString(x + w/2, y + h/2 - 2, label)

    def draw_arrow(x1, y1, x2, y2, color=TEXT_MUTED):
        c.saveState()
        c.setStrokeColor(color)
        c.setLineWidth(0.5)
        c.line(x1, y1, x2, y2)
        # Arrowhead
        angle = math.atan2(y2 - y1, x2 - x1)
        ax1 = x2 - 2*mm * math.cos(angle - 0.4)
        ay1 = y2 - 2*mm * math.sin(angle - 0.4)
        ax2 = x2 - 2*mm * math.cos(angle + 0.4)
        ay2 = y2 - 2*mm * math.sin(angle + 0.4)
        c.setFillColor(color)
        p = c.beginPath()
        p.moveTo(x2, y2)
        p.lineTo(ax1, ay1)
        p.lineTo(ax2, ay2)
        p.close()
        c.drawPath(p, fill=1, stroke=0)
        c.restoreState()

    # ── Layout the flow ──
    center_x = W / 2
    bw = 32*mm
    bh = 10*mm

    # Row 1: Splash
    splash_x = center_x - bw/2
    splash_y = y - 18*mm
    draw_flow_box(splash_x, splash_y, "Splash Screen", NEON_MINT, bw, bh)

    # Row 2: Main Shell
    shell_y = splash_y - 22*mm
    draw_flow_box(center_x - bw/2, shell_y, "Main Shell", CYBER_CYAN, bw, bh)
    draw_arrow(center_x, splash_y, center_x, shell_y + bh, NEON_MINT)

    # Row 3: Bottom nav tabs (4 screens)
    tab_y = shell_y - 24*mm
    tabs = [
        ("Home / Map", NEON_MINT),
        ("Dashboard", CYBER_CYAN),
        ("Earnings", ELECTRIC_AMBER),
        ("Settings", TEXT_SECONDARY),
    ]
    tab_w = 28*mm
    total = len(tabs) * tab_w + (len(tabs) - 1) * 5*mm
    tab_start_x = (W - total) / 2

    tab_positions = []
    for i, (label, color) in enumerate(tabs):
        tx = tab_start_x + i * (tab_w + 5*mm)
        draw_flow_box(tx, tab_y, label, color, tab_w, bh)
        tab_positions.append((tx, tab_y))
        # Arrow from shell
        draw_arrow(center_x, shell_y, tx + tab_w/2, tab_y + bh, color)

    # Row 4: Screens accessible from Home
    home_x = tab_positions[0][0]
    home_cx = home_x + tab_w/2

    row4_y = tab_y - 26*mm
    home_screens = [
        ("Search", NEON_MINT),
        ("Fare Estimator", ELECTRIC_AMBER),
        ("Hazard Report", HAZARD_RED),
        ("Voice Command", CYBER_CYAN),
    ]
    hs_w = 28*mm
    hs_total = len(home_screens) * hs_w + (len(home_screens) - 1) * 5*mm
    hs_start = (W - hs_total) / 2

    hs_positions = []
    for i, (label, color) in enumerate(home_screens):
        hx = hs_start + i * (hs_w + 5*mm)
        draw_flow_box(hx, row4_y, label, color, hs_w, bh)
        hs_positions.append((hx, row4_y))
        draw_arrow(home_cx, tab_y, hx + hs_w/2, row4_y + bh, color)

    # Row 5: Navigation (from Search + Fare)
    nav_y = row4_y - 26*mm
    nav_x = center_x - bw/2
    draw_flow_box(nav_x, nav_y, "Navigation", NEON_MINT, bw, bh)

    # Arrow from Search → Navigation
    search_cx = hs_positions[0][0] + hs_w/2
    draw_arrow(search_cx, row4_y, nav_x + bw/2, nav_y + bh, NEON_MINT)

    # Arrow from Fare → Navigation
    fare_cx = hs_positions[1][0] + hs_w/2
    draw_arrow(fare_cx, row4_y, nav_x + bw/2, nav_y + bh, ELECTRIC_AMBER)

    # Row 4b: Dashboard sub-screens
    dash_x = tab_positions[1][0]
    dash_cx = dash_x + tab_w/2

    row4b_y = row4_y - 52*mm
    dash_screens = [
        ("AI Assistant", CYBER_CYAN),
        ("Fuel Calculator", ELECTRIC_AMBER),
        ("Offline Maps", NEON_MINT),
        ("Safety Tips", HAZARD_RED),
    ]
    ds_w = 28*mm
    ds_total = len(dash_screens) * ds_w + (len(dash_screens) - 1) * 5*mm
    ds_start = (W - ds_total) / 2

    for i, (label, color) in enumerate(dash_screens):
        dx = ds_start + i * (ds_w + 5*mm)
        draw_flow_box(dx, row4b_y, label, color, ds_w, bh)
        draw_arrow(dash_cx, tab_y, dx + ds_w/2, row4b_y + bh, color)

    # Arrived screen from Navigation
    arrived_y = nav_y - 24*mm
    draw_flow_box(center_x - bw/2, arrived_y, "Arrived!", NEON_MINT, bw, bh)
    draw_arrow(center_x, nav_y, center_x, arrived_y + bh, NEON_MINT)

    # Legend
    leg_y = arrived_y - 30*mm
    draw_section_title("Legend", leg_y, color=TEXT_MUTED)
    leg_y -= 10*mm

    legend_items = [
        (NEON_MINT, "Primary navigation flow"),
        (CYBER_CYAN, "Information / AI screens"),
        (ELECTRIC_AMBER, "Financial / utility tools"),
        (HAZARD_RED, "Safety / hazard features"),
        (TEXT_SECONDARY, "Configuration"),
    ]
    lx = MARGIN + 10*mm
    for color, label in legend_items:
        draw_rounded_rect(lx, leg_y, 5*mm, 3*mm, r=1*mm, fill=color)
        c.setFont("Helvetica", 7)
        c.setFillColor(LIGHT_TEXT)
        c.drawString(lx + 8*mm, leg_y, label)
        lx += 35*mm

    c.showPage()


# ════════════════════════════════════════
# PAGE 10: COMPONENT LIBRARY
# ════════════════════════════════════════
def page_components():
    c.setFillColor(HexColor('#FAFAFA'))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    draw_page_header("Component Library", "Reusable UI Elements", 10)

    y = H - 28*mm
    draw_section_title("Buttons", y)

    # Primary button
    y -= 12*mm
    draw_rounded_rect(MARGIN + 6*mm, y, 50*mm, 8*mm, r=2*mm, fill=NEON_MINT)
    c.setFont("Helvetica-Bold", 6)
    c.setFillColor(MIDNIGHT)
    c.drawCentredString(MARGIN + 31*mm, y + 2.5*mm, "START NAVIGATION")
    c.setFont("Helvetica", 6)
    c.setFillColor(LIGHT_TEXT2)
    c.drawString(MARGIN + 62*mm, y + 2.5*mm, "Primary CTA — Neon Mint fill, Midnight text")

    # Secondary button
    y -= 12*mm
    draw_rounded_rect(MARGIN + 6*mm, y, 50*mm, 8*mm, r=2*mm, fill=ASPHALT, stroke=NEON_MINT, stroke_width=0.5)
    c.setFont("Helvetica-Bold", 6)
    c.setFillColor(NEON_MINT)
    c.drawCentredString(MARGIN + 31*mm, y + 2.5*mm, "NAVIGATE HERE")
    c.setFont("Helvetica", 6)
    c.setFillColor(LIGHT_TEXT2)
    c.drawString(MARGIN + 62*mm, y + 2.5*mm, "Secondary — Asphalt fill, Neon border + text")

    # Warning button
    y -= 12*mm
    draw_rounded_rect(MARGIN + 6*mm, y, 50*mm, 8*mm, r=2*mm, fill=ELECTRIC_AMBER)
    c.setFont("Helvetica-Bold", 6)
    c.setFillColor(MIDNIGHT)
    c.drawCentredString(MARGIN + 31*mm, y + 2.5*mm, "REPORT HAZARD")
    c.setFont("Helvetica", 6)
    c.setFillColor(LIGHT_TEXT2)
    c.drawString(MARGIN + 62*mm, y + 2.5*mm, "Warning CTA — Electric Amber fill")

    # Cards section
    y -= 18*mm
    draw_section_title("Cards", y, ELECTRIC_AMBER)

    # Info card
    y -= 14*mm
    draw_rounded_rect(MARGIN + 6*mm, y, 70*mm, 14*mm, r=3*mm, fill=MIDNIGHT, stroke=SIDEWALK, stroke_width=0.5)
    c.setFont("Helvetica-Bold", 6)
    c.setFillColor(CYBER_CYAN)
    c.drawString(MARGIN + 10*mm, y + 9*mm, "TRIP DETAILS")
    c.setFont("Helvetica", 5.5)
    c.setFillColor(TEXT_SECONDARY)
    c.drawString(MARGIN + 10*mm, y + 5*mm, "Distance: 18.2 km  |  Time: 45 min")
    c.setFillColor(TEXT_MUTED)
    c.drawString(MARGIN + 10*mm, y + 1.5*mm, "With traffic buffer: ~59 min")

    c.setFont("Helvetica", 6)
    c.setFillColor(LIGHT_TEXT2)
    c.drawString(MARGIN + 82*mm, y + 7*mm, "Info Card — Midnight bg, Sidewalk border")
    c.drawString(MARGIN + 82*mm, y + 2*mm, "Section title in accent color")

    # Verdict card
    y -= 18*mm
    draw_rounded_rect(MARGIN + 6*mm, y, 70*mm, 14*mm, r=3*mm, fill=HexColor('#0D1A12'), stroke=NEON_MINT, stroke_width=0.8)
    c.setFont("Helvetica-Bold", 10)
    c.setFillColor(NEON_MINT)
    c.drawCentredString(MARGIN + 41*mm, y + 6.5*mm, "SULIT!")
    c.setFont("Helvetica", 5)
    c.setFillColor(TEXT_SECONDARY)
    c.drawCentredString(MARGIN + 41*mm, y + 2*mm, "Net: P114  |  P116/hr")

    c.setFont("Helvetica", 6)
    c.setFillColor(LIGHT_TEXT2)
    c.drawString(MARGIN + 82*mm, y + 7*mm, "Verdict Card — Green glow border")
    c.drawString(MARGIN + 82*mm, y + 2*mm, "3 states: SULIT / PUWEDE NA / LUGI")

    # Badges section
    y -= 20*mm
    draw_section_title("Badges & Chips", y, CYBER_CYAN)

    y -= 12*mm
    bx = MARGIN + 6*mm

    # Status badges
    badges = [
        ("ONLINE", NEON_MINT), ("OFFLINE", HAZARD_RED), ("CACHED", ELECTRIC_AMBER),
        ("NAV", NEON_MINT), ("FLOOD RISK", HAZARD_RED),
    ]
    for label, color in badges:
        bw = c.stringWidth(label, "Helvetica-Bold", 5.5) + 5*mm
        draw_rounded_rect(bx, y, bw, 5*mm, r=2*mm, fill=Color(color.red, color.green, color.blue, 0.15), stroke=color, stroke_width=0.3)
        c.setFont("Helvetica-Bold", 5.5)
        c.setFillColor(color)
        c.drawCentredString(bx + bw/2, y + 1.5*mm, label)
        bx += bw + 3*mm

    # POI chips
    y -= 12*mm
    bx = MARGIN + 6*mm
    poi_chips = ["Cafe", "Gas Station", "Bank", "Restaurant", "Pharmacy"]
    for chip in poi_chips:
        cw = c.stringWidth(chip, "Helvetica", 5.5) + 6*mm
        draw_rounded_rect(bx, y, cw, 5*mm, r=2.5*mm, fill=MIDNIGHT, stroke=SIDEWALK, stroke_width=0.3)
        c.setFont("Helvetica", 5.5)
        c.setFillColor(TEXT_SECONDARY)
        c.drawCentredString(bx + cw/2, y + 1.5*mm, chip)
        bx += cw + 2*mm

    # Input fields
    y -= 18*mm
    draw_section_title("Input Fields", y, HAZARD_RED)

    # Search input
    y -= 12*mm
    draw_rounded_rect(MARGIN + 6*mm, y, 70*mm, 8*mm, r=2*mm, fill=MIDNIGHT, stroke=SIDEWALK, stroke_width=0.5)
    c.setFont("Helvetica", 5.5)
    c.setFillColor(TEXT_MUTED)
    c.drawString(MARGIN + 10*mm, y + 2.5*mm, "Saan ka pupunta, rider?")
    c.setFont("Helvetica", 6)
    c.setFillColor(LIGHT_TEXT2)
    c.drawString(MARGIN + 82*mm, y + 2.5*mm, "Search bar — placeholder in Tagalog")

    # Active input
    y -= 12*mm
    draw_rounded_rect(MARGIN + 6*mm, y, 70*mm, 8*mm, r=2*mm, fill=MIDNIGHT, stroke=NEON_MINT, stroke_width=0.8)
    c.setFont("Helvetica", 5.5)
    c.setFillColor(NEON_MINT)
    c.drawString(MARGIN + 10*mm, y + 2.5*mm, "Current Location")
    c.setFont("Helvetica", 6)
    c.setFillColor(LIGHT_TEXT2)
    c.drawString(MARGIN + 82*mm, y + 2.5*mm, "Active state — Neon Mint border")

    # Navigation elements
    y -= 18*mm
    draw_section_title("Navigation", y, NEON_MINT)

    # Bottom nav bar
    y -= 14*mm
    draw_rounded_rect(MARGIN + 6*mm, y, 130*mm, 12*mm, r=0, fill=MIDNIGHT, stroke=SIDEWALK, stroke_width=0.3)
    nav_items = [("Map", True), ("Dashboard", False), ("Earnings", False), ("Settings", False)]
    nw = 130*mm / 4
    for i, (label, active) in enumerate(nav_items):
        nix = MARGIN + 6*mm + i * nw
        clr = NEON_MINT if active else TEXT_MUTED
        if active:
            c.setFillColor(NEON_MINT)
            c.rect(nix + 8*mm, y + 10*mm, nw - 16*mm, 1.5*mm, fill=1, stroke=0)
        c.setFont("Helvetica-Bold" if active else "Helvetica", 6)
        c.setFillColor(clr)
        c.drawCentredString(nix + nw/2, y + 3*mm, label)

    c.setFont("Helvetica", 6)
    c.setFillColor(LIGHT_TEXT2)
    c.drawString(MARGIN + 6*mm, y - 6*mm, "Bottom Navigation — 4 tabs with active indicator bar, Neon Mint highlight")

    # FAB buttons
    y -= 22*mm
    draw_section_title("Floating Action Buttons", y, ELECTRIC_AMBER)
    y -= 12*mm

    fab_types = [
        ("Calculator", ELECTRIC_AMBER, "Fare Estimator"),
        ("Hazard", ELECTRIC_AMBER, "Report Hazard"),
        ("Location", NEON_MINT, "My Location"),
        ("Mic", CYBER_CYAN, "Voice Command"),
    ]
    fx = MARGIN + 6*mm
    for icon_label, color, desc in fab_types:
        draw_rounded_rect(fx, y, 8*mm, 8*mm, r=2*mm, fill=MIDNIGHT, stroke=color, stroke_width=0.5)
        c.setFont("Helvetica-Bold", 4)
        c.setFillColor(color)
        c.drawCentredString(fx + 4*mm, y + 2.5*mm, icon_label[:3].upper())

        c.setFont("Helvetica", 5.5)
        c.setFillColor(LIGHT_TEXT)
        c.drawString(fx + 10*mm, y + 4*mm, icon_label)
        c.setFillColor(LIGHT_TEXT2)
        c.drawString(fx + 10*mm, y + 0.5*mm, desc)
        fx += 42*mm

    # Map markers
    y -= 18*mm
    draw_section_title("Map Markers", y, CYBER_CYAN)
    y -= 12*mm

    markers = [
        ("Rider", NEON_MINT, "Current position"),
        ("Destination", HAZARD_RED, "Target pin"),
        ("Flood (Ankle)", CYBER_CYAN, "Severity 1"),
        ("Flood (Knee)", HexColor('#2196F3'), "Severity 2"),
        ("Flood (Deep)", HexColor('#1565C0'), "Severity 3"),
    ]
    mx = MARGIN + 6*mm
    for label, color, desc in markers:
        draw_circle(mx + 4*mm, y + 4*mm, 3*mm, fill=color, stroke=white, stroke_width=0.5)
        c.setFont("Helvetica-Bold", 5.5)
        c.setFillColor(LIGHT_TEXT)
        c.drawString(mx + 10*mm, y + 4*mm, label)
        c.setFont("Helvetica", 5)
        c.setFillColor(LIGHT_TEXT2)
        c.drawString(mx + 10*mm, y + 0.5*mm, desc)
        mx += 32*mm

    c.showPage()


# ════════════════════════════════════════
# GENERATE ALL PAGES
# ════════════════════════════════════════
page_cover()
page_toc()
page_design_system()
page_splash_home()
page_search_nav()
page_fare_hazard()
page_dashboard_earnings()
page_settings_voice()
page_user_flow()
page_components()

c.save()
print(f"Generated: {OUT}")
print(f"Pages: 10")
