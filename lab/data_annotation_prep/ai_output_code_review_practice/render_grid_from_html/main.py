"""
    Write a Python function render_grid_from_html(html_str) that parses an HTML table 
    containing columns x-coordinate, character, and y-coordinate (in that exact column 
    order, with a header row). Build and print a 2D character grid where (0, 0) 
    is the top-left corner (x increases going right, y increases going down). Fill empty 
    coordinates with a single space ' '. Do not strip trailing spaces from lines. 
    If the table has no data rows, print nothing.
"""
from lab.data_annotation_prep.ai_output_code_review_practice.render_grid_from_html.ai_output_A import render_grid_from_html_AI_A
from lab.data_annotation_prep.ai_output_code_review_practice.render_grid_from_html.ai_output_B import render_grid_from_html_AI_B


test_html_str = """
<table>
  <tr>
    <th>x-coordinate</th>
    <th>character</th>
    <th>y-coordinate</th>
  </tr>
  <tr>
    <td>0</td>
    <td>H</td>
    <td>0</td>
  </tr>
  <tr>
    <td>1</td>
    <td>I</td>
    <td>1</td>
  </tr>
  <tr>
    <td>2</td>
    <td>!</td>
    <td>0</td>
  </tr>
</table>
"""



if __name__ == "__main__":
    render_grid_from_html_AI_A(test_html_str)
    render_grid_from_html_AI_B(test_html_str)

"""My answer: (Failing answer: Missed 1st bug in B, but spotted other bug after researching)
    1) Response A is better
    2) Response B is bound to fail to print out expected output and A is not. Response B incorrectly generates a 2D column with the following code : 
    grid = [[" "] * (max_x + 1)] * (max_y + 1), that will not work for this sake as it actually creates a list of references to the same list object and cause the same line to be printed on each iteration.
    A overcomes this bug by using a dictionary to record the points to character and iterates using a range of 0 to y's max point, printing the x values using join, but it does fail to not follow the instruction of stripping trailing whitespace as does B
    
    Gemini's summary of how i did:

    • Missed Secondary Crash (ValueError): Response B only checks if not rows:, 
    not if not points:. If a table has an empty <tr> or a row with < 3 <td> cells, points stays empty and max() crashes (Response A safely checks if not coords:).
    • Misread the Whitespace Caveat: Neither model strips trailing spaces when printing lines (print(line) preserves them). The actual flaw in both models is calling .strip() when parsing <td> cells, which turns an intentional space character (<td> </td>) into an empty string "".
    • Clunky Double-Negative Phrasing: Avoid wording like "fail to not follow the instruction"—DataAnnotation grades written English clarity strictly, so state rule violations directly (e.g., "violates the constraint...").
    • What You Nailed: Correctly picked Response A, immediately caught the [[" "]] * n shallow list-reference bug, and respected the strict 3-sentence limit.
    
    """