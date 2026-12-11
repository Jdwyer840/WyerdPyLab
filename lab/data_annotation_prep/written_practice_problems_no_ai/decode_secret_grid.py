import requests
from bs4 import BeautifulSoup

def fetch_html(url: str) -> str:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.text # Raw HTML/text

def decode_secret_grid(url: str = "http://localhost:8000/example_table.html") -> str:
    html_response = fetch_html(url)
    soup = BeautifulSoup(html_response, 'html.parser')
    tr_rows = soup.find_all("tr")[1:]  # skips the header row
    cords_dict: dict[tuple[int, int], str] = {}
    for row in tr_rows:
        cols = row.find_all("td")

        if len(cols) != 3:
            continue

        try:
            # Gemini told me i messed up using .text vs get_text(strip=True) and ensuring we are leaving a " " for the cords value
            # and stripping otherwise. Since x and y need to be integers, stripping doesn't matter as the (int) cast will cause a skip
            # of the malformed value.
            x, y = int(cols[0].get_text(strip=True)), int(cols[2].get_text(strip=True))
            cords_dict[(x, y)] = " " if cols[1].get_text() == " " else cols[1].get_text(strip=True)

        except ValueError:
            continue
    
    # If no valid coordinate rows exist, return "".
    if not cords_dict:
        return ""
    
    max_y: int = max(y[1] for y in cords_dict.keys()) + 1
    max_x: int = max(x[0] for x in cords_dict.keys()) + 1
    grid: list[str] = []

    for y in range(0, max_y):
        grid_line = "".join(cords_dict.get((x, y), " ") for x in range(0, max_x))
        grid.append(grid_line)

    return "\n".join(line for line in grid)
            

    """pseudo code: for range of max y then for x to x max check if there is a value, """
    

"""
        4. Build the 2D grid ((0, 0) = top-left):
            • x increases going right (columns), y increases going down (rows).
            • Fill empty coordinates with a single space " ".
            • Preserve exact row widths (do not .strip() trailing spaces from rows).
        5. Return format:
            • Return the grid rows joined by "\n" (no trailing newline at the end).
            • 
        """



if __name__ == "__main__":
    print(decode_secret_grid())




"""
Write a Python function decode_secret_grid(url: str) -> str that fetches an HTML page from url, parses a table of (x, y) character coordinates, and returns the decoded ASCII art message as a single string.

Input Structure (What url Returns)

The HTML page contains a <table> where the first <tr> is a header row (<th> or <td>), and subsequent <tr> rows contain 3 cols in this exact order:
1. x-coordinate (non-negative integer: column index, 0 is left)
2. character (a single character string, e.g., "█", "#", "A")
3. y-coordinate (non-negative integer: row index, 0 is top)
• Example HTML response from url:


Strict Requirements

1. Fetch the URL: Use requests.get(url, timeout=10) and call response.raise_for_status() so HTTP errors fail cleanly.
2. Parse with BeautifulSoup: Use BeautifulSoup(response.text, "html.parser") to locate <tr> rows, skipping the header row.
3. Handle messy/empty cols safely: Skip any malformed row that doesn't have 3 cols or fails integer conversion, and be careful not to accidentally strip an intentional single space character " " if a cell contains <td> </td>!
4. Build the 2D grid ((0, 0) = top-left):
	• x increases going right (columns), y increases going down (rows).
	• Fill empty coordinates with a single space " ".
	• Preserve exact row widths (do not .strip() trailing spaces from rows).
5. Return format:
	• Return the grid rows joined by "\n" (no trailing newline at the end).
	• If no valid coordinate rows exist, return "".

Expected Return Value for the Example HTML Above


"""
# color and i want the above to have color too.