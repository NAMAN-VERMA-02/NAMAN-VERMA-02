from prs import classify, clean_title

assert classify("open", None) == "open"
assert classify("closed", "dolfim-ibm") == "merged"
assert classify("closed", "NAMAN-VERMA-02") is None  # merged it myself: not outside review
assert classify("closed", None) is None              # closed without merging
assert clean_title("fix(local): report counters") == "Report counters"
assert clean_title("fix: drop <a> targets") == "Drop &lt;a> targets"
assert clean_title("Add redaction") == "Add redaction"
print("ok")
