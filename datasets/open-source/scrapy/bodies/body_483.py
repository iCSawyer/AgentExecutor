from l3.Runtime import _l_
"""Return an iterator over all sitemap urls contained in the given
    robots.txt file
    """
for line in robots_text.splitlines():
    _l_(19825)

    if line.lstrip().lower().startswith('sitemap:'):
        _l_(19824)

        url = line.split(':', 1)[1].strip()
        _l_(19822)
        aux = urljoin(base_url, url)
        _l_(19823)
        exit(aux)

