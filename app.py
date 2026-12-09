import os

from flask import Flask, render_template


app = Flask(__name__, template_folder="templates", static_folder="static")

PRODUCTS = (
    {
        "name": "OddMuse Tote Bag",
        "category": "TAS KANVAS",
        "description": "Tas kanvas putih dengan logo OddMuse untuk menemani aktivitas sehari-hari.",
        "image": "oddmuse-tote.png",
        "alt": "Tas kanvas putih dengan logo OddMuse",
        "label": "01 / DAILY CARRY",
        "price": "Rp 17.000",
    },
    {
        "name": "OddMuse Sticker Set",
        "category": "STIKER",
        "description": "Tiga desain stiker OddMuse untuk memberi sentuhan personal pada barang favoritmu.",
        "image": "oddmuse-stickers.png",
        "alt": "Tiga desain stiker logo OddMuse, globe, dan OM",
        "label": "02 / LITTLE DETAILS",
        "price": "Rp 5.000 / 3 pcs",
    },
    {
        "name": "Gantungan Kunci Custom",
        "category": "GANTUNGAN KUNCI",
        "description": "Gantungan tali rajut dengan pilihan warna dan aksesori yang bisa disesuaikan.",
        "image": "oddmuse-keychains.png",
        "alt": "Tiga gantungan kunci tali rajut warna hijau, ungu, dan navy",
        "label": "03 / MADE YOURS",
        "price": "Rp 10.000",
    },
)


@app.get("/")
def index():
    return render_template("index.html", products=PRODUCTS)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    app.run(host="0.0.0.0", port=port)
