"""
answers.py  —  BeautifulSoup Exercise Answer Key
Target file : bookstore.html
"""

from bs4 import BeautifulSoup

with open("bookstore.html", "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f, "html.parser")

# ──────────────────────────────────────────────────
# Exercise 1 — Page Title & Meta Description
# ──────────────────────────────────────────────────
print("=" * 50)
print("Exercise 1 — Title & Meta Description")
print("=" * 50)

title = soup.title.string
meta_desc = soup.find("meta", attrs={"name": "description"})["content"]

print(f"Title      : {title}")
print(f"Description: {meta_desc}")


# ──────────────────────────────────────────────────
# Exercise 2 — Navigation Links
# ──────────────────────────────────────────────────
print("\n" + "=" * 50)
print("Exercise 2 — Navigation Links")
print("=" * 50)

nav = soup.find("nav", id="main-nav")
nav_links = [(a.get_text(strip=True), a["href"]) for a in nav.find_all("a")]

print(nav_links)


# ──────────────────────────────────────────────────
# Exercise 3 — All Book Titles
# ──────────────────────────────────────────────────
print("\n" + "=" * 50)
print("Exercise 3 — All Book Titles")
print("=" * 50)

titles = [h3.get_text(strip=True) for h3 in soup.select(".book .book-title")]

print(titles)


# ──────────────────────────────────────────────────
# Exercise 4 — In Stock vs Out of Stock
# ──────────────────────────────────────────────────
print("\n" + "=" * 50)
print("Exercise 4 — In Stock vs Out of Stock")
print("=" * 50)

for book in soup.find_all("div", class_="book"):
    title    = book.find(class_="book-title").get_text(strip=True)
    stock_el = book.find(class_="stock")
    status   = stock_el.get_text(strip=True)
    label    = "IN STOCK   " if "in-stock" in stock_el["class"] else "OUT OF STOCK"
    print(f"{label}: {title}")


# ──────────────────────────────────────────────────
# Exercise 5 — Book Details as List of Dicts
# ──────────────────────────────────────────────────
print("\n" + "=" * 50)
print("Exercise 5 — Book Details as List of Dicts")
print("=" * 50)

books = []
for book in soup.find_all("div", class_="book"):
    books.append({
        "id":     book["data-id"],
        "genre":  book["data-genre"],
        "title":  book.find(class_="book-title").get_text(strip=True),
        "author": book.find(class_="author-name").get_text(strip=True),
        "price":  book.find(class_="price").get_text(strip=True),
    })

for b in books:
    print(b)


# ──────────────────────────────────────────────────
# Exercise 6 — Cheapest & Most Expensive Book
# ──────────────────────────────────────────────────
print("\n" + "=" * 50)
print("Exercise 6 — Cheapest & Most Expensive")
print("=" * 50)

# Re-use the books list from Exercise 5, convert price to float
priced = []
for book in soup.find_all("div", class_="book"):
    title = book.find(class_="book-title").get_text(strip=True)
    price = float(book.find(class_="price").get_text(strip=True).replace("$", ""))
    priced.append((title, price))

cheapest   = min(priced, key=lambda x: x[1])
expensive  = max(priced, key=lambda x: x[1])

print(f"Cheapest      : {cheapest[0]} — ${cheapest[1]:.2f}")
print(f"Most Expensive: {expensive[0]} — ${expensive[1]:.2f}")


# ──────────────────────────────────────────────────
# Exercise 7 — Reviews Table
# ──────────────────────────────────────────────────
print("\n" + "=" * 50)
print("Exercise 7 — Reviews Table (5-star only)")
print("=" * 50)

table   = soup.find("table", id="reviews-table")
headers = [th.get_text(strip=True).lower() for th in table.find_all("th")]
# headers → ['book title', 'reviewer', 'rating', 'date']

reviews = []
for tr in table.tbody.find_all("tr"):
    cells = [td.get_text(strip=True) for td in tr.find_all("td")]
    reviews.append(dict(zip(["book", "reviewer", "rating", "date"], cells)))

five_star = [r for r in reviews if r["rating"] == "5"]
print("5-star reviews:")
for r in five_star:
    print(f"  {r['reviewer']:6} → {r['book']} ({r['date']})")


# ──────────────────────────────────────────────────
# Exercise 8 — Newsletter Form Fields
# ──────────────────────────────────────────────────
print("\n" + "=" * 50)
print("Exercise 8 — Newsletter Form Fields")
print("=" * 50)

form   = soup.find("form", id="newsletter-form")
fields = []

for tag in form.find_all(["input", "select"]):
    name  = tag.get("name", "")
    ftype = tag.name if tag.name == "select" else tag.get("type", "text")
    fields.append((name, ftype))

hidden_input  = form.find("input", type="hidden")
default_freq  = form.find("option", selected=True)

print(f"Fields      : {fields}")
print(f"Hidden value: {hidden_input['value']}")
print(f"Default freq: {default_freq['value']}")


# ──────────────────────────────────────────────────
# Exercise 9 — Tags per Book
# ──────────────────────────────────────────────────
print("\n" + "=" * 50)
print("Exercise 9 — Tags per Book")
print("=" * 50)

for book in soup.find_all("div", class_="book"):
    title = book.find(class_="book-title").get_text(strip=True)
    tags  = [li.get_text(strip=True) for li in book.select(".tags li")]
    print(f"{title} → {tags}")


# ──────────────────────────────────────────────────
# Exercise 10 — Footer Emails & Links
# ──────────────────────────────────────────────────
print("\n" + "=" * 50)
print("Exercise 10 — Footer Links & Email")
print("=" * 50)

footer = soup.find("footer", id="site-footer")
links  = [(a.get_text(strip=True), a["href"]) for a in footer.find_all("a")]

print("Links:")
for text, href in links:
    print(f"  {text} → {href}")

email_tag = footer.find("a", href=lambda h: h and h.startswith("mailto:"))
email     = email_tag["href"].replace("mailto:", "")
print(f"\nEmail: {email}")
