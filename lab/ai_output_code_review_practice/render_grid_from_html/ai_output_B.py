from bs4 import BeautifulSoup

def render_grid_from_html(html_str):
    soup = BeautifulSoup(html_str, "html.parser")
    rows = soup.find_all("tr")[1:]
    if not rows:
        return

    points = []
    for r in rows:
        cols = [td.text.strip() for td in r.find_all("td")]
        if len(cols) == 3:
            points.append((int(cols[0]), cols[1], int(cols[2])))

    max_x = max(p[0] for p in points)
    max_y = max(p[2] for p in points)

    grid = [[" "] * (max_x + 1)] * (max_y + 1)
    for x, char, y in points:
        grid[y][x] = char

    for row in grid:
        print("".join(row))
