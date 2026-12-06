# Builds the whole site from this one content file, so English and German cannot drift apart.
# Run:  python build.py
# It writes index.html, de/index.html, one page per project (projects/ and de/projects/)
# and the two privacy pages. Do not edit those HTML files by hand: this script overwrites them.
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent
SIZES = json.loads((ROOT / "imgsizes.json").read_text(encoding="utf-8"))
VERSION = "5"  # raise after changing site.css or site.js, so visitors get the new files

EMAIL = "nazahsananupom@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/n-ahsan-anupom"
CV = ("cv/Anupom_CV_EN.pdf", "cv/Anupom_Lebenslauf_DE.pdf")
NAME = "A R M Nazmul Ahsan Anupom"

# ----------------------------------------------------------------------------------------------
# Skills. Every project lists the keys it proves; the skills table on the home page is built
# from those lists.
# ----------------------------------------------------------------------------------------------
SKILLS = [
    ("design", ("Mechanical design and mechanisms", "Konstruktion und Mechanismen"),
     ("From a requirement to a working mechanism, usually reusing what the machine already has.",
      "Von der Anforderung zum funktionierenden Mechanismus, möglichst mit dem, was die Maschine schon mitbringt.")),
    ("prod", ("Design for production", "Fertigungsgerechte Konstruktion"),
     ("Sheet metal, plastic and foam parts designed for how they are made, with drawings, BoMs and assembly instructions.",
      "Blech-, Kunststoff- und Schaumteile passend zum Fertigungsverfahren, mit Zeichnungen, Stücklisten und Montageanleitungen.")),
    ("sim", ("Simulation and calculation", "Simulation und Berechnung"),
     ("Designs backed by numbers: FEA in ANSYS, force analysis, machine parameters, drop tests.",
      "Konstruktionen mit Zahlen belegt: FEM in ANSYS, Kraftanalysen, Maschinenparameter, Falltests.")),
    ("solve", ("Problem solving and coordination", "Fehleranalyse und Koordination"),
     ("Root causes found, teams and sites coordinated, models carried through to production handover.",
      "Fehlerursachen finden, Teams und Standorte koordinieren, Modelle bis zur Serienübergabe begleiten.")),
]

GROUPS = {
    "walton": (("Industry", "Industrie"), "Walton Hi-Tech Industries PLC", ("2023 to 2025", "2023 bis 2025")),
    "intern": (("Internship", "Praktikum"), "project Automation & Consulting GmbH", ("2019", "2019")),
    "uni": (("University", "Studium"), ("Rhine-Waal University of Applied Sciences", "Hochschule Rhein-Waal"), ("2018", "2018")),
}

