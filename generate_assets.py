import os

def create_svg(filename, width, height, is_dark, content):
    bg_color = "#0d1117" if is_dark else "#ffffff"
    text_color = "#c9d1d9" if is_dark else "#24292f"
    accent_color = "#58a6ff" if is_dark else "#0969da"
    grid_color = "#30363d" if is_dark else "#e1e4e8"
    
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
    <defs>
        <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
            <rect width="40" height="40" fill="none" stroke="{grid_color}" stroke-width="0.5" stroke-dasharray="2,2"/>
        </pattern>
        <pattern id="dots" x="0" y="0" width="20" height="20" patternUnits="userSpaceOnUse">
            <circle cx="2" cy="2" r="1.5" fill="{grid_color}" opacity="0.5"/>
        </pattern>
        <linearGradient id="grad1" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" style="stop-color:{accent_color};stop-opacity:1" />
            <stop offset="100%" style="stop-color:#b392f0;stop-opacity:1" />
        </linearGradient>
        <clipPath id="type1">
            <rect x="0" y="0" width="0" height="{height}">
                <animate attributeName="width" from="0" to="{width}" dur="0.8s" begin="0.5s" fill="freeze" />
            </rect>
        </clipPath>
        <clipPath id="type2">
            <rect x="0" y="0" width="0" height="{height}">
                <animate attributeName="width" from="0" to="{width}" dur="0.8s" begin="1.5s" fill="freeze" />
            </rect>
        </clipPath>
        <clipPath id="type3">
            <rect x="0" y="0" width="0" height="{height}">
                <animate attributeName="width" from="0" to="{width}" dur="1s" begin="2.5s" fill="freeze" />
            </rect>
        </clipPath>
        <clipPath id="pop1">
            <rect x="0" y="0" width="0" height="{height}">
                <animate attributeName="width" from="0" to="{width}" dur="0.01s" begin="2.5s" fill="freeze" />
            </rect>
        </clipPath>
        <clipPath id="pop2">
            <rect x="0" y="0" width="0" height="{height}">
                <animate attributeName="width" from="0" to="{width}" dur="0.01s" begin="2.7s" fill="freeze" />
            </rect>
        </clipPath>
        <clipPath id="pop3">
            <rect x="0" y="0" width="0" height="{height}">
                <animate attributeName="width" from="0" to="{width}" dur="0.01s" begin="2.9s" fill="freeze" />
            </rect>
        </clipPath>
    </defs>
    <rect width="{width}" height="{height}" fill="{bg_color}" rx="8" />
    <rect width="{width}" height="{height}" fill="url(#grid)" rx="8" />
    <style>
        .title {{ font: 700 28px 'Fira Code', 'Courier New', monospace; fill: {text_color}; letter-spacing: -0.5px; }}
        .subtitle {{ font: 400 16px 'Fira Code', 'Courier New', monospace; fill: {text_color}; opacity: 0.7; }}
        .mono {{ font: 400 14px 'Fira Code', 'Courier New', monospace; fill: {text_color}; }}
        .mono-small {{ font: 400 12px 'Fira Code', 'Courier New', monospace; fill: {text_color}; opacity: 0.6; }}
        .accent {{ fill: {accent_color}; font-weight: 600; }}
        .highlight {{ font: 600 14px 'Segoe UI', Ubuntu, Sans-Serif; fill: {accent_color}; }}
        .text {{ font: 400 15px 'Segoe UI', Ubuntu, Sans-Serif; fill: {text_color}; }}
        .box {{ fill: {bg_color}; stroke: {grid_color}; stroke-width: 1; rx: 6px; }}
    </style>
    {content}
    <rect width="{width}" height="{height}" fill="none" stroke="{grid_color}" stroke-width="2" rx="8" />
</svg>"""
    with open(filename, "w", encoding="utf-8") as f:
        f.write(svg)

def create_transparent_svg(filename, width, height, is_dark, content):
    text_color = "#c9d1d9" if is_dark else "#24292f"
    accent_color = "#58a6ff" if is_dark else "#0969da"
    
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
    <style>
        .title {{ font: 700 28px 'Fira Code', 'Courier New', monospace; fill: {text_color}; letter-spacing: -0.5px; }}
    </style>
    {content}
</svg>"""
    with open(filename, "w", encoding="utf-8") as f:
        f.write(svg)

