from l3.Runtime import _l_
"""Render a template from the given source string with the given
    context.

    :param source: The source code of the template to render.
    :param context: The variables to make available in the template.
    """
app = current_app._get_current_object()  # type: ignore[attr-defined]
_l_(18214)  # type: ignore[attr-defined]
template = app.jinja_env.from_string(source)
_l_(18215)
aux = _render(app, template, context)
_l_(18216)
exit(aux)