# ----------------------------------------------------------------------------------------------
# Projects, in the order they appear. Each becomes its own page.
# Text pairs are (English, German). "did" is a list of bullet points.
# ----------------------------------------------------------------------------------------------
PROJECTS = [
    {
        "id": "cassette-unit", "label": ("Cassette air conditioner", "Kassetten-Klimagerät"), "group": "walton", "tags": ["design", "prod", "sim"],
        "thumb": "hexacomb-exploded",
        "title": ("Ceiling cassette air conditioner: design changes for mass production",
                  "Kassetten-Klimagerät: Konstruktionsänderungen für die Serienfertigung"),
        "short": ("Sheet metal and plastic changes for new market requirements, each one proven by drop test.",
                  "Blech- und Kunststoffänderungen für neue Marktanforderungen, jede durch Falltest abgesichert."),
        "role": ("R&D mechanical engineer, responsible for the sheet metal and plastic parts",
                 "Entwicklungsingenieur (R&D), verantwortlich für Blech- und Kunststoffteile"),
        "tools": ("3D/2D CAD, Trumpf TruPunch and TruBend, injection-moulded and thermoformed plastics, drop testing",
                  "3D/2D-CAD, Trumpf TruPunch und TruBend, Kunststoff-Spritzguss und Tiefziehen, Falltests"),
        "problem": ("The base design of this light commercial cassette unit came from my predecessors. Market requirements "
                    "and technical developments kept changing, so the sheet metal and plastic parts had to change with them, "
                    "without disturbing mass production.",
                    "Die Grundkonstruktion dieses Kassettengeräts stammte von meinen Vorgängern. Marktanforderungen und "
                    "technische Entwicklungen änderten sich laufend, also mussten Blech- und Kunststoffteile mitziehen, "
                    "ohne die Serienfertigung zu stören."),
        "did": [
            ("Changed sheet metal and plastic parts for new requirements, designed for die tooling and for Trumpf TruPunch and TruBend.",
             "Blech- und Kunststoffteile für neue Anforderungen geändert, ausgelegt für Werkzeuge sowie Trumpf TruPunch und TruBend."),
            ("Ran a drop test after every major change to confirm the reliability of the unit.",
             "Nach jeder größeren Änderung einen Falltest durchgeführt, um die Zuverlässigkeit des Geräts zu bestätigen."),
            ("Started a cost-reduction project that reduces the sheet metal thickness of the indoor and outdoor units. It was still in progress when I left.",
             "Ein Kostensenkungsprojekt zur Reduzierung der Blechdicken von Innen- und Außengeräten gestartet. Es lief noch, als ich das Unternehmen verließ."),
        ],
        "result": ("Every major change went into production with its reliability confirmed by drop test.",
                   "Jede größere Änderung ging mit per Falltest bestätigter Zuverlässigkeit in die Serie."),
        "figs": [
            ("hexacomb-exploded", ("Exploded view of the cassette unit", "Explosionsdarstellung des Kassettengeräts")),
            ("cassette-casing", ("Sheet metal casing", "Blechgehäuse")),
            ("cassette-water-pan", ("Thermoformed PS water pan", "Tiefgezogene Wasserwanne aus PS")),
            ("cassette-air-ring", ("Moulded plastic air guide", "Luftführung aus Kunststoff (Spritzguss)")),
        ],
    },
    {
        "id": "outdoor-unit", "label": ("Outdoor unit", "Außengerät"), "group": "walton", "tags": ["prod", "design", "solve"],
        "thumb": "outdoor-unit",
        "title": ("Outdoor unit: sheet metal structure and pilot production",
                  "Außengerät: Blechstruktur und Pilotfertigung"),
        "short": ("Sheet metal panels and pipe routing, then assembly instructions written from the pilot run.",
                  "Blechteile und Rohrführung, dann Montageanleitungen aus der Pilotfertigung."),
        "role": ("Designed the parts and wrote the production documents myself",
                 "Teile und Fertigungsunterlagen vollständig selbst erstellt"),
        "tools": ("3D/2D CAD, Trumpf TruPunch and TruBend, BoM, assembly instructions",
                  "3D/2D-CAD, Trumpf TruPunch und TruBend, Stückliste, Montageanleitung"),
        "problem": ("The outdoor unit needed sheet metal parts that can be punched and bent in series, a pipe routing that fits, "
                    "and documents detailed enough for the production line to assemble it without the designer standing next to them.",
                    "Das Außengerät brauchte Blechteile, die sich in Serie stanzen und biegen lassen, eine passende Rohrführung und "
                    "Unterlagen, mit denen die Fertigung das Gerät ohne den Konstrukteur montieren kann."),
        "did": [
            ("Designed the sheet metal panels for Trumpf TruPunch and TruBend.",
             "Die Blechteile für Trumpf TruPunch und TruBend konstruiert."),
            ("Designed the copper pipe routing.", "Die Kupferrohrführung konstruiert."),
            ("Ran a pilot production session and used it to write detailed assembly instructions for mass production.",
             "Eine Pilotfertigung durchgeführt und daraus detaillierte Montageanleitungen für die Serienfertigung erstellt."),
            ("Prepared the bills of materials.", "Die Stücklisten erstellt."),
        ],
        "result": ("A unit ready for mass production, with assembly instructions tested on the pilot line.",
                   "Ein serienreifes Gerät mit Montageanleitungen, die in der Pilotfertigung erprobt wurden."),
        "figs": [
            ("outdoor-unit", ("The finished outdoor unit", "Das fertige Außengerät")),
            ("outdoor-partition", ("Sheet metal partition panel", "Trennblech")),
            ("outdoor-back-panel", ("Sheet metal mounting plate", "Montageplatte aus Blech")),
            ("outdoor-control-cover", ("Panel with display window and vents", "Blech mit Displayfenster und Lüftungsschlitzen")),
            ("outdoor-side-panel", ("Vertical sheet metal panel", "Senkrechtes Blechteil")),
            ("outdoor-pipes", ("Copper pipe routing", "Kupferrohrführung")),
            ("pilot-production", ("Pilot production: wiring the control box", "Pilotfertigung: Verdrahtung des Schaltkastens")),
        ],
    },
    {
        "id": "packaging", "label": ("Modular packaging", "Modulare Verpackung"), "group": "walton", "tags": ["prod", "design", "solve"],
        "thumb": "packaging-range",
        "title": ("Modular protective packaging for the air conditioner range",
                  "Modulare Schutzverpackung für die Klimagerätereihe"),
        "short": ("The first standard packaging: one modular foam set for every model, and no more transport damage to indoor units.",
                  "Die erste Standardverpackung: ein modularer Schaumsatz für alle Modelle und keine Transportschäden mehr an Innengeräten."),
        "role": ("Responsible from start to deployment, for indoor and outdoor units",
                 "Verantwortlich vom Start bis zur Einführung, für Innen- und Außengeräte"),
        "tools": ("3D CAD, EPS foam (Styrofoam) part design", "3D-CAD, Konstruktion von EPS-Schaumteilen (Styropor)"),
        "problem": ("There was no standard way to pack the air conditioners. Packaging differed from model to model, "
                    "and indoor units were being damaged in transport.",
                    "Es gab keine Standardverpackung für die Klimageräte. Die Verpackung unterschied sich von Modell zu Modell, "
                    "und Innengeräte wurden beim Transport beschädigt."),
        "did": [
            ("Designed the protective foam parts as a modular set, taking every existing model into account, so the same parts fit all of them.",
             "Die Schutzteile aus Schaum als modularen Satz konstruiert und dabei alle bestehenden Modelle berücksichtigt, sodass dieselben Teile für alle passen."),
            ("Defined one standard packaging method for indoor and outdoor units.",
             "Ein einheitliches Verpackungsverfahren für Innen- und Außengeräte festgelegt."),
            ("Led the project from the first design to deployment in production.",
             "Das Projekt vom ersten Entwurf bis zur Einführung in der Fertigung geleitet."),
        ],
        "result": ("A standard packaging system for the whole range: lower packaging costs, less foam used per year, "
                   "safer transport, and the transport damage on indoor units solved.",
                   "Ein Standard-Verpackungssystem für die ganze Reihe: geringere Verpackungskosten, weniger Schaumverbrauch pro Jahr, "
                   "sicherer Transport und keine Transportschäden mehr an den Innengeräten."),
        "figs": [
            ("packaging-range", ("The same top caps and corner pads on three outdoor unit sizes",
                                 "Dieselben Deckel und Eckpolster an drei Größen von Außengeräten")),
            ("packaging-top", ("Top cap", "Deckel")),
            ("packaging-top-underside", ("Top cap, underside", "Deckel, Unterseite")),
            ("packaging-base", ("Base tray", "Bodenschale")),
            ("packaging-cassette", ("Packaging of the cassette indoor unit", "Verpackung des Kassetten-Innengeräts")),
        ],
    },
    {
        "id": "sonotrode", "label": ("Ultrasonic sonotrode", "Ultraschall-Sonotrode"), "group": "intern", "tags": ["design", "sim"],
        "thumb": "sonotrode-modal",
        "title": ("Ultrasonic sonotrode for plastic film welding", "Ultraschall-Sonotrode zum Schweißen von Kunststofffolie"),
        "short": ("A sonotrode designed and proven in ANSYS, plus a design protocol for future ones.",
                  "Eine in ANSYS ausgelegte und nachgewiesene Sonotrode, dazu ein Konstruktionsprotokoll für künftige."),
        "role": ("Designed and simulated the sonotrode", "Sonotrode konstruiert und simuliert"),
        "tools": ("3D CAD, ANSYS (modal and harmonic analysis)", "3D-CAD, ANSYS (Modal- und harmonische Analyse)"),
        "problem": ("Plastic film was welded with heat. Ultrasound would save energy, but the only given requirement for "
                    "the new tool was a 60 mm welding face.",
                    "Kunststofffolie wurde mit Wärme geschweißt. Ultraschall spart Energie, doch die einzige Vorgabe für das "
                    "neue Werkzeug war eine Schweißfläche von 60 mm."),
        "did": [
            ("Researched the remaining constraints and built a first shape.",
             "Die übrigen Randbedingungen recherchiert und eine erste Form aufgebaut."),
            ("Refined the shape for notch effects and chose the connected components.",
             "Die Form im Hinblick auf Kerbwirkung überarbeitet und die angeschlossenen Komponenten ausgewählt."),
            ("Simplified the welding unit for ANSYS, ran modal and harmonic analyses and set a validation criterion.",
             "Die Schweißeinheit für ANSYS vereinfacht, Modal- und harmonische Analysen durchgeführt und ein Validierungskriterium festgelegt."),
        ],
        "result": ("The design met the criterion and was ready for testing. I also wrote a design protocol for future sonotrodes of this type.",
                   "Die Konstruktion erfüllte das Kriterium und war bereit für Tests. Zusätzlich entstand ein Konstruktionsprotokoll für künftige Sonotroden dieser Art."),
        "figs": [
            ("sonotrode-dimensions", ("Dimensioned sonotrode model", "Bemaßtes Sonotroden-Modell")),
            ("sonotrode-section", ("Sonotrode and connected components", "Sonotrode mit angeschlossenen Komponenten")),
            ("sonotrode-modal", ("Modal analysis in ANSYS", "Modalanalyse in ANSYS")),
            ("sonotrode-harmonic", ("Harmonic response, first and second mode", "Harmonische Antwort, erste und zweite Mode")),
            ("sonotrode-protocol", ("The design protocol as a flowchart", "Das Konstruktionsprotokoll als Ablaufdiagramm")),
        ],
    },
    {
        "id": "carton-frame", "label": ("Carton frame", "Kartonrahmen"), "group": "intern", "tags": ["design"],
        "thumb": "carton-frame",
        "title": ("Self-adjusting carton frame", "Selbstanpassender Kartonrahmen"),
        "short": ("A cam-driven mechanism that adapts to carton sizes without any extra energy source.",
                  "Ein kurvengesteuerter Mechanismus, der sich ohne zusätzliche Energiequelle an Kartonmaße anpasst."),
        "role": ("Designed the mechanism", "Mechanismus konstruiert"),
        "tools": ("3D CAD, cam and spring design", "3D-CAD, Kurven- und Federauslegung"),
        "problem": ("Carton sizes varied by ±5 mm, so the fixed frames had to be repositioned for every batch.",
                    "Kartonmaße schwankten um ±5 mm, daher mussten die festen Rahmen bei jeder Charge neu eingestellt werden."),
        "did": [
            ("Designed frames that a cam plate on the existing machine frame opens and closes.",
             "Rahmen konstruiert, die eine Kurvenscheibe am vorhandenen Maschinengestell öffnet und schließt."),
            ("Used springs to press the frames against the inside of the carton.",
             "Federn eingesetzt, die die Rahmen gegen die Innenseite des Kartons drücken."),
            ("Drove it with the motor that already turns the timing wheel.",
             "Den Antrieb über den Motor gelöst, der das Taktrad ohnehin dreht."),
        ],
        "result": ("No manual adjustment between batches, and no extra energy source needed.",
                   "Kein manuelles Einstellen zwischen Chargen und keine zusätzliche Energiequelle nötig."),
        "figs": [
            ("carton-frame", ("The self-adjusting frame", "Der selbstanpassende Rahmen")),
            ("carton-wheel", ("Frames on the timing wheel", "Rahmen auf dem Taktrad")),
            ("carton-cam", ("Wheel rolling over the cam plate", "Rolle läuft über die Kurvenscheibe")),
            ("carton-spring", ("Spring forces on the frame", "Federkräfte am Rahmen")),
        ],
    },
    {
        "id": "machine-segment", "label": ("Machine segment redesign", "Segment-Neukonstruktion"), "group": "intern", "tags": ["design", "solve"],
        "thumb": "segment-housing",
        "title": ("Bundling machine segment redesign", "Neukonstruktion eines Segments der Bündelmaschine"),
        "short": ("A new grouping mechanism that made the whole machine significantly shorter.",
                  "Ein neuer Gruppiermechanismus, der die ganze Maschine deutlich kürzer machte."),
        "role": ("Designed the new mechanism together with my supervisor", "Neuen Mechanismus gemeinsam mit meinem Betreuer konstruiert"),
        "tools": ("3D CAD, machine layout", "3D-CAD, Maschinenlayout"),
        "problem": ("The segment that rotated products by 90° took about a third of the machine's length.",
                    "Das Segment, das Produkte um 90° drehte, belegte etwa ein Drittel der Maschinenlänge."),
        "did": [
            ("Replaced the segment with three paddles that group products into two, three or four lines.",
             "Das Segment durch drei Paddel ersetzt, die Produkte in zwei, drei oder vier Reihen gruppieren."),
            ("Turned every first and third product by 180°, so the main face stays on display.",
             "Jedes erste und dritte Produkt um 180° gedreht, damit die Hauptseite sichtbar bleibt."),
        ],
        "result": ("The overall machine became significantly smaller.", "Die Gesamtmaschine wurde deutlich kleiner."),
        "figs": [
            ("segment-housing", ("New segment in its housing", "Neues Segment im Gehäuse")),
            ("segment-top", ("Top view of the layout", "Layout von oben")),
        ],
    },
    {
        "id": "machine-parameters", "label": ("Machine parameters", "Maschinenparameter"), "group": "intern", "tags": ["sim"],
        "thumb": "bundling-motors",
        "title": ("Bundling machine parameters", "Parameter der Bündelmaschine"),
        "short": ("Chain, fork and speed parameters calculated from the customer's packets-per-minute rate.",
                  "Ketten-, Gabel- und Geschwindigkeitsparameter aus der Kundenleistung in Packungen pro Minute berechnet."),
        "role": ("Calculated the machine parameters", "Maschinenparameter berechnet"),
        "tools": ("Engineering calculation, motion profiles", "Technische Berechnung, Bewegungsprofile"),
        "problem": ("The customer required 75 packets per minute per line, for bundles of three and four.",
                    "Der Kunde forderte 75 Packungen pro Minute je Linie, für Dreier- und Viererbündel."),
        "did": [
            ("Calculated chain lengths, link and fork counts and fork spacing.",
             "Kettenlängen, Glieder- und Gabelanzahl sowie Gabelabstände berechnet."),
            ("Calculated the speeds of the dosing and grouping units and their motion profiles.",
             "Die Geschwindigkeiten von Dosier- und Gruppiereinheit und deren Bewegungsprofile berechnet."),
        ],
        "result": ("A complete parameter set that meets the customer's rate for both bundle sizes.",
                   "Ein vollständiger Parametersatz, der die Kundenleistung für beide Bündelgrößen erfüllt."),
        "figs": [
            ("bundling-motors", ("Motor arrangement of the unit", "Motoranordnung der Einheit")),
            ("bundling-vt", ("Speed over time for a 4-packet bundle", "Geschwindigkeit über Zeit für ein Viererbündel")),
        ],
    },
    {
        "id": "curved-conveyor", "label": ("Curved conveyor", "Kurvenförderer"), "group": "intern", "tags": ["prod"],
        "thumb": "conveyor",
        "title": ("Curved conveyor for in-house production", "Kurvenförderer für die Eigenfertigung"),
        "short": ("A sheet metal U-conveyor that fits a fixed space and meets its neighbouring machines exactly.",
                  "Ein U-Förderer aus Blech, der in einen festen Bauraum passt und exakt an die Nachbarmaschinen anschließt."),
        "role": ("Built the CAD model", "CAD-Modell erstellt"),
        "tools": ("3D CAD, sheet metal design", "3D-CAD, Blechkonstruktion"),
        "problem": ("A U-shaped conveyor had to fit a defined space, and both ends had to match the neighbouring machines exactly.",
                    "Ein U-förmiger Förderer musste in einen festgelegten Bauraum passen, und beide Enden mussten exakt zu den Nachbarmaschinen passen."),
        "did": [
            ("Modelled the conveyor, mostly from sheet metal, for in-house production.",
             "Den Förderer überwiegend aus Blech für die Eigenfertigung modelliert."),
            ("Matched the inlet and outlet to the neighbouring machines.",
             "Ein- und Auslauf an die Nachbarmaschinen angepasst."),
        ],
        "result": ("A production-ready model within the given space.", "Ein fertigungsreifes Modell im vorgegebenen Bauraum."),
        "figs": [
            ("conveyor", ("Finished model", "Fertiges Modell")),
            ("conveyor-frame", ("Frame and belt guides", "Gestell und Bandführung")),
        ],
    },
    {
        "id": "housing-redesign", "label": ("Housing redesign", "Gehäuse-Neukonstruktion"), "group": "intern", "tags": ["prod", "solve"],
        "thumb": "housing",
        "title": ("Housing redesign for transport", "Gehäuse-Neukonstruktion für den Transport"),
        "short": ("A conveyor made transportable by moving its control cabinet.",
                  "Ein Förderer, der durch Versetzen des Schaltschranks transportfähig wurde."),
        "role": ("Redesigned the housing layout", "Gehäuselayout neu konstruiert"),
        "tools": ("3D CAD", "3D-CAD"),
        "problem": ("A vertically movable conveyor was too tall to transport.",
                    "Ein vertikal verfahrbarer Förderer war für den Transport zu hoch."),
        "did": [
            ("Repositioned the control cabinet, accepting a slightly wider machine in exchange for a lower one.",
             "Den Schaltschrank versetzt und eine etwas größere Breite für eine geringere Höhe in Kauf genommen."),
        ],
        "result": ("The machine came within transport height.", "Die Maschine lag danach innerhalb der Transporthöhe."),
        "figs": [("housing", ("Housing with the moved control cabinet", "Gehäuse mit versetztem Schaltschrank"))],
    },
    {
        "id": "mobile-crane", "label": ("Mobile crane", "Mobilkran"), "group": "uni", "tags": ["design", "sim"],
        "thumb": "drivetrain",
        "title": ("Mobile crane: boom, clutch frame and drive train", "Mobilkran: Ausleger, Schaltrahmen und Antriebsstrang"),
        "short": ("A 500 kg boom with safety factor 4, checked in ANSYS, plus the clutch frame and drive train.",
                  "Ein Ausleger für 500 kg mit Sicherheitsfaktor 4, in ANSYS geprüft, dazu Schaltrahmen und Antriebsstrang."),
        "role": ("Designed and analysed the boom and drive components", "Ausleger und Antriebskomponenten konstruiert und analysiert"),
        "tools": ("SolidWorks, ANSYS, force analysis", "SolidWorks, ANSYS, Kraftanalyse"),
        "problem": ("A university project: a mobile crane whose boom lifts 500 kg with a safety factor of 4.",
                    "Ein Hochschulprojekt: ein Mobilkran, dessen Ausleger 500 kg mit Sicherheitsfaktor 4 hebt."),
        "did": [
            ("Calculated the boom forces across the range of inclination angles.",
             "Die Auslegerkräfte über den Bereich der Neigungswinkel berechnet."),
            ("Checked bending stress and deflection in ANSYS.", "Biegespannung und Verformung in ANSYS geprüft."),
            ("Designed a frame that engages and disengages the clutch, cutting power to the wheels while the boom works.",
             "Einen Rahmen konstruiert, der die Kupplung ein- und ausrückt und die Räder vom Antrieb trennt, solange der Ausleger arbeitet."),
            ("Made a rough design of the drive train.", "Einen Grobentwurf des Antriebsstrangs erstellt."),
        ],
        "result": ("A boom design proven for its load case, with matching drive components.",
                   "Ein für seinen Lastfall nachgewiesener Ausleger mit passenden Antriebskomponenten."),
        "figs": [
            ("boom-forces", ("Free-body setup of the boom", "Freikörperbild des Auslegers")),
            ("boom-chart", ("Boom forces against inclination", "Auslegerkräfte über dem Neigungswinkel")),
            ("boom-stress", ("Bending stress in ANSYS", "Biegespannung in ANSYS")),
            ("clutch", ("Clutch engagement frame", "Kupplungs-Schaltrahmen")),
            ("drivetrain", ("Drive train layout", "Aufbau des Antriebsstrangs")),
        ],
    },
]
BY_ID = {p["id"]: p for p in PROJECTS}

