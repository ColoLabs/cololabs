"""Keep some categories off the home page (HOME_EXCLUDED_CATEGORIES).

Pelican renders index.html as a direct template and paginates the ``articles``
and ``dates`` lists it is given. This plugin filters those two lists for the
``index`` template only, before the writer paginates them, so index2.html,
index3.html, ... and the "Older/Newer Posts" links count only the articles that
are really shown. Category, tag, author and archive pages, feeds and the
articles themselves are untouched.

The filter runs on Pelican's default-language list (one entry per article, EN
when both versions exist), and an entry is dropped if it or any of its
translations is in an excluded category. Names match the ``Category:``
metadata exactly; a name that matches no category is reported as a warning.
"""
import logging

from pelican import signals

logger = logging.getLogger(__name__)


def _categories(article):
    return {item.category.name
            for item in [article, *getattr(article, 'translations', ())]}


def _filter_home(generator):
    excluded = set(generator.settings.get('HOME_EXCLUDED_CATEGORIES') or ())
    if not excluded:
        return

    known = {category.name for category, _ in generator.categories}
    for name in sorted(excluded - known):
        logger.warning('HOME_EXCLUDED_CATEGORIES: no category named %r', name)

    def on_home(article):
        return not (_categories(article) & excluded)

    generate_direct_templates = generator.generate_direct_templates

    def generate_direct_templates_without_excluded(write):
        def write_template(*args, **kwargs):
            if kwargs.get('template_name') == 'index':
                kwargs['articles'] = [a for a in kwargs['articles'] if on_home(a)]
                kwargs['dates'] = [a for a in kwargs['dates'] if on_home(a)]
            return write(*args, **kwargs)
        return generate_direct_templates(write_template)

    generator.generate_direct_templates = generate_direct_templates_without_excluded


def register():
    signals.article_generator_finalized.connect(_filter_home)
