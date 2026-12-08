from bs4 import BeautifulSoup

def render_grid_from_html_AI_A(html_str: str):
    soup = BeautifulSoup(html_str, "html.parser")
    rows = soup.find_all("tr")[1:] # type: ignore
    if not rows:
        return

    coords = {}
    for r in rows:
        cols = [td.get_text(strip=True) for td in r.find_all("td")]  # -1 points for going against instructions: "Do not strip trailing spaces from lines"
        if len(cols) == 3:
            x, char, y = int(cols[0]), cols[1], int(cols[2])
            coords[(x, y)] = char

    if not coords:
        return

    max_x = max(x for x, _ in coords)
    max_y = max(y for _, y in coords)

    for y in range(max_y + 1):  # nicely iterates y starting at 0 to max y
        # prints each character at current y point in loop as it iterates through x points
        line = "".join(coords.get((x, y), " ") for x in range(max_x + 1)) 
        print(line) # cleanly prints the entire line with printed charachters and " "s at points where no character is secified.


