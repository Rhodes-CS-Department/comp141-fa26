"""Search the public COMP 141 course calendar for matching topics."""

from urllib.request import Request, urlopen
from bs4 import BeautifulSoup

# This is the public course calendar. The scraper looks through its table rows.
url = "https://hongxu.org/courses/comp141-f26/"
request = Request(url, headers={"User-Agent": "COMP141 classroom demonstration"})

# Download the webpage text. A timeout avoids waiting forever if the site is slow.
response = urlopen(request, timeout=15)
page_html = response.read()
response.close()

# BeautifulSoup turns the HTML into a structure we can search.
page = BeautifulSoup(page_html, "html.parser")
search_term = input("Which course topic should I find? ")
search_term = search_term.lower()

# The course schedule is an HTML table. Each row has a date and a topic.
rows = page.find_all("tr")
match_count = 0

for row in rows:
    cells = row.find_all("td")

    # Header rows do not have table data cells, so skip them.
    if len(cells) >= 2:
        date = cells[0].get_text(" ", strip=True)
        topic = cells[1].get_text(" ", strip=True)

        # Search both the date and topic, ignoring uppercase and lowercase.
        if search_term in date.lower() or search_term in topic.lower():
            print(date, "|", topic)
            match_count += 1

if match_count == 0:
    print("No matching course topics were found.")