def create_card_svg(filename, width, height, is_dark, content, is_live=False, delay="3.5s"):
    bg_color = "#0d1117" if is_dark else "#ffffff"
    text_color = "#c9d1d9" if is_dark else "#24292f"
    accent_color = "#58a6ff" if is_dark else "#0969da"
    grid_color = "#30363d" if is_dark else "#e1e4e8"
    
    border_color = "#238636" if is_live else grid_color
    border_width = "2" if is_live else "1"
    
    live_bg = f'<rect width="{width}" height="{height}" fill="#238636" fill-opacity="0.05" rx="8" />' if is_live else ""
    
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
    <g opacity="0">
        <animate attributeName="opacity" from="0" to="1" dur="0.6s" begin="{delay}" fill="freeze" />
        <animateTransform attributeName="transform" type="translate" from="0 10" to="0 0" dur="0.6s" begin="{delay}" fill="freeze" />
        <rect width="{width}" height="{height}" fill="{bg_color}" rx="8" />
        {live_bg}
        <style>
            .mono {{ font: 400 14px 'Fira Code', 'Courier New', monospace; fill: {text_color}; }}
            .mono-small {{ font: 400 11.5px 'Fira Code', 'Courier New', monospace; fill: {text_color}; opacity: 0.6; }}
            .accent {{ fill: {accent_color}; font-weight: 600; }}
        </style>
        {content}
        <rect width="{width}" height="{height}" fill="none" stroke="{border_color}" stroke-width="{border_width}" rx="8" />
    </g>