JOBS = [
    {"when": ("2023 to 2025", "2023 bis 2025"),
     "what": ("Mechanical Engineer, R&D, light commercial air conditioners", "Entwicklungsingenieur (R&D), Klimageräte (LCAC)"),
     "where": "Walton Hi-Tech Industries PLC, Dhaka",
     "text": ("Sheet metal and plastic parts for series production, BoMs, assembly instructions, protective packaging, "
              "and technical coordination of model rollouts including failure root-cause analysis.",
              "Blech- und Kunststoffteile für die Serie, Stücklisten, Montageanleitungen, Schutzverpackungen und technische "
              "Koordination neuer Modelle einschließlich Schadensanalysen."),
     "projects": ["cassette-unit", "outdoor-unit", "packaging"]},
    {"when": ("2020 to 2023", "2020 bis 2023"),
     "what": ("Mechanical Engineer and Site Supervisor", "Projektingenieur und Bauleiter"),
     "where": "Uttara Enterprise, Chittagong",
     "text": ("3D models and material choice for power transmission line structures, sourcing parts from suppliers, "
              "custom mechanisms and fixtures that sped up installation and cut on-site costs, supervision of installation "
              "on site, and preparation of government and commercial tenders.",
              "3D-Modelle und Werkstoffauswahl für Freileitungs- und Energieübertragungsstrukturen, Beschaffung von Komponenten, "
              "eigene Mechanismen und Vorrichtungen, die die Montage beschleunigten und die Kosten vor Ort senkten, "
              "Bauüberwachung vor Ort sowie Erstellung öffentlicher und gewerblicher Ausschreibungsunterlagen."),
     "projects": []},
    {"when": ("2019", "2019"),
     "what": ("Design Engineering Intern", "Praktikant Konstruktion und Entwicklung"),
     "where": "project Automation & Consulting GmbH, Kranenburg",
     "text": ("3D assemblies and production drawings for automated packaging and special-purpose machines, "
              "drive dimensioning and machine parameters for customer requirements.",
              "3D-Baugruppen und Fertigungszeichnungen für automatisierte Verpackungs- und Sondermaschinen, "
              "Antriebsauslegung und Maschinenparameter nach Kundenanforderung."),
     "projects": ["sonotrode", "carton-frame", "machine-segment", "machine-parameters", "curved-conveyor", "housing-redesign"]},
]

