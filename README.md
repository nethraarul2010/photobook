# 🎂 Digital Birthday Photobook

A beautiful, hostable birthday photobook built with Flask.

## Setup

```bash
pip install -r requirements.txt
python app.py
```

Then open → http://localhost:5000

---

## Adding Photos

1. Drop your `.jpg` / `.png` files into the `static/photos/` folder.
2. Reference them in `app.py` under the `PAGES` list.

**Example:**
```python
{"type": "photo", "file": "beach_trip.jpg", "caption": "Summer 2023 🌊"},
```

---

## Customizing Pages

Edit the `PAGES` list in `app.py`. Two page types:

### Photo page
```python
{"type": "photo", "file": "photo1.jpg", "caption": "Optional caption text"}
```

### Message page
```python
{"type": "message", "quote": "Your heartfelt message here.", "caption": "— Your name"}
```

Mix and reorder pages freely — the book renders them in order.

---

## Hosting Online (free)

### Option A — Railway
1. Push this folder to a GitHub repo
2. Go to railway.app → New Project → Deploy from GitHub
3. Done! Railway auto-detects Flask.

### Option B — Render
1. Push to GitHub
2. Go to render.com → New Web Service → connect repo
3. Build command: `pip install -r requirements.txt`
4. Start command: `python app.py`

### Option C — Share locally over Wi-Fi
Change the last line of `app.py` to:
```python
app.run(host='0.0.0.0', port=5000)
```
Then share your local IP (e.g. http://192.168.1.x:5000) with your friend.

---

## Folder Structure

```
photobook/
├── app.py              ← Edit pages & name here
├── requirements.txt
├── README.md
├── templates/
│   └── photobook.html  ← The visual template
└── static/
    └── photos/         ← Drop your photos here
        ├── photo1.jpg
        ├── photo2.jpg
        └── ...
```
