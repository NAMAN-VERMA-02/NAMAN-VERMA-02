"""Make the light twin of a dark panel card by swapping GitHub's dark palette for its light one."""
import re

LIGHT = {
    # surfaces and lines
    "#0d1117": "#ffffff", "#161b22": "#f6f8fa", "#21262d": "#eaeef2", "#30363d": "#d0d7de", "#484f58": "#8c959f",
    # text
    "#e6edf3": "#1f2328", "#c9d1d9": "#31363c", "#8b949e": "#59636e",
    # accents, darkened so text in them stays readable on white
    "#a371f7": "#8250df", "#3fb950": "#1a7f37", "#58a6ff": "#0969da", "#f5b942": "#9a6700", "#f2cc60": "#9a6700",
    "#39c5cf": "#1b7c83", "#db61a2": "#bf3989", "#ff7a59": "#c4432b", "#ff9933": "#bc4c00", "#ff6b81": "#cf222e",
    "#61dafb": "#0a7ea4",
    # keycaps: white cap on soft grey sides
    "#3b424c": "#ffffff", "#22272e": "#f0f3f6", "#1c2027": "#d5dbe1", "#0b0d10": "#b4bdc7", "#4b535e": "#d0d7de",
    "#000000": "#9aa4ae", "#4c9fff": "#0a66c2", "#f2b84b": "#bf8700", "#3ddc84": "#1a7f37",
}


def light(svg):
    return re.sub(r"#[0-9a-fA-F]{6}\b", lambda m: LIGHT.get(m.group().lower(), m.group()), svg)


assert light('fill="#0D1117" stroke="#00add8"') == 'fill="#ffffff" stroke="#00add8"'