STUDY = [
    (("2025 to now", "2025 bis heute"),
     ("M.Sc. Mechanical Engineering and Management, specialising in Product Engineering and Management",
      "M.Sc. Mechanical Engineering and Management, Schwerpunkt Product Engineering and Management"),
     ("Hamburg University of Technology (TUHH)", "Technische Universität Hamburg (TUHH)"), []),
    (("2016 to 2020", "2016 bis 2020"),
     ("B.Sc. Mechanical Engineering, final grade 1.40", "B.Sc. Mechanical Engineering, Abschlussnote 1,40"),
     ("Rhine-Waal University of Applied Sciences (HSRW), Kleve", "Hochschule Rhein-Waal (HSRW), Kleve"), ["mobile-crane"]),
    (("2014 to 2016", "2014 bis 2016"),
     ("B.Sc. Electrical & Electronic Engineering, 2.5 years, qualifying for German university entry",
      "B.Sc. Electrical & Electronic Engineering, 2,5 Jahre als Hochschulzugang für Deutschland"),
     ("BRAC University, Dhaka", "BRAC University, Dhaka"), []),
]

UI = {
    "lang": ("en", "de"),
    "title": ("Anupom, Mechanical Design & R&D Engineer", "Anupom, Entwicklungsingenieur Maschinenbau"),
    "desc": ("Portfolio of A R M Nazmul Ahsan Anupom, mechanical design and R&D engineer in Hamburg: design for production, "
             "mechanisms, FEA. Ten projects with pictures.",
             "Portfolio von A R M Nazmul Ahsan Anupom, Entwicklungsingenieur Maschinenbau in Hamburg: fertigungsgerechte "
             "Konstruktion, Mechanismen, FEM. Zehn Projekte mit Bildern."),
    "skip": ("Skip to content", "Zum Inhalt springen"),
    "nav": (("Projects", "Skills", "Experience", "Contact"), ("Projekte", "Fähigkeiten", "Werdegang", "Kontakt")),
    "menu": ("Main menu", "Hauptmenü"),
    "other": ("Deutsch", "English"),
    "cv": ("CV (PDF)", "Lebenslauf (PDF)"),
    "role": ("Mechanical Design & R&D Engineer", "Entwicklungsingenieur Maschinenbau"),
    "place": ("Hamburg, Germany", "Hamburg"),
    "lede": ("Mechanical engineer with hands-on R&D experience in CAD design and FEA. I design sheet metal, plastic and "
             "foam parts for mass production and prove with calculation and testing that they work. Currently studying for "
             "an M.Sc. in Mechanical Engineering and Management at TUHH.",
             "Maschinenbauingenieur mit Praxiserfahrung in R&D, CAD-Konstruktion und FEM-Simulation. Ich konstruiere Blech-, "
             "Kunststoff- und Schaumteile für die Serienfertigung und weise mit Berechnung und Tests nach, dass sie funktionieren. "
             "Derzeit M.Sc.-Studium Mechanical Engineering and Management an der TUHH."),
    "see": ("View projects", "Projekte ansehen"),
    "email": ("Email me", "E-Mail schreiben"),
    "hero_alt": ("Exploded CAD view of a ceiling cassette air conditioner Anupom worked on",
                 "Explosionsdarstellung eines Kassetten-Klimageräts, an dem Anupom gearbeitet hat"),
    "hero_cap": ("Ceiling cassette air conditioner: read the project", "Kassetten-Klimagerät: zum Projekt"),
    "glance": ("At a glance", "Auf einen Blick"),
    "facts": (
        (("5 years", "in industry: R&D, series production and site work"),
         ("M.Sc.", "Mechanical Engineering and Management, TUHH, since 2025"),
         ("1.40", "B.Sc. Mechanical Engineering, HSRW Kleve"),
         ("CAD & FEA", "SolidWorks, Inventor, NX, AutoCAD, ANSYS, MATLAB")),
        (("5 Jahre", "Berufserfahrung: R&D, Serienfertigung und Baustelle"),
         ("M.Sc.", "Mechanical Engineering and Management, TUHH, seit 2025"),
         ("1,40", "B.Sc. Mechanical Engineering, HSRW Kleve"),
         ("CAD & FEM", "SolidWorks, Inventor, NX, AutoCAD, ANSYS, MATLAB")),
    ),
    "langs_h": ("Languages", "Sprachen"),
    "langs": ("Bengali (native), English (C1), German (B1), Hindi (conversational), Urdu (basic, spoken)",
              "Bengali (Muttersprache), Englisch (C1), Deutsch (B1), Hindi (konversationssicher), Urdu (Grundkenntnisse, mündlich)"),
    "portrait": ("Portrait of Anupom", "Porträt von Anupom"),
    "h_projects": ("Selected projects", "Ausgewählte Projekte"),
    "projects_intro": ("Ten projects from industry, internship and university. Each page shows the problem, my role, "
                       "what I did and the result.",
                       "Zehn Projekte aus Industrie, Praktikum und Studium. Jede Seite zeigt Aufgabe, meine Rolle, "
                       "mein Vorgehen und das Ergebnis."),
    "read": ("Read the project", "Zum Projekt"),
    "h_skills": ("Skills, and where to see them", "Fähigkeiten und wo man sie sieht"),
    "skill_col": ("Skill", "Fähigkeit"), "proof_col": ("Proven in", "Nachgewiesen in"),
    "h_exp": ("Experience and education", "Werdegang"),
    "h_jobs": ("Experience", "Berufserfahrung"), "h_study": ("Education", "Ausbildung"),
    "job_projects": ("Projects", "Projekte"),
    "no_pics": ("No pictures: the work was on site.", "Keine Bilder: Die Arbeit fand auf der Baustelle statt."),
    "h_contact": ("Contact", "Kontakt"),
    "contact": ("I am based in Hamburg and open to roles in mechanical design, R&D and product engineering. "
                "Write to me, or download my CV.",
                "Ich wohne in Hamburg und freue mich über Stellen in Konstruktion, Entwicklung und Produktentwicklung. "
                "Schreiben Sie mir oder laden Sie meinen Lebenslauf herunter."),
    "copy": ("Copy email", "E-Mail kopieren"), "copied": ("Email copied", "E-Mail kopiert"),
    "linkedin": ("LinkedIn", "LinkedIn"),
    "download_cv": ("Download CV", "Lebenslauf herunterladen"),
    "privacy": ("Privacy", "Datenschutz"),
    "footer": ("No cookies and no tracking.", "Keine Cookies und kein Tracking."),
    "privacy_file": ("privacy.html", "datenschutz.html"),
    # project pages
    "all": ("All projects", "Alle Projekte"),
    "h_problem": ("The problem", "Die Aufgabe"), "h_role": ("My role", "Meine Rolle"),
    "h_did": ("What I did", "Mein Vorgehen"), "h_result": ("Result", "Ergebnis"),
    "h_pics": ("Pictures", "Bilder"),
    "f_org": ("Organisation", "Organisation"), "f_when": ("When", "Zeitraum"), "f_role": ("Role", "Rolle"),
    "f_tools": ("Tools", "Werkzeuge"), "f_skills": ("Skills", "Fähigkeiten"),
    "prev": ("Previous project", "Vorheriges Projekt"), "next": ("Next project", "Nächstes Projekt"),
    "zoom": ("Enlarge", "Vergrößern"), "viewer": ("Picture viewer", "Bildansicht"),
    "close": ("Close", "Schließen"), "back": ("Previous", "Zurück"), "fwd": ("Next", "Weiter"),
    "cta": ("Interested? Get in touch.", "Interesse? Melden Sie sich."),
    "new_tab": ("opens in a new tab", "öffnet in neuem Tab"),
    "crumbs": ("Breadcrumb", "Brotkrümelnavigation"), "keyfacts": ("Key facts", "Eckdaten"),
}

