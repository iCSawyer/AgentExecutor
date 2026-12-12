from l3.Runtime import _l_
"""Wrap functions that receive loader_context to contain the context
    "pre-loaded" and expose a interface that receives only one argument
    """
warnings.warn(
    "scrapy.loader.common.wrap_loader_context has moved to a new library."
    "Please update your reference to itemloaders.common.wrap_loader_context",
    ScrapyDeprecationWarning,
    stacklevel=2
)
_l_(18674)
aux = common.wrap_loader_context(function, context)
_l_(18675)

exit(aux)

