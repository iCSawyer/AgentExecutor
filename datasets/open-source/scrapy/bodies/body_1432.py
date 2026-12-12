from l3.Runtime import _l_
"""
        Run a crawler with the provided arguments.

        It will call the given Crawler's :meth:`~Crawler.crawl` method, while
        keeping track of it so it can be stopped later.

        If ``crawler_or_spidercls`` isn't a :class:`~scrapy.crawler.Crawler`
        instance, this method will try to create one using this parameter as
        the spider class given to it.

        Returns a deferred that is fired when the crawling is finished.

        :param crawler_or_spidercls: already created crawler, or a spider class
            or spider's name inside the project to create it
        :type crawler_or_spidercls: :class:`~scrapy.crawler.Crawler` instance,
            :class:`~scrapy.spiders.Spider` subclass or string

        :param args: arguments to initialize the spider

        :param kwargs: keyword arguments to initialize the spider
        """
if isinstance(crawler_or_spidercls, Spider):
    _l_(20424)

    raise ValueError(
        'The crawler_or_spidercls argument cannot be a spider object, '
        'it must be a spider class (or a Crawler object)')
    _l_(20423)
crawler = self.create_crawler(crawler_or_spidercls)
_l_(20425)
aux = self._crawl(crawler, *args, **kwargs)
_l_(20426)
exit(aux)