PRIVACY = (
    ("Privacy", [
        f"This is the personal portfolio of {NAME}. You can reach me at {EMAIL}.",
        "This site sets no cookies, has no analytics and loads nothing from other services.",
        "It is hosted on GitHub Pages by GitHub, Inc. GitHub processes technical data such as your IP address when it "
        "delivers the pages. Its privacy statement is at docs.github.com/privacy.",
        "If you email me, I use your message only to reply. You have the rights to access, correction and deletion under "
        "the GDPR, and the right to complain to a data protection authority.",
    ], "Back to the portfolio"),
    ("Datenschutz", [
        f"Dies ist das persönliche Portfolio von {NAME}. Sie erreichen mich unter {EMAIL}.",
        "Diese Seite setzt keine Cookies, nutzt keine Analysewerkzeuge und lädt nichts von anderen Diensten.",
        "Sie wird bei GitHub Pages von GitHub, Inc. gehostet. GitHub verarbeitet beim Ausliefern technische Daten wie Ihre "
        "IP-Adresse. Die Datenschutzerklärung finden Sie unter docs.github.com/privacy.",
        "Wenn Sie mir schreiben, nutze ich Ihre Nachricht nur für die Antwort. Sie haben nach der DSGVO die Rechte auf "
        "Auskunft, Berichtigung und Löschung sowie das Recht auf Beschwerde bei einer Datenschutzbehörde.",
    ], "Zurück zum Portfolio"),
)