</svg>"""
    with open(filename, "w", encoding="utf-8") as f:
        f.write(svg)

def generate_header(is_dark):
    accent = "#58a6ff" if is_dark else "#0969da"
    content = f"""
    <rect x="0" y="0" width="10" height="180" fill="url(#grad1)" rx="4"/>
    
    <!-- Laser Sweeper Animation -->
    <line x1="0" y1="0" x2="800" y2="0" stroke="{accent}" stroke-width="2" opacity="0.2">
        <animate attributeName="y1" values="0; 200; 0" dur="4s" repeatCount="indefinite" />
        <animate attributeName="y2" values="0; 200; 0" dur="4s" repeatCount="indefinite" />
    </line>

    <g transform="translate(50, 50)">
        <text class="title" x="0" y="0">VEDANT_ADULKAR</text>
        <g clip-path="url(#type1)">
            <text class="mono" x="0" y="30">&gt; <tspan fill="{accent}">sys.role</tspan> = "Data / AI Engineer"</text>
        </g>
        <g clip-path="url(#type2)">
            <text class="mono" x="0" y="55">&gt; <tspan fill="{accent}">sys.specialty</tspan> = ["LLMs", "RAG", "Enterprise AI Systems"]</text>
        </g>
        <g clip-path="url(#type3)">
            <text class="mono" x="0" y="80">&gt; <tspan fill="{accent}">sys.status</tspan> = "Infusing intelligent AI technologies for global clients."<tspan fill="{accent}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite" />█</tspan></text>
        </g>
        
        <!-- Live Links Section popping up at 3.5s -->
        <g transform="translate(0, 115)" opacity="0">
            <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="3.5s" fill="freeze" />
            <animateTransform attributeName="transform" type="translate" from="0 125" to="0 115" dur="0.5s" begin="3.5s" fill="freeze" />
            <rect class="box" x="0" y="-20" width="400" height="30" fill="#238636" fill-opacity="0.1" stroke="#238636"/>
            <circle cx="15" cy="-5" r="4" fill="#238636">
                <animate attributeName="opacity" values="1;0.4;1" dur="2s" repeatCount="indefinite" />
            </circle>
            <text class="mono" x="28" y="0">Live Profile: <tspan class="accent">profile-site-2-0.onrender.com</tspan></text>
        </g>
    </g>
    <rect x="700" y="20" width="80" height="140" fill="url(#dots)"/>
    """
    path = "assets/dark/header.svg" if is_dark else "assets/header.svg"
    create_svg(path, 800, 200, is_dark, content)

def generate_whoami(is_dark):
    accent = "#58a6ff" if is_dark else "#0969da"
    content = f"""
    <g transform="translate(30, 40)">
        <text class="title" x="0" y="0">01 — whoami</text>
        <line x1="0" y1="15" x2="740" y2="15" stroke="{accent}" stroke-width="2" stroke-opacity="0.5"/>
        
        <g transform="translate(20, 50)">
            <rect class="box" x="0" y="0" width="700" height="145" />
            <circle cx="20" cy="20" r="5" fill="#ff5f56"/>
            <circle cx="40" cy="20" r="5" fill="#ffbd2e"/>
            <circle cx="60" cy="20" r="5" fill="#27c93f"/>
            <line x1="0" y1="40" x2="700" y2="40" stroke="#30363d" stroke-width="1"/>
            
            <!-- Typewriter effect for command starts at 1.5s -->
            <g clip-path="url(#type2)">
                <text class="mono" x="20" y="65"><tspan class="accent">vedant@core</tspan>:~$ cat professional_summary.log</text>
            </g>
            
            <!-- Output pops out instantly and sequentially after command (2.5s) -->
            <g clip-path="url(#pop1)">
                <text class="mono" x="20" y="90">Experienced Data/AI Engineer specializing in Large Language Models (LLMs) &amp; RAG.</text>
            </g>
            <g clip-path="url(#pop2)">
                <text class="mono" x="20" y="115">Architecting scalable AI infrastructure and delivering robust</text>
            </g>
            <g clip-path="url(#pop3)">
                <text class="mono" x="20" y="140">machine learning solutions for enterprise clients.<tspan fill="{accent}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite" />█</tspan></text>
            </g>
        </g>
    </g>
    """
    path = "assets/dark/whoami.svg" if is_dark else "assets/whoami.svg"
    create_svg(path, 800, 245, is_dark, content)

def generate_experience(is_dark):
    accent = "#58a6ff" if is_dark else "#0969da"
    grid = "#30363d" if is_dark else "#e1e4e8"
    content = f"""
    <g transform="translate(30, 40)">
        <text class="title" x="0" y="0">02 — telemetry_&amp;_timeline</text>
        <line x1="0" y1="15" x2="740" y2="15" stroke="{accent}" stroke-width="2" stroke-opacity="0.5"/>
        
        <!-- Timeline Line -->
        <line x1="40" y1="60" x2="40" y2="280" stroke="{grid}" stroke-width="2" stroke-dasharray="4,4">
            <animate attributeName="stroke-dashoffset" from="20" to="0" dur="1s" repeatCount="indefinite" />
        </line>
        
        <!-- ICRA Analytics pops up at 3.5s -->
        <g transform="translate(40, 80)" opacity="0">
            <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="3.5s" fill="freeze" />
            <animateTransform attributeName="transform" type="translate" from="40 90" to="40 80" dur="0.5s" begin="3.5s" fill="freeze" />
            <circle cx="0" cy="0" r="6" fill="{accent}" />
            <circle cx="0" cy="0" r="10" fill="none" stroke="{accent}" stroke-width="1.5">
                <animate attributeName="r" values="8;16;8" dur="3s" repeatCount="indefinite"/>
                <animate attributeName="opacity" values="1;0;1" dur="3s" repeatCount="indefinite"/>
            </circle>
            <text class="mono accent" x="25" y="-5">Data / AI Engineer @ ICRA Analytics - Fintellix</text>
            <text class="mono-small" x="25" y="15">1+ Years • Building Enterprise AI Systems • LLMs • RAG Models</text>
            
            <rect class="box" x="20" y="25" width="650" height="30" fill="{accent}" fill-opacity="0.05" stroke-opacity="0"/>
            <text class="mono-small" x="30" y="45">&gt; Spearheading the implementation of generative AI architectures for major clients.</text>
        </g>

        <!-- Earlier Work / Evolution pops up at 4.2s -->
        <g transform="translate(40, 180)" opacity="0">
            <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="4.2s" fill="freeze" />
            <animateTransform attributeName="transform" type="translate" from="40 190" to="40 180" dur="0.5s" begin="4.2s" fill="freeze" />
            <circle cx="0" cy="0" r="5" fill="{grid}" />
            <text class="mono" x="25" y="-5" fill="{grid}">Project Evolution &amp; Foundation</text>
            <text class="mono-small" x="25" y="15">Developed multiple AI pipelines including DocQ summarizer &amp; autonomous drones.</text>
            <text class="mono-small" x="25" y="35">Expertise built across Python, ML Algorithms, and APIs.</text>
        </g>
    </g>
    """
    path = "assets/dark/experience.svg" if is_dark else "assets/experience.svg"
    create_svg(path, 800, 300, is_dark, content)


def generate_stack(is_dark):
    accent = "#58a6ff" if is_dark else "#0969da"
    content = f"""
    <g transform="translate(30, 40)">
        <text class="title" x="0" y="0">03 — technical_stack</text>
        <line x1="0" y1="15" x2="740" y2="15" stroke="{accent}" stroke-width="2" stroke-opacity="0.5"/>
        
        <g transform="translate(0, 40)">
            <!-- Column 1 pops up at 4.5s -->
            <g opacity="0">
                <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="4.5s" fill="freeze" />
                <animateTransform attributeName="transform" type="translate" from="0 10" to="0 0" dur="0.5s" begin="4.5s" fill="freeze" />
                <rect class="box" x="0" y="0" width="230" height="140"/>
                <g>
                    <text class="mono accent" x="15" y="25">AI &amp; Models</text>
                    <text class="mono" x="15" y="50">LLMs • RAG</text>
                    <text class="mono" x="15" y="70">TensorFlow • PyTorch</text>
                    <text class="mono" x="15" y="90">Scikit-learn • Keras</text>
                    <text class="mono" x="15" y="110">Hugging Face • Ollama</text>
                </g>
            </g>

            <!-- Column 2 pops up at 4.8s -->
            <g opacity="0">
                <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="4.8s" fill="freeze" />
                <animateTransform attributeName="transform" type="translate" from="0 10" to="0 0" dur="0.5s" begin="4.8s" fill="freeze" />
                <rect class="box" x="250" y="0" width="230" height="140"/>
                <g>
                    <text class="mono accent" x="265" y="25">Core Engineering</text>
                    <text class="mono" x="265" y="50">Python • SQL</text>
                    <text class="mono" x="265" y="70">FastAPI • Flask</text>
                    <text class="mono" x="265" y="90">LangChain • LlamaIndex</text>
                    <text class="mono" x="265" y="110">ChromaDB • Pinecone</text>
                    <text class="mono" x="265" y="130">Playwright</text>
                </g>
            </g>

            <!-- Column 3 pops up at 5.1s -->
            <g opacity="0">
                <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="5.1s" fill="freeze" />
                <animateTransform attributeName="transform" type="translate" from="0 10" to="0 0" dur="0.5s" begin="5.1s" fill="freeze" />
                <rect class="box" x="500" y="0" width="240" height="140"/>
                <g>
                    <text class="mono accent" x="515" y="25">Data &amp; Cloud</text>
                    <text class="mono" x="515" y="50">AWS • Docker • GCP</text>
                    <text class="mono" x="515" y="70">PostgreSQL • MongoDB</text>
                    <text class="mono" x="515" y="90">Git • CI/CD Pipelines</text>
                    <text class="mono" x="515" y="110">Apache Spark • Kafka</text>
                </g>
            </g>
        </g>
    </g>
    """
    path = "assets/dark/stack.svg" if is_dark else "assets/stack.svg"
    create_svg(path, 800, 240, is_dark, content)

def generate_projects(is_dark):
    accent = "#58a6ff" if is_dark else "#0969da"
    bg = "#0d1117" if is_dark else "#ffffff"
    
    # 1. Projects Header (TRANSPARENT SVG so no double box)
    header_content = f"""
    <g transform="translate(30, 40)">
        <text class="title" x="0" y="0">04 — ecosystem</text>
        <line x1="0" y1="15" x2="740" y2="15" stroke="{accent}" stroke-width="2" stroke-opacity="0.5"/>
    </g>
    """
    path_header = "assets/dark/projects_header.svg" if is_dark else "assets/projects_header.svg"
    create_transparent_svg(path_header, 800, 80, is_dark, header_content)

    # 2. Individual Projects as Cards (Width 395px, aligns side-by-side; final live card spans full width)
    projects = [
        {
            "filename": "project_1.svg",
            "title": "AutoPlaytest",
            "desc": "AI UI test agent with live web console.",
            "meta": "Stack: TypeScript / Playwright / Docker",
            "is_live": False,
            "delay": "5.5s",
        },
        {
            "filename": "project_2.svg",
            "title": "ReviveCV",
            "desc": "Git + CI/CD platform for career resumes.",
            "meta": "Stack: FastAPI / React / Ollama",
            "is_live": False,
            "delay": "5.6s",
        },
        {
            "filename": "project_3.svg",
            "title": "DesearchAI",
            "desc": "Multi-agent AI research &amp; debate system.",
            "meta": "Stack: FastAPI / React / FAISS / Ollama",
            "is_live": False,
            "delay": "5.7s",
        },
        {
            "filename": "project_4.svg",
            "title": "KnowAI_v1",
            "desc": "AI Knowledge Assistant integrating LLMs.",
            "meta": "know-ai-news.vercel.app",
            "is_live": True,
            "delay": "5.8s",
        },
        {
            "filename": "project_5.svg",
            "title": "Comment Data Analysis",
            "desc": "API-free YouTube comment NLP dashboard.",
            "meta": "Stack: Python / Streamlit / Plotly",
            "is_live": False,
            "delay": "5.9s",
        },
        {
            "filename": "project_6.svg",
            "title": "Placement Predictor",
            "desc": "ML dashboard for placement probability.",
            "meta": "Stack: Python / Flask / Scikit-learn",
            "is_live": False,
            "delay": "6.0s",
        },
        {
            "filename": "project_7.svg",
            "title": "DocQ",
            "desc": "All format summarizer (Image/PDF/Video).",
            "meta": "Stack: Python / ML / Flask",
            "is_live": False,
            "delay": "6.1s",
        },
        {
            "filename": "project_8.svg",
            "title": "Autonomous Drone GCS",
            "desc": "Ground Control System for Pixhawk drones.",
            "meta": "Stack: Python / OpenCV",
            "is_live": False,
            "delay": "6.2s",
        },
        {
            "filename": "project_9.svg",
            "title": "Voice Assistant",
            "desc": "Voice agent via Speech &amp; OpenAI API.",
            "meta": "Stack: Python / APIs",
            "is_live": False,
            "delay": "6.3s",
        },
        {
            "filename": "project_10.svg",
            "title": "Recipe Recommender",
            "desc": "Suggests recipes from your ingredients.",
            "meta": "Stack: Python / ML / Flask",
            "is_live": False,
            "delay": "6.4s",
        },
    ]

    for proj in projects:
        if proj["is_live"]:
            dot = """<circle cx="15" cy="15" r="5" fill="#238636">
            <animate attributeName="opacity" values="1;0.3;1" dur="2s" repeatCount="indefinite"/>
        </circle>"""
            title_xml = f'<tspan class="accent">{proj["title"]}</tspan> [LIVE]'
            meta_attr = ' fill="#238636"'
        else:
            dot = f'<circle cx="15" cy="15" r="4" fill="{accent}"/>'
            title_xml = f'<tspan class="accent">{proj["title"]}</tspan>'
            meta_attr = ""

        card_content = f"""
    <g transform="translate(10, 10)">
        {dot}
        <text class="mono" x="30" y="20">{title_xml}</text>
        <text class="mono-small" x="30" y="45">{proj["desc"]}</text>
        <text class="mono-small" x="30" y="65"{meta_attr}>{proj["meta"]}</text>
    </g>"""
        out_path = f'assets/dark/{proj["filename"]}' if is_dark else f'assets/{proj["filename"]}'
        create_card_svg(out_path, 395, 95, is_dark, card_content, is_live=proj["is_live"], delay=proj["delay"])

    p11 = """
    <g transform="translate(10, 10)">
        <circle cx="15" cy="15" r="5" fill="#238636">
            <animate attributeName="opacity" values="1;0.3;1" dur="2s" repeatCount="indefinite"/>
        </circle>
        <text class="mono" x="30" y="20"><tspan class="accent">Profile-site-2.0</tspan> [LIVE]</text>
        <text class="mono-small" x="30" y="45">Personal developer portfolio web application (Angular).</text>
        <text class="mono-small" x="30" y="65" fill="#238636">profile-site-2-0.onrender.com</text>
    </g>"""
    create_card_svg("assets/dark/project_11.svg" if is_dark else "assets/project_11.svg", 795, 95, is_dark, p11, is_live=True, delay="6.5s")


def main():
    os.makedirs("assets/dark", exist_ok=True)
    
    for is_dark in [True, False]:
        generate_header(is_dark)
        generate_whoami(is_dark)
        generate_experience(is_dark)
        generate_stack(is_dark)
        generate_projects(is_dark)
        
    print("Assets generated successfully!")

if __name__ == "__main__":
    main()
