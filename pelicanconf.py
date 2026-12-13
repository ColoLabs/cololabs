AUTHOR = 'Hernan J. Larrea'
# Used in <title>, feeds and social metadata. The sidebar heading stays hidden
# (the logo already shows the name); set SHOW_SITENAME_IN_SIDEBAR = True to show it.
SITENAME = 'ColoLabs'
SHOW_SITENAME_IN_SIDEBAR = False
SITEURL = ""

I18N_TEMPLATES_LANG = "en"

MAIN_MENU = True
SITELOGO = SITEURL + "/images/darkLogo.png"
FAVICON = SITEURL + "/images/favicon.ico"
ASSET_VERSION = '20260722-4'
PATH = "content"

TIMEZONE = 'America/Argentina/Buenos_Aires'

DEFAULT_LANG = 'en'

# Feed generation is usually not desired when developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

THEME = "themes/svbhack"
ROUND_USER_LOGO = False
USER_LOGO_URL = SITEURL + "/images/darkLogo.png"
ARTICLE_PATHS = ['articles']
STATIC_PATHS = ['images', 'extra/CNAME', 'extra/.nojekyll']
EXTRA_PATH_METADATA = {
    'extra/CNAME': {'path': 'CNAME'},
    'extra/.nojekyll': {'path': '.nojekyll'},
}
DISPLAY_PAGES_ON_MENU = True
DISPLAY_CATEGORIES_ON_MENU = True
MENUITEMS = (
    ('Home', SITEURL + '/'),
)


# Blogroll
#LINKS = (
#    ("Pelican", "https://getpelican.com/"),
#    ("Python.org", "https://www.python.org/"),
#    ("Jinja2", "https://palletsprojects.com/p/jinja/"),
#    ("You can modify those links in your config file", "#"),
#)

# Social widget
SOCIAL = (
    ("Larrea", "https://larrea.com.ar"),
    ("GitHub", "https://github.com/hjlarrea"),
    ("LinkedIn", "https://linkedin.com/in/hjlarrea"),
    ("YouTube","https://youtube.com/@cololabs")
)

DEFAULT_PAGINATION = 10

# Categories kept off the home page (index.html and its pagination). They still
# have their category page and appear in archives, tags, feeds and the sitemap.
# Names must match the "Category:" metadata exactly. See plugins/home_exclusions.py.
HOME_EXCLUDED_CATEGORIES = ['Random']

# SEO and social previews (see themes/svbhack/templates/modules/seo.html)
SITE_DESCRIPTION = 'Posts and writings by Hernan J. Larrea'
SEO_OG_LOCALES = {'en': 'en_US', 'es': 'es_AR'}
# Fallback og:image when an article/page has no "Image:" metadata. Paths are
# relative to SITEURL. Ideally replace with a 1200x630 ColoLabs image.
SEO_DEFAULT_IMAGE = {
    'path': 'images/larrea.png',
    'width': 555,
    'height': 568,
    'alt': 'Hernan J. Larrea logo',
}
SEO_PUBLISHER_LOGO = 'images/darkLogo.png'
SEO_AUTHOR_PAGE = 'pages/about.html'
SEO_AUTHOR_SAME_AS = (
    'https://larrea.com.ar',
    'https://github.com/hjlarrea',
    'https://linkedin.com/in/hjlarrea',
)

# sitemap.xml (pelican-sitemap namespace plugin, pinned in requirements.txt)
PLUGIN_PATHS = ['plugins']
PLUGINS = ['pelican.plugins.sitemap', 'redirects', 'home_exclusions']
SITEMAP = {
    'format': 'xml',
    'exclude': [r'^tag/', r'^author/', r'^tags\.html$', r'^authors\.html$', r'^categories\.html$'],
    'priorities': {'articles': 0.8, 'indexes': 0.5, 'pages': 0.5},
    'changefreqs': {'articles': 'monthly', 'indexes': 'weekly', 'pages': 'monthly'},
}
# pelican-sitemap 1.2.2 emits hreflang links with an invalid "ref" attribute and
# without the self-reference Google requires. Articles already declare hreflang
# in their <head>, so omit translation links from the sitemap.
from pelican.plugins.sitemap import sitemap as _sitemap  # noqa: E402
_sitemap.XML_TRANSLATION = ''

# Moved URLs: old output path -> new output path, both relative to SITEURL.
# plugins/redirects.py writes a noindex meta-refresh stub at each old path
# (GitHub Pages cannot send real 301s). See docs/publishing.md.
REDIRECTS = {
    'content/articles/decidir-sobre-lo-que-creemos.html': 'decidir-sobre-lo-que-creemos.html',
}
# Keep the stubs out of sitemap.xml (the plugin lists every written HTML file).
import re  # noqa: E402
SITEMAP['exclude'] += [r'^' + re.escape(old) + r'$' for old in REDIRECTS]

# Uncomment following line if you want document-relative URLs when developing
# RELATIVE_URLS = True
