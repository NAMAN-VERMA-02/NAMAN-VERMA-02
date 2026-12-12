import xml.dom.minidom
from prs import classify, clean_title, render_svg, row

assert classify("open", None) == "open"
assert classify("closed", "dolfim-ibm") == "merged"
assert classify("closed", "NAMAN-VERMA-02") is None  # merged it myself: not outside review
assert classify("closed", None) is None              # closed without merging
assert clean_title("fix(local): report counters") == "Report counters"
assert clean_title("Add redaction") == "Add redaction"

pr = {"repo": "a/b", "number": 1, "url": "https://x", "title": "fix: drop <a> & co", "note": "merged 2026-01-01"}
assert "Drop &lt;a> & co" in row(pr)
xml.dom.minidom.parseString(render_svg([pr], [pr]))  # titles with < and & must still give valid SVG
xml.dom.minidom.parseString(render_svg([pr], []))
card = render_svg([pr], [pr] * 7)
assert "+ 2 more waiting for review" in card and "7 in review" in card
xml.dom.minidom.parseString(card)
print("ok")
