from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)

PHOTOS_DIR = os.path.join(app.static_folder, "photos")

# ─────────────────────────────────────────────
#  CUSTOMIZE YOUR PHOTOBOOK HERE
# ─────────────────────────────────────────────

BIRTHDAY_PERSON = "Sangam"  

# Pages are rendered in order.
# Two types:
#   {"type": "message", "quote": "...", "caption": "optional small text below"}
#   {"type": "photo",   "file": "filename.jpg", "caption": "optional caption"}
#
# You can mix and reorder freely!

PAGES = [
    {
        "type": "message",
        "quote": "To the woman who lights up every room she walks into — happy 30th! 🎉",
        "caption": "With all our love",
    },
    {
        "type": "photo",
        "file": "Trip.jpg",
        "caption": "That trip we'll never forget 🌊",
    },
    {
        "type": "photo",
        "file": "Night.jpg",
        "caption": "Bangalore — where it all began ✨",
    },
    {
        "type": "message",
        "quote": "Thirty looks really, really good on you. But then again, everything does.",
        "caption": "Your biggest fans",
    },
        {
        "type": "photo",
        "file": "remember.jpg",
        "caption": "Remember this day? We do. ❤️",
    },
    {
        "type": "photo",
        "file": "2.JPG",
        "caption": "The day watermelon juice hit different 🍉",
    },
    {
        "type": "message",
        "quote": "We've seen you at your best, your worst, your funniest, and your most vulnerable. And every single version of you has been our favourite.",
        "caption": "Wouldn't have wanted it any other way",
    },
    {
        "type": "photo",
        "file": "fun.jpg",
        "caption": "That trip where we said everything we'd been holding in 🌄",
    },

    {
        "type": "message",
        "quote": "You are braver than you believe, stronger than you seem, and more loved than you'll ever know. Happy birthday, Sangam.",
        "caption": "With all our love, always",
    },
]

# ─────────────────────────────────────────────

@app.route("/")
def index():
    pages_data = []
    for i, page in enumerate(PAGES):
        p = dict(page)
        p["index"] = i
        if page["type"] == "photo":
            photo_path = os.path.join(PHOTOS_DIR, page["file"])
            p["exists"] = os.path.isfile(photo_path)
        pages_data.append(p)

    return render_template(
        "photobook.html",
        pages=pages_data,
        name=BIRTHDAY_PERSON,
        total=len(PAGES),
    )


@app.route("/photos/<filename>")
def photo(filename):
    return send_from_directory(PHOTOS_DIR, filename)


if __name__ == "__main__":
    print(f"\n✨ Photobook for {BIRTHDAY_PERSON} is running!")
    print("   Open → http://localhost:5000\n")
    app.run(debug=True, port=5000)
