#!/usr/bin/env python3
"""Arangkada AI — Portfolio-Ready UI/UX Showcase PDF with Real Screenshots"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white, black, Color
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
import os

W, H = A4
SCREENSHOTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'screenshots')
OUTPUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Arangkada_AI_Portfolio.pdf')

# Colors
MIDNIGHT = HexColor('#0D0D0D')
ASPHALT = HexColor('#181818')
NEON_MINT = HexColor('#00FF94')
CYBER_CYAN = HexColor('#00E5FF')
ELECTRIC_AMBER = HexColor('#FFB300')
HAZARD_RED = HexColor('#FF3D3D')
LIGHT_BG = HexColor('#FAFAFA')
LIGHT_CARD = HexColor('#FFFFFF')
DARK_TEXT = HexColor('#1A1A1A')
MEDIUM_TEXT = HexColor('#555555')
LIGHT_TEXT = HexColor('#999999')
ACCENT_BG = HexColor('#F0FFF8')


def draw_page_number(c, page_num, total):
    c.setFont('Helvetica', 8)
    c.setFillColor(LIGHT_TEXT)
    c.drawCentredString(W / 2, 15 * mm, f'{page_num} / {total}')


def draw_header_bar(c):
    c.setFillColor(MIDNIGHT)
    c.rect(0, H - 18 * mm, W, 18 * mm, fill=1, stroke=0)
    c.setFont('Helvetica-Bold', 9)
    c.setFillColor(NEON_MINT)
    c.drawString(20 * mm, H - 12 * mm, 'ARANGKADA AI')
    c.setFont('Helvetica', 7)
    c.setFillColor(HexColor('#888888'))
    c.drawRightString(W - 20 * mm, H - 12 * mm, 'UI/UX Design Portfolio  |  v0.05')


def draw_phone_frame(c, x, y, img_path, width=55 * mm, height=110 * mm):
    """Draw a phone mockup frame with screenshot inside."""
    radius = 4 * mm
    border = 1.5

    c.saveState()
    # Drop shadow
    c.setFillColor(Color(0, 0, 0, alpha=0.08))
    c.roundRect(x + 2, y - 2, width, height, radius, fill=1, stroke=0)

    # Phone border
    c.setStrokeColor(HexColor('#333333'))
    c.setLineWidth(border)
    c.setFillColor(MIDNIGHT)
    c.roundRect(x, y, width, height, radius, fill=1, stroke=1)

    # Notch
    notch_w = 18 * mm
    notch_h = 3 * mm
    notch_x = x + (width - notch_w) / 2
    notch_y = y + height - 5 * mm
    c.setFillColor(black)
    c.roundRect(notch_x, notch_y, notch_w, notch_h, 1.5 * mm, fill=1, stroke=0)

    # Screenshot image
    if os.path.exists(img_path):
        padding = 2 * mm
        img_x = x + padding
        img_y = y + padding
        img_w = width - 2 * padding
        img_h = height - 2 * padding - 3 * mm
        try:
            img = ImageReader(img_path)
            c.drawImage(img, img_x, img_y, img_w, img_h, preserveAspectRatio=True, anchor='c')
        except Exception:
            c.setFillColor(HexColor('#222222'))
            c.rect(img_x, img_y, img_w, img_h, fill=1, stroke=0)
            c.setFillColor(HAZARD_RED)
            c.setFont('Helvetica', 7)
            c.drawCentredString(x + width / 2, y + height / 2, 'Image not found')

    c.restoreState()


def draw_label(c, x, y, text, color=NEON_MINT):
    """Draw a small colored label chip."""
    c.setFont('Helvetica-Bold', 6)
    tw = c.stringWidth(text, 'Helvetica-Bold', 6) + 6 * mm
    c.setFillColor(Color(color.red, color.green, color.blue, alpha=0.15))
    c.roundRect(x, y, tw, 5 * mm, 2 * mm, fill=1, stroke=0)
    c.setFillColor(color)
    c.drawString(x + 3 * mm, y + 1.5 * mm, text)


def draw_feature_bullet(c, x, y, text, icon_color=NEON_MINT):
    """Draw a feature bullet point."""
    c.setFillColor(icon_color)
    c.circle(x + 1.5 * mm, y + 1.5 * mm, 1.2 * mm, fill=1, stroke=0)
    c.setFont('Helvetica', 8)
    c.setFillColor(DARK_TEXT)
    c.drawString(x + 5 * mm, y, text)


# ── PAGE 1: Cover ──
def page_cover(c):
    # Full dark background
    c.setFillColor(MIDNIGHT)
    c.rect(0, 0, W, H, fill=1, stroke=0)

    # Gradient accent bar at top
    for i in range(40):
        alpha = 0.3 - (i * 0.007)
        c.setFillColor(Color(0, 1, 0.58, alpha=max(alpha, 0)))
        c.rect(0, H - (i + 1) * 2 * mm, W, 2 * mm, fill=1, stroke=0)

    # App icon circle
    cx, cy = W / 2, H - 120 * mm
    c.setFillColor(Color(0, 1, 0.58, alpha=0.1))
    c.circle(cx, cy, 30 * mm, fill=1, stroke=0)
    c.setStrokeColor(NEON_MINT)
    c.setLineWidth(2)
    c.circle(cx, cy, 30 * mm, fill=0, stroke=1)

    c.setFont('Helvetica-Bold', 36)
    c.setFillColor(NEON_MINT)
    c.drawCentredString(cx, cy - 5 * mm, 'A')

    # Title
    c.setFont('Helvetica-Bold', 32)
    c.setFillColor(white)
    c.drawCentredString(W / 2, H - 175 * mm, 'ARANGKADA AI')

    c.setFont('Helvetica', 12)
    c.setFillColor(HexColor('#888888'))
    c.drawCentredString(W / 2, H - 185 * mm, 'AI-Powered Rider Navigation App')

    # Divider
    c.setStrokeColor(NEON_MINT)
    c.setLineWidth(0.5)
    c.line(W / 2 - 30 * mm, H - 195 * mm, W / 2 + 30 * mm, H - 195 * mm)

    # Details
    details = [
        ('Platform', 'Flutter (iOS & Android)'),
        ('Design System', 'Malate Street Style'),
        ('Version', 'v0.05'),
        ('Status', 'Active Development'),
    ]
    y = H - 210 * mm
    for label, value in details:
        c.setFont('Helvetica', 9)
        c.setFillColor(HexColor('#666666'))
        c.drawRightString(W / 2 - 5 * mm, y, label)
        c.setFont('Helvetica-Bold', 9)
        c.setFillColor(white)
        c.drawString(W / 2 + 5 * mm, y, value)
        y -= 7 * mm

    # Bottom
    c.setFont('Helvetica', 8)
    c.setFillColor(HexColor('#444444'))
    c.drawCentredString(W / 2, 25 * mm, 'UI/UX Design Portfolio  |  June 2026')
    c.drawCentredString(W / 2, 18 * mm, 'James Earl Medrano')


# ── PAGE 2: Design System ──
def page_design_system(c):
    c.setFillColor(LIGHT_BG)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    draw_header_bar(c)

    y = H - 35 * mm
    c.setFont('Helvetica-Bold', 20)
    c.setFillColor(DARK_TEXT)
    c.drawString(20 * mm, y, 'Design System')
    c.setFont('Helvetica', 9)
    c.setFillColor(MEDIUM_TEXT)
    c.drawString(20 * mm, y - 7 * mm, 'Malate Street Style  —  inspired by Manila\'s urban night aesthetic')

    # Color Palette
    y -= 22 * mm
    c.setFont('Helvetica-Bold', 11)
    c.setFillColor(DARK_TEXT)
    c.drawString(20 * mm, y, 'Color Palette')

    colors = [
        ('Neon Mint', '#00FF94', NEON_MINT, 'Primary / Success'),
        ('Cyber Cyan', '#00E5FF', CYBER_CYAN, 'Navigation / Links'),
        ('Electric Amber', '#FFB300', ELECTRIC_AMBER, 'Warnings / Fare'),
        ('Hazard Red', '#FF3D3D', HAZARD_RED, 'Danger / SOS'),
        ('Midnight', '#0D0D0D', MIDNIGHT, 'Background'),
        ('Asphalt', '#181818', ASPHALT, 'Cards / Surfaces'),
    ]

    y -= 8 * mm
    col_w = (W - 40 * mm) / 3
    for i, (name, hex_val, color, usage) in enumerate(colors):
        col = i % 3
        row = i // 3
        cx = 20 * mm + col * col_w
        cy = y - row * 28 * mm

        # Color swatch
        c.setFillColor(color)
        c.roundRect(cx, cy - 14 * mm, col_w - 5 * mm, 14 * mm, 2 * mm, fill=1, stroke=0)

        # Border for dark colors
        if hex_val in ('#0D0D0D', '#181818'):
            c.setStrokeColor(HexColor('#CCCCCC'))
            c.setLineWidth(0.5)
            c.roundRect(cx, cy - 14 * mm, col_w - 5 * mm, 14 * mm, 2 * mm, fill=0, stroke=1)

        c.setFont('Helvetica-Bold', 8)
        text_col = white if hex_val in ('#0D0D0D', '#181818', '#FF3D3D') else DARK_TEXT
        c.setFillColor(text_col)
        c.drawString(cx + 3 * mm, cy - 6 * mm, name)
        c.setFont('Helvetica', 7)
        c.drawString(cx + 3 * mm, cy - 10 * mm, hex_val)

        c.setFont('Helvetica', 7)
        c.setFillColor(MEDIUM_TEXT)
        c.drawString(cx, cy - 19 * mm, usage)

    # Typography
    y -= 70 * mm
    c.setFont('Helvetica-Bold', 11)
    c.setFillColor(DARK_TEXT)
    c.drawString(20 * mm, y, 'Typography')

    typo = [
        ('Headline Large', 'Helvetica-Bold', 24, 'Screen titles, hero text'),
        ('Headline Small', 'Helvetica-Bold', 16, 'Section headers, stats'),
        ('Body Medium', 'Helvetica', 12, 'Content, descriptions'),
        ('Label Large', 'Helvetica-Bold', 10, 'Buttons, nav labels'),
        ('Label Small', 'Helvetica', 8, 'Captions, metadata'),
    ]

    y -= 5 * mm
    for name, font, size, usage in typo:
        y -= 10 * mm
        c.setFont(font, min(size, 14))
        c.setFillColor(DARK_TEXT)
        c.drawString(20 * mm, y, name)
        c.setFont('Helvetica', 7)
        c.setFillColor(LIGHT_TEXT)
        c.drawString(100 * mm, y, f'{font}  {size}pt')
        c.setFillColor(MEDIUM_TEXT)
        c.drawString(145 * mm, y, usage)

    # UI Principles
    y -= 20 * mm
    c.setFont('Helvetica-Bold', 11)
    c.setFillColor(DARK_TEXT)
    c.drawString(20 * mm, y, 'Design Principles')

    principles = [
        ('Rider-First', 'Large touch targets, one-hand operation, glanceable info'),
        ('Offline-Ready', 'SQLite cache, graceful degradation, CACHED badges'),
        ('Filipino Context', 'Taglish UI, peso currency, local POI categories'),
        ('Safety-Aware', 'Flood alerts, SOS button, rest reminders, voice commands'),
    ]

    y -= 3 * mm
    for title, desc in principles:
        y -= 9 * mm
        c.setFont('Helvetica-Bold', 8)
        c.setFillColor(NEON_MINT)
        c.drawString(24 * mm, y, title)
        c.setFont('Helvetica', 8)
        c.setFillColor(MEDIUM_TEXT)
        c.drawString(60 * mm, y, desc)

    draw_page_number(c, 2, 12)


# ── PAGE 3: Home / Map Screen ──
def page_home(c):
    c.setFillColor(LIGHT_BG)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    draw_header_bar(c)

    y = H - 35 * mm
    c.setFont('Helvetica-Bold', 20)
    c.setFillColor(DARK_TEXT)
    c.drawString(20 * mm, y, 'Home Screen')
    c.setFont('Helvetica', 9)
    c.setFillColor(MEDIUM_TEXT)
    c.drawString(20 * mm, y - 7 * mm, 'Full-screen Mapbox map with real-time weather, POI search, and quick actions')

    # Phone frame with screenshot
    phone_x = 20 * mm
    phone_y = y - 155 * mm
    draw_phone_frame(c, phone_x, phone_y,
                     os.path.join(SCREENSHOTS_DIR, '01_home.png'),
                     width=65 * mm, height=130 * mm)

    # Feature annotations on the right
    ann_x = 95 * mm
    ann_y = y - 25 * mm

    annotations = [
        ('Search Bar', '"Saan ka pupunta, rider?" — location search\nwith autocomplete via Mapbox API', CYBER_CYAN),
        ('Weather Widget', 'Live conditions from Open-Meteo API.\nShows temp, sky, rain indicator.\nBorder turns cyan when raining.', CYBER_CYAN),
        ('POI Chips', 'Quick-filter nearby places: Cafe,\nRestaurant, Gas Station, Bank', NEON_MINT),
        ('Interactive Map', 'Mapbox GL with custom dark style.\nPOI markers, flood zones, route polylines.', NEON_MINT),
        ('Quick Action FABs', 'Calculator (Fare Estimator),\nHazard Report, My Location', ELECTRIC_AMBER),
        ('Voice FAB', 'Hands-free voice commands.\nSpeech-to-text with Filipino support.', CYBER_CYAN),
        ('Start Ride Bar', 'One-tap ride logging.\nPlatform selection + auto tracking.', NEON_MINT),
        ('Bottom Navigation', 'Map | Dashboard | Earnings | Settings\nNeon mint active indicator.', NEON_MINT),
    ]

    for title, desc, color in annotations:
        draw_label(c, ann_x, ann_y, title, color)
        ann_y -= 6 * mm
        for line in desc.split('\n'):
            c.setFont('Helvetica', 7)
            c.setFillColor(MEDIUM_TEXT)
            c.drawString(ann_x + 2 * mm, ann_y, line)
            ann_y -= 4 * mm
        ann_y -= 3 * mm

    draw_page_number(c, 3, 12)


# ── PAGE 4: Dashboard ──
def page_dashboard(c):
    c.setFillColor(LIGHT_BG)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    draw_header_bar(c)

    y = H - 35 * mm
    c.setFont('Helvetica-Bold', 20)
    c.setFillColor(DARK_TEXT)
    c.drawString(20 * mm, y, 'Dashboard')
    c.setFont('Helvetica', 9)
    c.setFillColor(MEDIUM_TEXT)
    c.drawString(20 * mm, y - 7 * mm, 'Daily performance overview, weekly trends, and quick access to all features')

    phone_x = 20 * mm
    phone_y = y - 155 * mm
    draw_phone_frame(c, phone_x, phone_y,
                     os.path.join(SCREENSHOTS_DIR, '02_dashboard.png'),
                     width=65 * mm, height=130 * mm)

    ann_x = 95 * mm
    ann_y = y - 25 * mm

    annotations = [
        ("Today's Performance", 'Net Profit, Rides count, Time spent.\nGross, Fuel cost, Distance breakdown.', NEON_MINT),
        ('Quick Access Grid', '4 feature shortcuts: Fuel Calculator,\nBooking Hotspots, Rider Safety,\nAI Assistant — each with themed icon.', ELECTRIC_AMBER),
        ('This Week Stats', 'Earnings, Fuel Cost, Distance, Rides.\nWeekly bar chart with day labels.\nHighlights current day in green.', CYBER_CYAN),
        ('Recent Rides', 'Scrollable ride history.\nShows platform, amount, distance.', NEON_MINT),
    ]

    for title, desc, color in annotations:
        draw_label(c, ann_x, ann_y, title, color)
        ann_y -= 6 * mm
        for line in desc.split('\n'):
            c.setFont('Helvetica', 7)
            c.setFillColor(MEDIUM_TEXT)
            c.drawString(ann_x + 2 * mm, ann_y, line)
            ann_y -= 4 * mm
        ann_y -= 5 * mm

    draw_page_number(c, 4, 12)


# ── PAGE 5: Earnings ──
def page_earnings(c):
    c.setFillColor(LIGHT_BG)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    draw_header_bar(c)

    y = H - 35 * mm
    c.setFont('Helvetica-Bold', 20)
    c.setFillColor(DARK_TEXT)
    c.drawString(20 * mm, y, 'Earnings')
    c.setFont('Helvetica', 9)
    c.setFillColor(MEDIUM_TEXT)
    c.drawString(20 * mm, y - 7 * mm, 'Track income, fuel costs, and net profit with visual breakdowns')

    phone_x = 20 * mm
    phone_y = y - 155 * mm
    draw_phone_frame(c, phone_x, phone_y,
                     os.path.join(SCREENSHOTS_DIR, '03_earnings.png'),
                     width=65 * mm, height=130 * mm)

    ann_x = 95 * mm
    ann_y = y - 25 * mm

    annotations = [
        ('Period Selector', 'Today / This Week / This Month tabs.\nInstant data refresh on switch.', CYBER_CYAN),
        ('Net Profit Card', 'Large hero number showing net earnings.\nColor-coded: green positive, red negative.', NEON_MINT),
        ('Breakdown Stats', 'Gross earnings, fuel costs, total rides,\ntotal distance — all in one glance.', ELECTRIC_AMBER),
        ('Ride Log', 'Detailed per-ride entries.\nPlatform, amount, distance, timestamp.\nSwipe to delete.', NEON_MINT),
    ]

    for title, desc, color in annotations:
        draw_label(c, ann_x, ann_y, title, color)
        ann_y -= 6 * mm
        for line in desc.split('\n'):
            c.setFont('Helvetica', 7)
            c.setFillColor(MEDIUM_TEXT)
            c.drawString(ann_x + 2 * mm, ann_y, line)
            ann_y -= 4 * mm
        ann_y -= 5 * mm

    draw_page_number(c, 5, 12)


# ── PAGE 6: Settings ──
def page_settings(c):
    c.setFillColor(LIGHT_BG)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    draw_header_bar(c)

    y = H - 35 * mm
    c.setFont('Helvetica-Bold', 20)
    c.setFillColor(DARK_TEXT)
    c.drawString(20 * mm, y, 'Settings')
    c.setFont('Helvetica', 9)
    c.setFillColor(MEDIUM_TEXT)
    c.drawString(20 * mm, y - 7 * mm, 'Vehicle config, fuel tracking, offline maps, and feature preferences')

    phone_x = 20 * mm
    phone_y = y - 155 * mm
    draw_phone_frame(c, phone_x, phone_y,
                     os.path.join(SCREENSHOTS_DIR, '04_settings.png'),
                     width=65 * mm, height=130 * mm)

    ann_x = 95 * mm
    ann_y = y - 25 * mm

    annotations = [
        ('Vehicle Section', 'Gas price per liter, fuel efficiency (km/L).\nPersisted to SQLite for fare calculations.', ELECTRIC_AMBER),
        ('Feature Tiles', 'Fare Estimator, Fuel Calculator,\nAI Assistant, Offline Maps —\neach opens its dedicated screen.', NEON_MINT),
        ('Offline Maps', 'Download map regions for offline use.\nCritical for areas with poor signal.', CYBER_CYAN),
        ('Data Management', 'Export ride data, clear cache,\nreset settings. Version info at bottom.', LIGHT_TEXT),
    ]

    for title, desc, color in annotations:
        draw_label(c, ann_x, ann_y, title, color)
        ann_y -= 6 * mm
        for line in desc.split('\n'):
            c.setFont('Helvetica', 7)
            c.setFillColor(MEDIUM_TEXT)
            c.drawString(ann_x + 2 * mm, ann_y, line)
            ann_y -= 4 * mm
        ann_y -= 5 * mm

    draw_page_number(c, 6, 12)


# ── PAGE 7: Search ──
def page_search(c):
    c.setFillColor(LIGHT_BG)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    draw_header_bar(c)

    y = H - 35 * mm
    c.setFont('Helvetica-Bold', 20)
    c.setFillColor(DARK_TEXT)
    c.drawString(20 * mm, y, 'Search & Fare Estimator')
    c.setFont('Helvetica', 9)
    c.setFillColor(MEDIUM_TEXT)
    c.drawString(20 * mm, y - 7 * mm, 'Find destinations and calculate trip costs before accepting bookings')

    # Two phones side by side
    phone_w = 52 * mm
    phone_h = 105 * mm

    draw_phone_frame(c, 18 * mm, y - 145 * mm,
                     os.path.join(SCREENSHOTS_DIR, '05_search.png'),
                     width=phone_w, height=phone_h)

    draw_phone_frame(c, 78 * mm, y - 145 * mm,
                     os.path.join(SCREENSHOTS_DIR, '06_fare_estimator.png'),
                     width=phone_w, height=phone_h)

    # Labels under phones
    c.setFont('Helvetica-Bold', 8)
    c.setFillColor(DARK_TEXT)
    c.drawCentredString(18 * mm + phone_w / 2, y - 150 * mm, 'Location Search')
    c.drawCentredString(78 * mm + phone_w / 2, y - 150 * mm, 'Fare Estimator')

    # Annotations
    ann_x = 138 * mm
    ann_y = y - 25 * mm

    annotations = [
        ('Mapbox Geocoding', 'Real-time autocomplete search.\nFilipino place names supported.', CYBER_CYAN),
        ('Recent & Favorites', 'Quick access to saved locations.\nPersisted in SQLite offline.', NEON_MINT),
        ('Fare Calculator', 'Set pickup + destination.\nAuto-fetches OSRM route.', ELECTRIC_AMBER),
        ('Trip Worth Verdict', 'SULIT / PUWEDE NA / LUGI\nbased on fuel cost vs fare.\nHelps riders decide before accepting.', HAZARD_RED),
        ('Navigate Button', 'Jump straight to turn-by-turn\nnavigation with the route loaded.', CYBER_CYAN),
    ]

    for title, desc, color in annotations:
        draw_label(c, ann_x, ann_y, title, color)
        ann_y -= 6 * mm
        for line in desc.split('\n'):
            c.setFont('Helvetica', 7)
            c.setFillColor(MEDIUM_TEXT)
            c.drawString(ann_x + 2 * mm, ann_y, line)
            ann_y -= 4 * mm
        ann_y -= 3 * mm

    draw_page_number(c, 7, 12)


# ── PAGE 8: Hazard Report ──
def page_hazard(c):
    c.setFillColor(LIGHT_BG)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    draw_header_bar(c)

    y = H - 35 * mm
    c.setFont('Helvetica-Bold', 20)
    c.setFillColor(DARK_TEXT)
    c.drawString(20 * mm, y, 'Hazard Reporting')
    c.setFont('Helvetica', 9)
    c.setFillColor(MEDIUM_TEXT)
    c.drawString(20 * mm, y - 7 * mm, 'Crowd-sourced road hazards  —  one-tap reporting, works offline')

    phone_x = 20 * mm
    phone_y = y - 155 * mm
    draw_phone_frame(c, phone_x, phone_y,
                     os.path.join(SCREENSHOTS_DIR, '07_hazard_report.png'),
                     width=65 * mm, height=130 * mm)

    ann_x = 95 * mm
    ann_y = y - 25 * mm

    annotations = [
        ('8 Hazard Types', 'LUBAK (Pothole), BAHA BABAW (Ankle Flood),\nBAHA TUHOD (Knee Flood), BAHA LUBOG\n(Impassable), CHECKPOINT, AKSIDENTE,\nSARADO (Road Closure), GAWA (Construction)', HAZARD_RED),
        ('One-Tap Report', 'Select type, auto-attaches GPS location.\nSaves offline, syncs when connected.', NEON_MINT),
        ('Flood Severity', '3 flood levels with distinct icons.\nColor-coded blue markers on map.\nAuto-expires after 6 hours.', CYBER_CYAN),
        ('Map Integration', 'Reports appear as markers on home map.\nNavigation warns of hazards on route.\nVoice alerts: "Baha tuhod reported ahead!"', ELECTRIC_AMBER),
    ]

    for title, desc, color in annotations:
        draw_label(c, ann_x, ann_y, title, color)
        ann_y -= 6 * mm
        for line in desc.split('\n'):
            c.setFont('Helvetica', 7)
            c.setFillColor(MEDIUM_TEXT)
            c.drawString(ann_x + 2 * mm, ann_y, line)
            ann_y -= 4 * mm
        ann_y -= 4 * mm

    draw_page_number(c, 8, 12)


# ── PAGE 9: Fuel Calculator + Hotspots ──
def page_fuel_hotspots(c):
    c.setFillColor(LIGHT_BG)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    draw_header_bar(c)

    y = H - 35 * mm
    c.setFont('Helvetica-Bold', 20)
    c.setFillColor(DARK_TEXT)
    c.drawString(20 * mm, y, 'Fuel Calculator & Hotspots')
    c.setFont('Helvetica', 9)
    c.setFillColor(MEDIUM_TEXT)
    c.drawString(20 * mm, y - 7 * mm, 'Optimize fuel costs and discover the best pickup spots in your area')

    phone_w = 52 * mm
    phone_h = 105 * mm

    draw_phone_frame(c, 18 * mm, y - 145 * mm,
                     os.path.join(SCREENSHOTS_DIR, '08_fuel_calculator.png'),
                     width=phone_w, height=phone_h)

    draw_phone_frame(c, 78 * mm, y - 145 * mm,
                     os.path.join(SCREENSHOTS_DIR, '09_hotspots.png'),
                     width=phone_w, height=phone_h)

    c.setFont('Helvetica-Bold', 8)
    c.setFillColor(DARK_TEXT)
    c.drawCentredString(18 * mm + phone_w / 2, y - 150 * mm, 'Fuel Calculator')
    c.drawCentredString(78 * mm + phone_w / 2, y - 150 * mm, 'Booking Hotspots')

    ann_x = 138 * mm
    ann_y = y - 25 * mm

    annotations = [
        ('Quick Distance', 'Preset 5/10/15/20/30km chips.\nOr enter custom trip distance.', NEON_MINT),
        ('Trip Details', 'Gas price (P/L), fuel efficiency (km/L).\nPulls defaults from Settings.', ELECTRIC_AMBER),
        ('Fuel Estimate', 'Calculates liters needed, total cost.\nRoute cost with fare comparison.', NEON_MINT),
        ('Ride Hotspots', 'Analyzes ride history to find\nbest pickup locations by time/day.', CYBER_CYAN),
        ('Time Filters', 'Morning / Midday / Afternoon.\nDay-of-week selector.\nData-driven recommendations.', ELECTRIC_AMBER),
    ]

    for title, desc, color in annotations:
        draw_label(c, ann_x, ann_y, title, color)
        ann_y -= 6 * mm
        for line in desc.split('\n'):
            c.setFont('Helvetica', 7)
            c.setFillColor(MEDIUM_TEXT)
            c.drawString(ann_x + 2 * mm, ann_y, line)
            ann_y -= 4 * mm
        ann_y -= 3 * mm

    draw_page_number(c, 9, 12)


# ── PAGE 10: Rider Safety ──
def page_safety(c):
    c.setFillColor(LIGHT_BG)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    draw_header_bar(c)

    y = H - 35 * mm
    c.setFont('Helvetica-Bold', 20)
    c.setFillColor(DARK_TEXT)
    c.drawString(20 * mm, y, 'Rider Safety')
    c.setFont('Helvetica', 9)
    c.setFillColor(MEDIUM_TEXT)
    c.drawString(20 * mm, y - 7 * mm, 'Emergency SOS, contact management, fatigue monitoring, and safety education')

    phone_x = 20 * mm
    phone_y = y - 155 * mm
    draw_phone_frame(c, phone_x, phone_y,
                     os.path.join(SCREENSHOTS_DIR, '10_rider_safety.png'),
                     width=65 * mm, height=130 * mm)

    ann_x = 95 * mm
    ann_y = y - 25 * mm

    annotations = [
        ('SOS Emergency', 'Large red SOS button at top.\nTap to copy emergency SMS with GPS.\nShows current coordinates in real-time.', HAZARD_RED),
        ('Emergency Contacts', 'Save up to 3 emergency contacts.\nLong-press to delete.\nUsed for SOS message recipients.', ELECTRIC_AMBER),
        ('Ride Timer', 'Tracks continuous riding time.\n"Looking good" / fatigue warning.\nReminder: 15-min break every 2 hours.', NEON_MINT),
        ('Safety Tips', 'Rotating rider safety advice.\nHelmet reminders, road rules,\nweather precautions in Taglish.', CYBER_CYAN),
    ]

    for title, desc, color in annotations:
        draw_label(c, ann_x, ann_y, title, color)
        ann_y -= 6 * mm
        for line in desc.split('\n'):
            c.setFont('Helvetica', 7)
            c.setFillColor(MEDIUM_TEXT)
            c.drawString(ann_x + 2 * mm, ann_y, line)
            ann_y -= 4 * mm
        ann_y -= 4 * mm

    draw_page_number(c, 10, 12)


# ── PAGE 11: AI Assistant ──
def page_ai_assistant(c):
    c.setFillColor(LIGHT_BG)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    draw_header_bar(c)

    y = H - 35 * mm
    c.setFont('Helvetica-Bold', 20)
    c.setFillColor(DARK_TEXT)
    c.drawString(20 * mm, y, 'AI Assistant')
    c.setFont('Helvetica', 9)
    c.setFillColor(MEDIUM_TEXT)
    c.drawString(20 * mm, y - 7 * mm, '3-tier AI with offline knowledge base, Taglish support, and voice input')

    phone_x = 20 * mm
    phone_y = y - 155 * mm
    draw_phone_frame(c, phone_x, phone_y,
                     os.path.join(SCREENSHOTS_DIR, '11_ai_assistant.png'),
                     width=65 * mm, height=130 * mm)

    ann_x = 95 * mm
    ann_y = y - 25 * mm

    annotations = [
        ('3-Tier AI System', 'Tier 1: Gemini API (online, smart)\nTier 2: Local LLM fallback\nTier 3: Offline Knowledge Base (100+ topics)', NEON_MINT),
        ('OFFLINE Badge', 'Shows current AI tier status.\nGreen = online, Yellow = local,\nCyan = knowledge base only.', CYBER_CYAN),
        ('Quick Prompts', 'Pre-built chips: "Magkano kita ko?",\n"EDSA motor ban?", "Emergency"\nContextual, rider-relevant queries.', ELECTRIC_AMBER),
        ('Voice Input', 'Mic button for hands-free queries.\nSpeech-to-text with Filipino locale.\nResponse read back via TTS.', CYBER_CYAN),
        ('Chat Interface', 'Conversational UI with message bubbles.\nMarkdown rendering for formatted\nresponses. Persistent chat history.', NEON_MINT),
    ]

    for title, desc, color in annotations:
        draw_label(c, ann_x, ann_y, title, color)
        ann_y -= 6 * mm
        for line in desc.split('\n'):
            c.setFont('Helvetica', 7)
            c.setFillColor(MEDIUM_TEXT)
            c.drawString(ann_x + 2 * mm, ann_y, line)
            ann_y -= 4 * mm
        ann_y -= 3 * mm

    draw_page_number(c, 11, 12)


# ── PAGE 12: Tech Stack & Architecture ──
def page_tech(c):
    c.setFillColor(LIGHT_BG)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    draw_header_bar(c)

    y = H - 35 * mm
    c.setFont('Helvetica-Bold', 20)
    c.setFillColor(DARK_TEXT)
    c.drawString(20 * mm, y, 'Technical Architecture')
    c.setFont('Helvetica', 9)
    c.setFillColor(MEDIUM_TEXT)
    c.drawString(20 * mm, y - 7 * mm, '63 Dart files  |  ~14,500 LOC  |  15 screens  |  10 widgets')

    # Tech stack card
    y -= 20 * mm
    card_h = 55 * mm
    c.setFillColor(LIGHT_CARD)
    c.setStrokeColor(HexColor('#E0E0E0'))
    c.setLineWidth(0.5)
    c.roundRect(20 * mm, y - card_h, W - 40 * mm, card_h, 3 * mm, fill=1, stroke=1)

    c.setFont('Helvetica-Bold', 10)
    c.setFillColor(DARK_TEXT)
    c.drawString(28 * mm, y - 8 * mm, 'Tech Stack')

    stack = [
        ('Framework', 'Flutter 3.x (Dart)', NEON_MINT),
        ('State Mgmt', 'Provider / ChangeNotifier', CYBER_CYAN),
        ('Maps', 'Mapbox GL + flutter_map', NEON_MINT),
        ('Routing', 'OSRM (Open Source Routing Machine)', ELECTRIC_AMBER),
        ('Database', 'SQLite via sqflite (offline-first)', CYBER_CYAN),
        ('Weather', 'Open-Meteo API (free, no key)', NEON_MINT),
        ('AI', 'Gemini API + Local LLM + Knowledge Base', ELECTRIC_AMBER),
        ('Voice', 'speech_to_text + flutter_tts', CYBER_CYAN),
        ('Geocoding', 'Mapbox Search API', NEON_MINT),
    ]

    sy = y - 15 * mm
    col2_x = 28 * mm + 82 * mm
    for i, (label, value, color) in enumerate(stack):
        col = i % 2
        row = i // 2
        sx = 28 * mm if col == 0 else col2_x
        ssy = sy - row * 8 * mm

        c.setFillColor(color)
        c.circle(sx + 1.5 * mm, ssy + 1.5 * mm, 1 * mm, fill=1, stroke=0)
        c.setFont('Helvetica-Bold', 7)
        c.setFillColor(DARK_TEXT)
        c.drawString(sx + 5 * mm, ssy, label)
        c.setFont('Helvetica', 7)
        c.setFillColor(MEDIUM_TEXT)
        c.drawString(sx + 30 * mm, ssy, value)

    # Architecture card
    y -= card_h + 12 * mm
    card_h2 = 50 * mm
    c.setFillColor(LIGHT_CARD)
    c.roundRect(20 * mm, y - card_h2, W - 40 * mm, card_h2, 3 * mm, fill=1, stroke=1)

    c.setFont('Helvetica-Bold', 10)
    c.setFillColor(DARK_TEXT)
    c.drawString(28 * mm, y - 8 * mm, 'App Architecture')

    layers = [
        ('UI Layer', '15 Screens + 10 Custom Widgets', NEON_MINT),
        ('State Layer', 'Provider-based ChangeNotifiers', CYBER_CYAN),
        ('Service Layer', 'MapboxService, WeatherService, FareCalculator, VoiceCommand', ELECTRIC_AMBER),
        ('Data Layer', 'SQLite (LocalDatabase), SharedPreferences', NEON_MINT),
        ('Network Layer', 'Mapbox API, OSRM, Open-Meteo, Gemini', CYBER_CYAN),
    ]

    ly = y - 16 * mm
    for label, desc, color in layers:
        c.setFillColor(color)
        c.roundRect(28 * mm, ly - 1 * mm, 3 * mm, 6 * mm, 1 * mm, fill=1, stroke=0)
        c.setFont('Helvetica-Bold', 8)
        c.setFillColor(DARK_TEXT)
        c.drawString(34 * mm, ly, label)
        c.setFont('Helvetica', 7)
        c.setFillColor(MEDIUM_TEXT)
        c.drawString(65 * mm, ly, desc)
        ly -= 8 * mm

    # Key features summary
    y -= card_h2 + 12 * mm
    card_h3 = 60 * mm
    c.setFillColor(MIDNIGHT)
    c.roundRect(20 * mm, y - card_h3, W - 40 * mm, card_h3, 3 * mm, fill=1, stroke=0)

    c.setFont('Helvetica-Bold', 10)
    c.setFillColor(NEON_MINT)
    c.drawString(28 * mm, y - 8 * mm, 'Key Features Summary')

    features = [
        'Real-time navigation with Mapbox GL and OSRM routing',
        'AI-powered assistant with 3-tier offline fallback',
        'Crowd-sourced hazard and flood reporting system',
        'Voice commands for hands-free operation while riding',
        'Fare estimator with SULIT/PUWEDE/LUGI verdict',
        'Weather alerts with flood risk detection',
        'Ride logging with earnings tracking and analytics',
        'SOS emergency system with GPS location sharing',
        'Booking hotspot analysis based on ride history',
        'Complete offline functionality with SQLite caching',
    ]

    fy = y - 16 * mm
    for feat in features:
        c.setFillColor(NEON_MINT)
        c.circle(30 * mm, fy + 1 * mm, 0.8 * mm, fill=1, stroke=0)
        c.setFont('Helvetica', 7.5)
        c.setFillColor(HexColor('#CCCCCC'))
        c.drawString(34 * mm, fy, feat)
        fy -= 5 * mm

    # Footer
    c.setFont('Helvetica', 8)
    c.setFillColor(LIGHT_TEXT)
    c.drawCentredString(W / 2, 22 * mm, 'Designed & Developed by James Earl Medrano  |  June 2026')
    c.setFont('Helvetica-Bold', 9)
    c.setFillColor(NEON_MINT)
    c.drawCentredString(W / 2, 15 * mm, 'github.com/youngNwis31/arangkada-ai')

    draw_page_number(c, 12, 12)


# ── GENERATE PDF ──
def main():
    c = canvas.Canvas(OUTPUT, pagesize=A4)
    c.setTitle('Arangkada AI — UI/UX Design Portfolio')
    c.setAuthor('James Earl Medrano')
    c.setSubject('Flutter Rider Navigation App — Portfolio Showcase')

    pages = [
        page_cover,
        page_design_system,
        page_home,
        page_dashboard,
        page_earnings,
        page_settings,
        page_search,
        page_hazard,
        page_fuel_hotspots,
        page_safety,
        page_ai_assistant,
        page_tech,
    ]

    for i, page_fn in enumerate(pages):
        page_fn(c)
        if i < len(pages) - 1:
            c.showPage()

    c.save()
    size = os.path.getsize(OUTPUT)
    print(f'Generated: {OUTPUT}')
    print(f'Size: {size / 1024:.0f} KB  |  {len(pages)} pages')


if __name__ == '__main__':
    main()