# ----------------------------------------------------------------------------------------------
# HTML helpers
# ----------------------------------------------------------------------------------------------
def e(s):
    return escape(s, quote=True)


def t(pair, L):
    return pair[L] if isinstance(pair, tuple) else pair


def img(name, alt, up, cls="", lazy=True):
    ext, w, h = SIZES[name]
    extra = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    c = f' class="{cls}"' if cls else ""
    return f'<img src="{up}img/{name}.{ext}" width="{w}" height="{h}" alt="{e(alt)}"{c}{extra}>'


def skill_name(key, L):
    return next(s[1][L] for s in SKILLS if s[0] == key)


def tag_list(tags, L):
    return '<ul class="tags">' + "".join(f"<li>{e(skill_name(k, L))}</li>" for k in tags) + "</ul>"


def group_line(p, L):
    kind, org, when = GROUPS[p["group"]]
    return t(kind, L), t(org, L), t(when, L)


def head(L, title, desc, up, alt_href):
    other = "de" if L == 0 else "en"
    return f"""<!doctype html>
<html lang="{UI['lang'][L]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#17365c">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<link rel="alternate" hreflang="{other}" href="{alt_href}">
<link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{up}site.css?v={VERSION}">
<script src="{up}site.js?v={VERSION}" defer></script>
</head>
<body>
"""


