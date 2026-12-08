"""Write redirect stubs for URLs that moved (REDIRECTS in pelicanconf.py).

GitHub Pages cannot send HTTP 301 responses, so each old path gets a small HTML
page (meta refresh, JavaScript fallback, canonical and noindex) rendered with
the theme's redirect.html. The stubs are plain output files, not content, so
feeds never list them; pelicanconf.py also excludes them from sitemap.xml.
The build fails if an old path is still a content page or a target is unknown.
"""
from pelican import signals
from pelican.generators import Generator


def _content_paths(context):
    """save_as and url of every article and page, including translations."""
    paths = set()
    for key in ('articles', 'pages', 'hidden_articles', 'hidden_pages',
                'drafts', 'draft_pages'):
        for item in context.get(key) or ():
            for content in [item, *getattr(item, 'translations', ())]:
                paths.update({content.save_as, content.url})
    return paths


class RedirectGenerator(Generator):
    def generate_output(self, writer):
        redirects = self.settings.get('REDIRECTS') or {}
        if not redirects:
            return
        known = _content_paths(self.context)
        template = self.get_template('redirect')
        for old_path, new_path in redirects.items():
            old_path, new_path = old_path.lstrip('/'), new_path.lstrip('/')
            if not old_path.endswith('.html') or old_path == new_path:
                raise ValueError(f'Invalid redirect: {old_path!r} -> {new_path!r}')
            if old_path in known:
                raise ValueError(f'Redirect source is still a content page: {old_path}')
            if new_path not in known:
                raise ValueError(f'Redirect target is not a content page: {new_path}')
            writer.write_file(old_path, template, self.context,
                              relative_urls=False, redirect_to=new_path)


def get_generators(pelican_object):
    return RedirectGenerator


def register():
    signals.get_generators.connect(get_generators)
