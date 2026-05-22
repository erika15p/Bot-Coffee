import re

class NLPEngine:
    def __init__(self):
        self.menu_data = {
            "kopi": {"price": 15000, "emoji": "☕", "desc": "Kopi hitam klasik"},
            "latte": {"price": 20000, "emoji": "🥛", "desc": "Espresso dengan susu steamed"},
            "teh": {"price": 10000, "emoji": "🍵", "desc": "Teh melati hangat"},
            "espresso": {"price": 18000, "emoji": "⚡", "desc": "Shot kopi murni pekat"},
            "sandwich": {"price": 20000, "emoji": "🥪", "desc": "Sandwich ayam dengan saus spesial"},
            "jus jeruk": {"price": 20000, "emoji": "🍊", "desc": "Jus jeruk segar peras"},
            "roti bakar": {"price": 12000, "emoji": "🍞", "desc": "Roti bakar dengan selai kacang"},
            "nasi goreng": {"price": 25000, "emoji": "🍚", "desc": "Nasi goreng spesial dengan telur"},
            "cappuccino": {"price": 22000, "emoji": "☕", "desc": "Kopi dengan busa susu tebal"},
            "matcha latte": {"price": 25000, "emoji": "🍵", "desc": "Matcha latte creamy"},
            "chocolate": {"price": 18000, "emoji": "🍫", "desc": "Cokelat hangat dengan whipped cream"},
            "pasta": {"price": 35000, "emoji": "🍝", "desc": "Spaghetti aglio olio"},
            "milkshake": {"price": 22000, "emoji": "🥤", "desc": "Milkshake vanilla"},
            "kue lapis": {"price": 15000, "emoji": "🍰", "desc": "Kue lapis legit"},
            "americano": {"price": 16000, "emoji": "☕", "desc": "Espresso dengan air panas"},
            "mocha": {"price": 23000, "emoji": "🍫", "desc": "Kopi dengan cokelat"},
            "frappuccino": {"price": 28000, "emoji": "🥤", "desc": "Es kopi blender dengan topping"},
            "donat": {"price": 8000, "emoji": "🍩", "desc": "Donat lembut dengan glaze"},
            "croissant": {"price": 15000, "emoji": "🥐", "desc": "Croissant mentega crispy"},
            "cheesecake": {"price": 22000, "emoji": "🍰", "desc": "Cheesecake New York style"}
        }

        # Regex Patterns
        self.re_number = r"\b(\d+)\b"
        # Membuat pola regex dinamis dari keys menu
        menu_keys = "|".join(self.menu_data.keys())
        self.re_menu = rf"\b({menu_keys})\b"
        self.re_split = r"[,.]|\bdan\b|\b&\b" # Pemisah kalimat (koma, titik, 'dan', '&')

        # Regex untuk pembatalan/pengurangan
        self.re_cancel_all = r"\b(batalkan semua|hapus semua|reset keranjang|kosongkan)\b"
        self.re_reduce = r"\b(batalkan|kurangi|tidak jadi|hapus|cancel)\b"

    def _parse_single_segment(self, text):
        """Helper untuk memproses satu potongan kalimat (misal: '2 teh')"""
        text = text.lower().strip()

        # 1. Cari Item
        item_match = re.search(self.re_menu, text)
        if not item_match:
            return None

        item_key = item_match.group(1)

        # 2. Cari Jumlah (Default 1)
        qty_match = re.search(self.re_number, text)
        qty = int(qty_match.group(1)) if qty_match else 1

        return {
            "item": item_key,
            "qty": qty,
            "price": self.menu_data[item_key]['price'],
            "emoji": self.menu_data[item_key]['emoji']
        }

    def parse_orders(self, full_text):
        """
        Memecah kalimat majemuk: "pesan teh 2, espresso 2"
        Menjadi list orders.
        """
        segments = re.split(self.re_split, full_text)

        found_orders = []
        for segment in segments:
            if segment.strip():
                order = self._parse_single_segment(segment)
                if order:
                    found_orders.append(order)

        return found_orders

    def detect_intent(self, text):
        text = text.lower()
        if re.search(r"\b(reset|ulang|batal semua)\b", text):
            return "RESET_SYSTEM"
        if re.search(self.re_cancel_all, text):
            return "CANCEL_ALL"
        if re.search(self.re_reduce, text):
            return "REDUCE_ITEM"
        if re.search(r"(menu|daftar|apa saja|jual apa|list)", text):
            return "ASK_MENU"
        if re.search(r"\b(selesai|bayar|checkout|cukup)\b", text):
            return "CHECKOUT"
        if re.search(r"\b(ya|yes|oke|betul|siap|baik)\b", text):
            return "YES"
        if re.search(r"\b(tidak|enggak|batal|no|salah)\b", text):
            return "NO"
        return "UNKNOWN"

    def print_menu(self):
        print(self.menu_data)