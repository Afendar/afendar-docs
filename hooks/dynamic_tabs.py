import re
import html
import subprocess

from mkdocs.structure.nav import Section, Page
from datetime import datetime

def on_config(config):
    if config.copyright and "{year}" in config.copyright:
        config.copyright = config.copyright.replace("{year}", str(datetime.now().year))
        
    try:
        version = subprocess.check_output(
            ["git", "describe", "--tags", "--always"],
            stderr=subprocess.DEVNULL
        ).decode("utf-8").strip()
        config.extra["doc_version"] = version
    except Exception:
        pass  # Garde la valeur de mkdocs.yml si Git n'est pas initialisé
    return config

def get_first_url(item):
    if isinstance(item, Page):
        return item.url
    if isinstance(item, Section):
        for child in item.children:
            url = get_first_url(child)
            if url is not None:
                return url
    return None

def find_active_top_section(nav):
    for item in nav.items:
        if isinstance(item, Section) and item.active:
            return item
    return None

def on_page_context(context, page, config, nav):
    active_section = find_active_top_section(nav)
    if not active_section or not active_section.children:
        page.meta['_dynamic_tabs'] = None
        return

    sub_links = []
    # Correction ici : nav.items[0] au lieu de nav.items
    home_url = get_first_url(nav.items[0]) if nav.items else ""
    sub_links.append(("← Accueil", home_url or "", False))

    for child in active_section.children:
        target_url = get_first_url(child)
        if target_url is not None:
            title = child.title if child.title else "Vue d'ensemble"
            sub_links.append((title, target_url, child.active))

    page.meta['_dynamic_tabs'] = sub_links

def on_post_page(output, page, config):
    sub_links = page.meta.get('_dynamic_tabs')
    if not sub_links:
        return output

    depth = len([p for p in page.url.split('/') if p])
    prefix = "../" * depth if depth > 0 else "./"

    items_html = []
    for title, target_url, is_active in sub_links:
        active_class = " md-tabs__item--active" if is_active else ""
        clean_target = (target_url or "").lstrip('/')
        href = f"{prefix}{clean_target}" if clean_target else prefix
        safe_title = html.escape(title)
        items_html.append(
            f'<li class="md-tabs__item{active_class}">'
            f'<a href="{href}" class="md-tabs__link">{safe_title}</a>'
            f'</li>'
        )

    new_list = f'<ul class="md-tabs__list">{"".join(items_html)}</ul>'
    return re.sub(
        r'<ul class="md-tabs__list">.*?</ul>',
        lambda _: new_list,
        output,
        count=1,
        flags=re.DOTALL
    )
