"""Turns the snake from Platane/snk into a panda: the head becomes a panda face and the
body alternates black and white. Usage: python panda_snake.py file.svg [file.svg ...]
If the SVG doesn't have the expected shape, it leaves the file untouched."""
import re
import sys

HEAD = (
    '<g class="s s0">'
    '<circle cx="3.2" cy="3" r="2.6" style="fill:#111"/>'
    '<circle cx="12.8" cy="3" r="2.6" style="fill:#111"/>'
    '<circle cx="8" cy="8.6" r="7" style="fill:#f5f5f5;stroke:#111;stroke-width:.6"/>'
    '<ellipse cx="5.3" cy="8" rx="2.1" ry="2.6" transform="rotate(25 5.3 8)" style="fill:#111"/>'
    '<ellipse cx="10.7" cy="8" rx="2.1" ry="2.6" transform="rotate(-25 10.7 8)" style="fill:#111"/>'
    '<circle cx="5.6" cy="7.7" r=".8" style="fill:#fff"/>'
    '<circle cx="10.4" cy="7.7" r=".8" style="fill:#fff"/>'
    '<ellipse cx="8" cy="11.4" rx="1.3" ry=".9" style="fill:#111"/>'
    '</g>'
)


def pandify(svg: str) -> str:
    head = re.search(r'<rect class="s s0"[^>]*/>', svg)
    if not head:
        return svg
    svg = svg[:head.start()] + HEAD + svg[head.end():]

    def body(m):
        color = '#111' if int(m.group(1)) % 2 else '#f5f5f5'
        return m.group(0).replace('/>', f' style="fill:{color}"/>')

    return re.sub(r'<rect class="s s([1-9]\d*)"[^>]*/>', body, svg)


for path in sys.argv[1:]:
    with open(path, encoding='utf-8') as f:
        svg = f.read()
    with open(path, 'w', encoding='utf-8') as f:
        f.write(pandify(svg))
