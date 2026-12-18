"""Shared navigation for the four independently distributed parts."""
from pypdf.annotations import Link


def append_publication_page(src, out):
    """Preserve the printed folio and rebind Contents to the part cover."""
    leaf = len(out.pages)
    out.add_page(src.pages[-1], excluded_keys=['/Annots'])
    out.add_outline_item('Acknowledgements and rights', leaf)
    out.add_annotation(0, Link(rect=(302,28,352,47),target_page_index=leaf))
    out.set_page_label(leaf, leaf, prefix=str(len(src.pages)))
    for ref in src.pages[-1]['/Annots']:
        item = ref.get_object()
        box = tuple(item['/Rect'])
        if '/Dest' in item:
            out.add_annotation(leaf, Link(rect=box, target_page_index=0))
        else:
            out.add_annotation(leaf, Link(rect=box, url=str(item['/A']['/URI'])))