def header(L, home, alt_href, up):
    """home: link prefix to the home page ('' on the home page itself)."""
    u = {k: v[L] for k, v in UI.items()}
    ids = ("projects", "skills", "experience", "contact")
    links = "".join(f'<a href="{home}#{i}">{e(n)}</a>' for i, n in zip(ids, u["nav"]))
    return f"""<a class="skip" href="#main">{e(u['skip'])}</a>
<header class="bar">
  <a class="brand" href="{home or '#top'}"><span class="mark" aria-hidden="true">A</span>Anupom</a>
  <nav aria-label="{e(u['menu'])}">{links}<a class="nav-cv" href="{up}{CV[L]}" download>{e(u['cv'])}</a><a class="lang" href="{alt_href}" hreflang="{'de' if L == 0 else 'en'}" lang="{'de' if L == 0 else 'en'}">{e(u['other'])}</a></nav>
</header>
"""


def footer(L, up, lang_root):
    u = {k: v[L] for k, v in UI.items()}
    return f"""<footer class="foot">
  <p><strong>{e(NAME)}</strong> · {e(u['role'])} · {e(u['place'])}</p>
  <p><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{LINKEDIN}" target="_blank" rel="noopener">{e(u['linkedin'])}<span class="sr"> ({e(u['new_tab'])})</span></a> · <a href="{up}{CV[L]}" download>{e(u['cv'])}</a></p>
  <p class="small">{e(u['footer'])} <a href="{lang_root}{u['privacy_file']}">{e(u['privacy'])}</a></p>
</footer>
"""


def viewer(L):
    u = {k: v[L] for k, v in UI.items()}
    return f"""<dialog id="viewer" aria-label="{e(u['viewer'])}">
  <figure><img src="data:," alt=""><figcaption class="caption"></figcaption></figure>
  <div class="controls"><button type="button" data-go="-1">{e(u['back'])}</button><span class="position" aria-live="polite"></span><button type="button" data-go="1">{e(u['fwd'])}</button><button type="button" class="shut">{e(u['close'])}</button></div>
</dialog>
"""


# ----------------------------------------------------------------------------------------------
# Home page
# ----------------------------------------------------------------------------------------------
def home(L):
    u = {k: v[L] for k, v in UI.items()}
    up = "../" if L else ""
    alt = "de/index.html" if L == 0 else "../index.html"
    o = [head(L, u["title"], u["desc"], up, alt), header(L, "", alt, up), '<main id="main">\n']

    # Cover
    o.append(f"""<section class="hero" id="top">
  <div class="hero-text">
    <p class="eyebrow">{e(u['place'])}</p>
    <h1>{e(NAME)}</h1>
    <p class="role">{e(u['role'])}</p>
    <p class="lede">{e(u['lede'])}</p>
    <p class="actions"><a class="btn" href="#projects">{e(u['see'])}</a><a class="btn quiet" href="{up}{CV[L]}" download>{e(u['download_cv'])}</a></p>
    <p class="quick"><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{LINKEDIN}" target="_blank" rel="noopener">{e(u['linkedin'])}<span class="sr"> ({e(u['new_tab'])})</span></a></p>
  </div>
  <a class="hero-pic" href="projects/cassette-unit.html">
    {img('hexacomb-exploded', u['hero_alt'], up, lazy=False)}
    <span class="pic-cap">{e(u['hero_cap'])} →</span>
  </a>
</section>
""")

    # At a glance
    facts = "".join(f'<li><strong>{e(a)}</strong><span>{e(b)}</span></li>' for a, b in u["facts"])
    o.append(f"""<section class="glance" aria-labelledby="glance-h">
  <h2 id="glance-h" class="sr">{e(u['glance'])}</h2>
  <div class="glance-in">
    {img('portrait', u['portrait'], up, 'portrait')}
    <ul class="facts">{facts}</ul>
  </div>
  <p class="langs"><strong>{e(u['langs_h'])}:</strong> {e(u['langs'])}</p>
</section>
""")

    # Projects, grouped
    o.append(f'<section class="block" id="projects"><h2>{e(u["h_projects"])}</h2><p class="intro">{e(u["projects_intro"])}</p>\n')
    for g in ("walton", "intern", "uni"):
        kind, org, when = GROUPS[g]
        o.append(f'<h3 class="group"><span>{e(t(kind, L))}</span> {e(t(org, L))} <span class="when">{e(t(when, L))}</span></h3>\n<ul class="cards">\n')
        for p in [p for p in PROJECTS if p["group"] == g]:
            o.append(f"""<li class="card"><a href="projects/{p['id']}.html">
  <div class="thumb">{img(p['thumb'], '', up)}</div>
  <div class="card-body"><h4>{e(p['title'][L])}</h4><p>{e(p['short'][L])}</p>{tag_list(p['tags'], L)}<span class="more">{e(u['read'])} →</span></div>
</a></li>
""")
        o.append("</ul>\n")
    o.append("</section>\n")

    # Skills matrix
    rows = []
    for key, name, text in SKILLS:
        links = "".join(f'<li><a href="projects/{p["id"]}.html">{e(p["label"][L])}</a></li>'
                        for p in PROJECTS if key in p["tags"])
        rows.append(f'<tr><th scope="row"><span class="skill">{e(name[L])}</span><span class="skill-text">{e(text[L])}</span></th>'
                    f'<td><ul class="proof">{links}</ul></td></tr>')
    o.append(f"""<section class="block" id="skills"><h2>{e(u['h_skills'])}</h2>
<div class="table-wrap"><table class="skills"><thead><tr><th scope="col">{e(u['skill_col'])}</th><th scope="col">{e(u['proof_col'])}</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table></div></section>
""")

    # Experience and education
    jobs = []
    for j in JOBS:
        links = "".join(f'<li><a href="projects/{pid}.html">{e(BY_ID[pid]["label"][L])}</a></li>' for pid in j["projects"])
        extra = (f'<p class="job-links"><span>{e(u["job_projects"])}:</span></p><ul class="proof">{links}</ul>' if links
                 else f'<p class="note">{e(u["no_pics"])}</p>')
        jobs.append(f'<li><span class="when">{e(j["when"][L])}</span><h4>{e(j["what"][L])}</h4><p class="where">{e(j["where"])}</p>'
                    f'<p>{e(j["text"][L])}</p>{extra}</li>')
    study = []
    for when, what, where, pids in STUDY:
        links = "".join(f'<li><a href="projects/{pid}.html">{e(BY_ID[pid]["label"][L])}</a></li>' for pid in pids)
        extra = f'<ul class="proof">{links}</ul>' if links else ""
        study.append(f'<li><span class="when">{e(when[L])}</span><h4>{e(what[L])}</h4><p class="where">{e(where[L])}</p>{extra}</li>')
    o.append(f"""<section class="block" id="experience"><h2>{e(u['h_exp'])}</h2>
<div class="columns"><div><h3>{e(u['h_jobs'])}</h3><ol class="timeline">{''.join(jobs)}</ol></div>
<div><h3>{e(u['h_study'])}</h3><ol class="timeline">{''.join(study)}</ol></div></div></section>
""")

    # Contact
    o.append(f"""<section class="block contact" id="contact"><h2>{e(u['h_contact'])}</h2>
<p class="intro">{e(u['contact'])}</p>
<p class="mail-line"><a class="mail" href="mailto:{EMAIL}">{EMAIL}</a></p>
<p class="actions"><a class="btn" href="mailto:{EMAIL}">{e(u['email'])}</a><button class="btn quiet copy-email" type="button" data-address="{EMAIL}" data-done="{e(u['copied'])}" hidden>{e(u['copy'])}</button><a class="btn quiet" href="{LINKEDIN}" target="_blank" rel="noopener">{e(u['linkedin'])}<span class="sr"> ({e(u['new_tab'])})</span></a><a class="btn quiet" href="{up}{CV[L]}" download>{e(u['download_cv'])}</a></p>
</section>
</main>
""")
    o.append(footer(L, up, "") + "</body>\n</html>\n")
    return "".join(o)


