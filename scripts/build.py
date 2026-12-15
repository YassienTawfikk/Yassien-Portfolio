"""
Build orchestrator — coordinates content loading, asset copying,
service worker injection, and template rendering.
"""
import os
import shutil
from jinja2 import Environment, FileSystemLoader
from content_loader import load_data, validate_content, process_projects
from mcp_snapshot import write_snapshot
from sw_builder import inject_sw

# ── Configuration ────────────────────────────────────────────
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)

DATA_DIR = os.path.join(PROJECT_ROOT, 'content')
TEMPLATE_DIR = os.path.join(PROJECT_ROOT, 'theme', 'templates')
OUTPUT_DIR = os.path.join(PROJECT_ROOT, 'public')
STATIC_DIR = os.path.join(PROJECT_ROOT, 'theme', 'static')

# Main pages in navigation and footer order: (template, URL, label)
MAIN_PAGES = [
    ('home.html', '/', 'Home'),
    ('research.html', '/research.html', 'Research'),
    ('publications.html', '/publications.html', 'Publications'),
    ('projects.html', '/projects.html', 'Projects'),
    ('credentials.html', '/credentials.html', 'Credentials'),
    ('skills.html', '/skills.html', 'Skills'),
    ('about.html', '/about.html', 'About'),
    ('education.html', '/education.html', 'Education'),
    ('society.html', '/society.html', 'Society'),
    ('contact.html', '/contact.html', 'Contact'),
]


def setup_output():
    """Clean and recreate the output directory, copy static assets."""
    if os.path.exists(OUTPUT_DIR):
        shutil.rmtree(OUTPUT_DIR)
    os.makedirs(OUTPUT_DIR)

    for subdir in ['css', 'js', 'images', 'documents']:
        src = os.path.join(STATIC_DIR, subdir)
        if os.path.exists(src):
            shutil.copytree(src, os.path.join(OUTPUT_DIR, subdir))

    well_known_src = os.path.join(PROJECT_ROOT, 'static', '.well-known')
    if os.path.exists(well_known_src):
        shutil.copytree(well_known_src, os.path.join(OUTPUT_DIR, '.well-known'))


def render_pages(site_data):
    """Render all Jinja2 templates with site data."""
    env = Environment(loader=FileSystemLoader(TEMPLATE_DIR))
    navigation = [(url, label) for _, url, label in MAIN_PAGES]

    def render(template_name, output_name, nav_path, nav_current='page', next_page=None):
        template = env.get_template(template_name)
        html = template.render(
            **site_data, navigation=navigation, nav_path=nav_path,
            nav_current=nav_current, next_page=next_page
        )
        
        output_path = os.path.join(OUTPUT_DIR, output_name)
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html)

    for index, (template_name, url, _) in enumerate(MAIN_PAGES):
        output_name = url.lstrip('/') or 'index.html'
        next_page = navigation[(index + 1) % len(navigation)]
        render(template_name, output_name, url, next_page=next_page)

    render('mcp.html', 'mcp.html', '/mcp.html', next_page=navigation[0])
    render('graduation_project.html', 'projects/graduation-project/index.html',
           '/research.html', nav_current='location')


def build():
    print("Building static site...")

    # 1. Load & validate content
    site_data = load_data(DATA_DIR)
    validate_content(site_data)

    # 2. Process projects into template-ready context
    site_data = process_projects(site_data)
    site_data['papers'] = {
        paper['id']: paper
        for section in site_data['publications']['sections']
        for paper in section['entries']
    }

    # 3. Copy static assets
    setup_output()

    # 4. Inject Service Worker
    inject_sw(PROJECT_ROOT, OUTPUT_DIR)

    # 5. Render pages
    render_pages(site_data)
    write_snapshot(site_data, OUTPUT_DIR)

    print("Build complete. Output in public/")


if __name__ == "__main__":
    build()
