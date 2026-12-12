from l3.Runtime import _l_
"""Return the number of extra empty lines before and after the `current_line`.

        This is for separating `def`, `async def` and `class` with extra empty
        lines (two on module-level).
        """
before, after = self._maybe_empty_lines(current_line)
_l_(18219)
previous_after = self.previous_block.after if self.previous_block else 0
_l_(18220)
before = (
    # Black should not insert empty lines at the beginning
    # of the file
    0
    if self.previous_line is None
    else before - previous_after
)
_l_(18221)
block = LinesBlock(
    mode=self.mode,
    previous_block=self.previous_block,
    original_line=current_line,
    before=before,
    after=after,
)
_l_(18222)

# Maintain the semantic_leading_comment state.
if current_line.is_comment:
    _l_(18227)

    if self.previous_line is None or (
        not self.previous_line.is_decorator
        # `or before` means this comment already has an empty line before
        and (not self.previous_line.is_comment or before)
        and (self.semantic_leading_comment is None or before)
    ):
        _l_(18224)

        self.semantic_leading_comment = block
        _l_(18223)
elif not current_line.is_decorator or before:
    _l_(18226)

    self.semantic_leading_comment = None
    _l_(18225)

self.previous_line = current_line
_l_(18228)
self.previous_block = block
_l_(18229)
aux = block
_l_(18230)
exit(aux)