# ----------------------------------------------------------------------------------------------
# Project pages
# ----------------------------------------------------------------------------------------------
def project(L, i):
    p = PROJECTS[i]
    u = {k: v[L] for k, v in UI.items()}
    up = "../../" if L else "../"
    home_href = "../index.html"
    alt = f"../de/projects/{p['id']}.html" if L == 0 else f"../../projects/{p['id']}.html"
    kind, org, when = group_line(p, L)
    title = f"{p['title'][L]} · Anupom"
    o = [head(L, title, p["short"][L], up, alt), header(L, home_href, alt, up), '<main id="main" class="case">\n']
    did = "".join(f"<li>{e(d[L])}</li>" for d in p["did"])
    figs = "".join(
        f'<figure><a class="zoom" href="{up}img/{n}.{SIZES[n][0]}" aria-label="{e(u["zoom"] + ": " + c[L])}">'
        f'{img(n, c[L], up)}</a><figcaption>{e(c[L])}</figcaption></figure>' for n, c in p["figs"])
    prev_p, next_p = PROJECTS[i - 1], PROJECTS[(i + 1) % len(PROJECTS)]
    o.append(f"""<nav class="crumbs" aria-label="{e(u['crumbs'])}"><a href="{home_href}#projects">← {e(u['all'])}</a></nav>
<header class="case-head">
  <p class="eyebrow">{e(kind)} · {e(org)} · {e(when)}</p>
  <h1>{e(p['title'][L])}</h1>
  <p class="lede">{e(p['short'][L])}</p>
</header>
<div class="case-grid">
  <div class="case-text">
    <section><h2>{e(u['h_problem'])}</h2><p>{e(p['problem'][L])}</p></section>
    <section><h2>{e(u['h_role'])}</h2><p>{e(p['role'][L])}</p></section>
    <section><h2>{e(u['h_did'])}</h2><ul class="did">{did}</ul></section>
    <section class="result"><h2>{e(u['h_result'])}</h2><p>{e(p['result'][L])}</p></section>
  </div>
  <aside class="facts-box" aria-label="{e(u['keyfacts'])}">
    <dl>
      <dt>{e(u['f_org'])}</dt><dd>{e(org)}</dd>
      <dt>{e(u['f_when'])}</dt><dd>{e(when)}</dd>
      <dt>{e(u['f_role'])}</dt><dd>{e(p['role'][L])}</dd>
      <dt>{e(u['f_tools'])}</dt><dd>{e(p['tools'][L])}</dd>
      <dt>{e(u['f_skills'])}</dt><dd>{tag_list(p['tags'], L)}</dd>
    </dl>
  </aside>
</div>
<section class="pics"><h2>{e(u['h_pics'])}</h2><div class="gallery n{min(len(p['figs']), 3)}">{figs}</div></section>
<nav class="pager" aria-label="{e(u['all'])}">
  <a class="prev" href="{prev_p['id']}.html"><span>← {e(u['prev'])}</span>{e(prev_p['title'][L])}</a>
  <a class="next" href="{next_p['id']}.html"><span>{e(u['next'])} →</span>{e(next_p['title'][L])}</a>
</nav>
<section class="cta"><p>{e(u['cta'])}</p><p class="actions"><a class="btn" href="mailto:{EMAIL}">{e(u['email'])}</a><a class="btn quiet" href="{up}{CV[L]}" download>{e(u['download_cv'])}</a></p></section>
</main>
""")
    o.append(viewer(L) + footer(L, up, "../") + "</body>\n</html>\n")
    return "".join(o)


def privacy(L):
    title, paras, back = PRIVACY[L]
    up = "../" if L else ""
    alt = "de/datenschutz.html" if L == 0 else "../privacy.html"
    body = "".join(f"<p>{e(x)}</p>" for x in paras)
    return (head(L, f"{title} · Anupom", title, up, alt) + header(L, "index.html", alt, up)
            + f'<main id="main" class="legal"><h1>{e(title)}</h1>{body}<p><a href="index.html">{e(back)}</a></p></main>\n'
            + footer(L, up, "") + "</body>\n</html>\n")


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


write(ROOT / "index.html", home(0))
write(ROOT / "de" / "index.html", home(1))
for i, p in enumerate(PROJECTS):
    write(ROOT / "projects" / f"{p['id']}.html", project(0, i))
    write(ROOT / "de" / "projects" / f"{p['id']}.html", project(1, i))
write(ROOT / "privacy.html", privacy(0))
write(ROOT / "de" / "datenschutz.html", privacy(1))
print(f"built {2 + 2 * len(PROJECTS) + 2} pages")
