

def summarize_invoices(csv_lines: list[str]) -> list[str]:
    if not csv_lines:
        return []

    client_to_amount_owed: dict[str, float] = {}

    for line in csv_lines:
        line_data = line.split(",")

        if len(line_data) != 4:
            # Skip malformed rows: Ignore any line that does not split into 4 parts
            continue

        if line_data[3].strip().lower() != "unpaid":
            continue

        # Skip malformed rows: where amount cannot be converted to a valid non-negative float (>= 0)
        try:
            amount = float(line_data[2].strip())
            if amount <= 0:
                continue
            # Normalize client names: Strip leading/trailing whitespace from client_name and convert to Title Case (.title(), e.g., " acme corp " -> "Acme Corp").
            client_name = line_data[1].strip().title()

        except ValueError:
            print("Oh fuuuuuck")
            continue


        if client_name not in client_to_amount_owed:
            client_to_amount_owed[client_name] = 0

        client_to_amount_owed[client_name] += amount


    # 4. Aggregate & Sort: Sum the unpaid amount per normalized client, then sort clients by total unpaid amount descending, breaking ties alphabetically by client name ascending.

    sorted_unpaid: list[dict] = list(sorted(client_to_amount_owed.items(), key=lambda x: (-x[1], x[0])))
    print(sorted_unpaid)                                                                                   

    # for k,v in summed_clients.items():
    #     my_list.append(f"{k}: ${v}")
        
            

    # return my_list


if __name__ == "__main__":
    summarize_invoices([
    "INV-101, Acme Corp , 250.5 , unpaid",
    "INV-102,Globex,100.00,paid",
    "INV-103,acme corp,49.50,UNPAID",
    "INV-104,Initech,250.50,unpaid",
    "bad-line-missing-fields",
    "INV-105,Globex,75.25,unpaid",
])

"""

Write a Python function summarize_invoices(csv_lines: list[str]) -> list[str] that parses lines of CSV-like invoice data and returns formatted summary lines for unpaid invoices.

Input Format

Each string in csv_lines has 4 comma-separated fields:
invoice_id,client_name,amount,status


Strict Requirements


5. Output format:
	• Format each client as: <Client Name>: $<total:.2f> (e.g., "Acme Corp: $300.00").
	• Return an empty list [] if there are no valid unpaid invoices.
	• Do not mutate csv_lines

Example input: 

csv_lines = [
    "INV-101, Acme Corp , 250.50 , unpaid",
    "INV-102,Globex,100.00,paid",
    "INV-103,acme corp,49.50,UNPAID",
    "INV-104,Initech,300.00,unpaid",
    "bad-line-missing-fields",
    "INV-105,Globex,75.25,unpaid",
]

Example output:

[
    "Acme Corp: $300.00",
    "Initech: $300.00",
    "Globex: $75.25",
]



"""