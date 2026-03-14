from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Static, Label
from textual.containers import Container, Horizontal, Vertical, ScrollableContainer
from textual.binding import Binding
from textual import events
from textual.screen import Screen


# ─── Data ────────────────────────────────────────────────────────────────────

PROFILE = {
    "name": "Hong Ong",
    "title": "Software Engineer",
    "location": "Sydney, Australia",
    "email": "o.xianghong@gmail.com",
    "github": "https://github.com/XiangHongOng", 
    "bio": (
        "Software engineer with experience in full-stack development, "
        "VR simulation, and automation. "
        "High Distinction graduate from UTS with a WAM of 87.10. "
        "Currently working at OnlyFacts building interactive map visualisations, internal admin and database tools."
    ),
}

PROJECTS = [
    {
        "name": "VR Lifeguard Simulation",
        "desc": "Immersive VR training sim in Unity/C# for high school students to practice spotting drowning victims. Led a 7-person Agile team.",
        "tech": ["Unity", "C#", "XR Interaction Toolkit"],
    },
    {
        "name": "Thrive X Mobile App",
        "desc": "Cross-platform mobile app for students to showcase soft skills. Integrated Gemini AI for skill assessment and Firebase for real-time sync.",
        "tech": ["Flutter", "Firebase", "Google Gemini API"],
    },
    {
        "name": "PCB Component Placement Robot",
        "desc": "Programmed an OMRON TM5 cobot to automate relay and terminal placement, reducing production time by 40% and error rates by 60%.",
        "tech": ["TM FLOW", "Robotics", "Agile"],
    },
    {
        "name": "SSH Portfolio",
        "desc": "This very portfolio — a TUI app served over SSH built with Python + Textual.",
        "tech": ["Python", "Textual", "asyncssh"],
    },
]

SKILLS = {
    "Languages": ["Python", "Java", "JavaScript", "C#", "C++", "Ruby", "SQL"],
    "Frameworks": ["Ruby on Rails", "React", "Node.js", "Flutter", "D3.js"],
    "Databases": ["PostgreSQL", "MySQL", "Firebase"],
    "Cloud & Tools": ["AWS", "GCP", "Docker", "Git", "CI/CD", "Salesforce"],
    "Game & XR": ["Unity", "Godot", "XR Interaction Toolkit"],
}

# ─── ASCII Art ───────────────────────────────────────────────────────────────

ASCII_ART = r"""
       .
      ":"
    ___:____     |"\/"|
  ,'        `.    \  /
  |  O        \___/  |
~^~^~^~^~^~^~^~^~^~^~^~^~

"""


# ─── Screens ─────────────────────────────────────────────────────────────────

class HomeScreen(Screen):
    CSS = """
    HomeScreen {
        background: $background;
    }

    /* ── Hero ── */
    #hero {
        width: 100%;
        height: auto;
        padding: 2 4;
        border-bottom: solid $primary-darken-2;
    }
    #hero-inner {
        width: 100%;
        height: auto;
        align: left top;
    }

    /* ASCII column — fixed width, no stretching */
    #hero-ascii {
        width: auto;
        height: auto;
        color: $accent;
        text-style: bold;
        padding: 0 2 0 0;
        /* keep it from growing to fill vertical space */
        min-height: 1;
    }

    /* Text column sits beside the ASCII art */
    #hero-text {
        width: 1fr;
        height: auto;
    }
    #hero-name {
        text-style: bold;
        color: $accent;
        width: 100%;
    }
    #hero-title {
        color: $text-muted;
        width: 100%;
        margin-bottom: 1;
    }
    #hero-bio {
        width: 100%;
        margin-top: 1;
        color: $text;
    }
    #hero-links {
        margin-top: 1;
        color: $success;
    }

    /* ── Nav hint ── */
    #nav-hint {
        width: 100%;
        padding: 1 4;
        color: $text-muted;
        text-align: center;
        border-bottom: solid $primary-darken-2;
    }

    /* ── Quick stats ── */
    #quick-stats {
        width: 100%;
        padding: 1 4;
        height: auto;
    }
    .stat-box {
        width: 1fr;
        border: solid $primary-darken-1;
        padding: 1 2;
        margin: 0 1;
        text-align: center;
    }
    .stat-label {
        color: $text-muted;
        text-align: center;
    }
    .stat-value {
        color: $accent;
        text-style: bold;
        text-align: center;
    }
    """

    BINDINGS = [
        Binding("p", "app.push_screen('projects')", "Projects"),
        Binding("s", "app.push_screen('skills')", "Skills"),
        Binding("a", "app.push_screen('about')", "About"),
        Binding("d", "app.action_toggle_dark", "Toggle dark"),
        Binding("q", "app.quit", "Quit"),
    ]

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        with Container(id="hero"):
            with Horizontal(id="hero-inner"):
                yield Static(ASCII_ART, id="hero-ascii")
                with Vertical(id="hero-text"):
                    yield Label(f"{PROFILE['name']}", id="hero-name")
                    yield Label(f"{PROFILE['title']} · {PROFILE['location']}", id="hero-title")
                    yield Static(f"{PROFILE['bio']}", id="hero-bio")
                    yield Static(
                        f"\n  ✉  {PROFILE['email']}    ⌥  {PROFILE['github']}",
                        id="hero-links",
                    )
        yield Static(
            "  Press  [bold cyan]P[/]rojects   [bold cyan]S[/]kills   [bold cyan]A[/]bout   [bold cyan]Q[/]uit",
            id="nav-hint",
        )
        with Horizontal(id="quick-stats"):
            with Vertical(classes="stat-box"):
                yield Label(str(len(PROJECTS)), classes="stat-value")
                yield Label("Projects", classes="stat-label")
            with Vertical(classes="stat-box"):
                total_skills = sum(len(v) for v in SKILLS.values())
                yield Label(str(total_skills), classes="stat-value")
                yield Label("Skills", classes="stat-label")
            with Vertical(classes="stat-box"):
                yield Label("Open", classes="stat-value")
                yield Label("To Work", classes="stat-label")
        yield Footer()


class ProjectsScreen(Screen):
    CSS = """
    ProjectsScreen {
        background: $background;
    }
    #projects-container {
        padding: 1 4;
        height: 1fr;
    }
    .project-card {
        border: solid $primary-darken-1;
        padding: 1 2;
        margin-bottom: 1;
        background: $surface;
    }
    .project-name {
        text-style: bold;
        color: $accent;
    }
    .project-desc {
        color: $text;
        margin: 0 0 1 0;
    }
    .project-tech {
        color: $success;
    }
    .project-url {
        color: $text-muted;
    }
    """

    BINDINGS = [
        Binding("escape,b", "app.pop_screen", "Back"),
        Binding("d", "app.action_toggle_dark", "Toggle dark"),
        Binding("q", "app.quit", "Quit"),
    ]

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        with ScrollableContainer(id="projects-container"):
            yield Static(" [bold]Projects[/]\n", markup=True)
            for p in PROJECTS:
                with Vertical(classes="project-card"):
                    yield Label(f"▸ {p['name']}", classes="project-name")
                    yield Label(p["desc"], classes="project-desc")
                    tech_str = "  ".join(f"[{t}]" for t in p["tech"])
                    yield Static(f"  {tech_str}", classes="project-tech", markup=False)
                    # yield Static(f"  ⌥ {p['url']}", classes="project-url")
        yield Footer()


class SkillsScreen(Screen):
    CSS = """
    SkillsScreen {
        background: $background;
    }
    #skills-container {
        padding: 1 4;
        height: 1fr;
    }
    .skill-group {
        margin-bottom: 1;
        border: solid $primary-darken-1;
        padding: 1 2;
        background: $surface;
    }
    .skill-category {
        text-style: bold;
        color: $accent;
        margin-bottom: 1;
    }
    .skill-item {
        color: $success;
    }
    """

    BINDINGS = [
        Binding("escape,b", "app.pop_screen", "Back"),
        Binding("d", "app.action_toggle_dark", "Toggle dark"),
        Binding("q", "app.quit", "Quit"),
    ]

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        with ScrollableContainer(id="skills-container"):
            yield Static(" [bold]Skills[/]\n", markup=True)
            for category, items in SKILLS.items():
                with Vertical(classes="skill-group"):
                    yield Label(f"▸ {category}", classes="skill-category")
                    for item in items:
                        yield Label(f"  ● {item}", classes="skill-item")
        yield Footer()


class AboutScreen(Screen):
    CSS = """
    AboutScreen {
        background: $background;
    }
    #about-container {
        padding: 1 4;
        height: 1fr;
    }
    .section-title {
        text-style: bold;
        color: $accent;
        margin-bottom: 1;
    }
    #about-text {
        color: $text;
        margin-bottom: 2;
        border: solid $primary-darken-1;
        padding: 1 2;
        background: $surface;
    }
    #contact-box {
        border: solid $success-darken-1;
        padding: 1 2;
        background: $surface;
    }
    .contact-item {
        color: $success;
        margin-bottom: 1;
    }
    """

    BINDINGS = [
        Binding("escape,b", "app.pop_screen", "Back"),
        Binding("d", "app.action_toggle_dark", "Toggle dark"),
        Binding("q", "app.quit", "Quit"),
    ]

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        with ScrollableContainer(id="about-container"):
            yield Static(" [bold]About Me[/]\n", markup=True)
            with Vertical(id="about-text"):
                yield Label("▸ Bio", classes="section-title")
                yield Static(PROFILE["bio"])
            with Vertical(id="contact-box"):
                yield Label("▸ Contact", classes="section-title")
                yield Label(f"  ✉  Email   : {PROFILE['email']}", classes="contact-item")
                yield Label(f"  ⌥  GitHub  : {PROFILE['github']}", classes="contact-item")
                yield Label(f"  ◎  Location: {PROFILE['location']}", classes="contact-item")
        yield Footer()


# ─── App ─────────────────────────────────────────────────────────────────────

class PortfolioApp(App):
    """SSH Portfolio — Python + Textual"""

    TITLE = f"{PROFILE['name']} · Portfolio"

    BINDINGS = [
        Binding("d", "toggle_dark", "Toggle dark mode"),
    ]

    CSS = """
    Screen {
        background: $background;
    }
    Header {
        background: $primary-darken-3;
        color: $accent;
    }
    Footer {
        background: $primary-darken-3;
    }
    """

    SCREENS = {
        "home": HomeScreen,
        "projects": ProjectsScreen,
        "skills": SkillsScreen,
        "about": AboutScreen,
    }

    def on_mount(self) -> None:
        self.push_screen("home")

    def action_toggle_dark(self) -> None:
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )


def main():
    app = PortfolioApp()
    app.run()


if __name__ == "__main__":
    main()