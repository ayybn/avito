from kivy.app import App
from kivy.metrics import dp
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup
from kivy.uix.spinner import Spinner
from kivy.uix.widget import Widget
from kivy.graphics import Color, RoundedRectangle

Window.clearcolor = (0.96, 0.97, 0.98, 1)

TEXT = {
    "ru": {
        "tag":"Покупай и продавай рядом", "search":"Поиск объявлений",
        "categories":"Категории", "all":"Все", "phones":"Телефоны",
        "home":"Главная", "favorites":"Избранное", "add":"＋ Подать объявление",
        "empty":"Пока нет объявлений. Добавь первое!", "fav_empty":"Здесь будут избранные объявления",
        "new":"Новое объявление", "title":"Название товара", "price":"Цена в ₼",
        "city":"Город", "category":"Категория", "publish":"Опубликовать",
        "cancel":"Отмена", "added":"Объявление добавлено", "choose":"Выбери язык",
        "language":"Язык", "details":"Описание", "save":"В избранное",
        "remove":"Убрать из избранного", "allcat":"Все категории",
        "clothes":"Одежда", "homegoods":"Для дома", "cars":"Авто",
        "services":"Услуги", "other":"Другое", "noresults":"Ничего не найдено",
        "currency":"₼"
    },
    "az": {
        "tag":"Yaxınlıqda al və sat", "search":"Elanlarda axtar",
        "categories":"Kateqoriyalar", "all":"Hamısı", "phones":"Telefonlar",
        "home":"Ana səhifə", "favorites":"Seçilmişlər", "add":"＋ Elan yerləşdir",
        "empty":"Hələ elan yoxdur. İlk elanı əlavə et!", "fav_empty":"Seçilmiş elanlar burada olacaq",
        "new":"Yeni elan", "title":"Məhsulun adı", "price":"Qiymət ₼",
        "city":"Şəhər", "category":"Kateqoriya", "publish":"Yerləşdir",
        "cancel":"Ləğv et", "added":"Elan əlavə edildi", "choose":"Dili seç",
        "language":"Dil", "details":"Təsvir", "save":"Seçilmişlərə əlavə et",
        "remove":"Seçilmişlərdən sil", "allcat":"Bütün kateqoriyalar",
        "clothes":"Geyim", "homegoods":"Ev üçün", "cars":"Avtomobil",
        "services":"Xidmətlər", "other":"Digər", "noresults":"Heç nə tapılmadı",
        "currency":"₼"
    },
    "tr": {
        "tag":"Yakınında al ve sat", "search":"İlanlarda ara",
        "categories":"Kategoriler", "all":"Tümü", "phones":"Telefonlar",
        "home":"Ana sayfa", "favorites":"Favoriler", "add":"＋ İlan ver",
        "empty":"Henüz ilan yok. İlk ilanı ekle!", "fav_empty":"Favorilerin burada görünecek",
        "new":"Yeni ilan", "title":"Ürün adı", "price":"Fiyat ₼",
        "city":"Şehir", "category":"Kategori", "publish":"Yayınla",
        "cancel":"İptal", "added":"İlan eklendi", "choose":"Dil seç",
        "language":"Dil", "details":"Açıklama", "save":"Favorilere ekle",
        "remove":"Favorilerden çıkar", "allcat":"Tüm kategoriler",
        "clothes":"Giyim", "homegoods":"Ev için", "cars":"Otomobil",
        "services":"Hizmetler", "other":"Diğer", "noresults":"Sonuç bulunamadı",
        "currency":"₼"
    },
    "en": {
        "tag":"Buy and sell nearby", "search":"Search listings",
        "categories":"Categories", "all":"All", "phones":"Phones",
        "home":"Home", "favorites":"Favorites", "add":"＋ Post an ad",
        "empty":"No listings yet. Add the first one!", "fav_empty":"Your favorites will appear here",
        "new":"New listing", "title":"Product title", "price":"Price in ₼",
        "city":"City", "category":"Category", "publish":"Publish",
        "cancel":"Cancel", "added":"Listing added", "choose":"Choose language",
        "language":"Language", "details":"Description", "save":"Add to favorites",
        "remove":"Remove from favorites", "allcat":"All categories",
        "clothes":"Clothing", "homegoods":"Home", "cars":"Cars",
        "services":"Services", "other":"Other", "noresults":"No results found",
        "currency":"₼"
    }
}

CATEGORIES = ["phones", "clothes", "homegoods", "cars", "services", "other"]
CATEGORY_LABELS = {
    "phones":{"ru":"Телефоны","az":"Telefonlar","tr":"Telefonlar","en":"Phones"},
    "clothes":{"ru":"Одежда","az":"Geyim","tr":"Giyim","en":"Clothing"},
    "homegoods":{"ru":"Для дома","az":"Ev üçün","tr":"Ev için","en":"Home"},
    "cars":{"ru":"Авто","az":"Avtomobil","tr":"Otomobil","en":"Cars"},
    "services":{"ru":"Услуги","az":"Xidmətlər","tr":"Hizmetler","en":"Services"},
    "other":{"ru":"Другое","az":"Digər","tr":"Diğer","en":"Other"}
}

class Surface(BoxLayout):
    def __init__(self, color=(1,1,1,1), radius=16, **kwargs):
        super().__init__(**kwargs)
        with self.canvas.before:
            Color(*color)
            self.bg = RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(radius)])
        self.bind(pos=self._update_bg, size=self._update_bg)
    def _update_bg(self, *args):
        self.bg.pos = self.pos
        self.bg.size = self.size

class MarketplaceApp(App):
    def build(self):
        self.lang = "ru"
        self.page = "home"
        self.query = ""
        self.category = "all"
        self.favorites = set()
        self.listings = [
            {"id":1,"title":"iPhone 13, 128 GB","price":"850","city":"Баку","category":"phones","description":"В хорошем состоянии."},
            {"id":2,"title":"Samsung Galaxy A54","price":"520","city":"Гянджа","category":"phones","description":"Полный комплект."},
            {"id":3,"title":"Кроссовки","price":"45","city":"Сумгаит","category":"clothes","description":"Почти новые."}
        ]
        self.next_id = 4
        self.render()
        return self.root

    def t(self, key):
        return TEXT[self.lang].get(key, key)

    def label(self, value, size=14, color=(0.12,0.16,0.22,1), bold=False, height=None):
        w = Label(text=str(value), font_size=sp(size), color=color, bold=bold,
                  halign="left", valign="middle", size_hint_y=None if height else 1,
                  height=dp(height) if height else None)
        w.bind(size=lambda inst, val: setattr(inst, "text_size", (val[0], None)))
        return w

    def btn(self, value, callback, bg=(0.10,0.38,0.92,1), height=44):
        b = Button(text=value, size_hint_y=None, height=dp(height),
                   background_normal="", background_color=bg,
                   color=(1,1,1,1), font_size=dp(14), bold=True)
        b.bind(on_release=lambda *_: callback())
        return b

    def render(self):
        root = BoxLayout(orientation="vertical", padding=dp(16), spacing=dp(10))
        header = BoxLayout(size_hint_y=None, height=dp(48), spacing=dp(8))
        brand = BoxLayout(orientation="vertical")
        brand.add_widget(self.label("avito.az", 25, (0.08,0.30,0.78,1), True))
        brand.add_widget(self.label(self.t("tag"), 10, (0.42,0.47,0.54,1)))
        header.add_widget(brand)
        header.add_widget(self.btn("🌐 " + self.lang.upper(), self.language_popup,
                                   bg=(0.88,0.91,0.96,1), height=42))
        header.children[0].color = (0.12,0.16,0.22,1)
        root.add_widget(header)

        if self.page == "home":
            self.home_view(root)
        elif self.page == "favorites":
            self.favorites_view(root)

        nav = BoxLayout(size_hint_y=None, height=dp(52), spacing=dp(8))
        nav.add_widget(self.btn("⌂  " + self.t("home"), lambda:self.go("home"),
                                bg=(0.10,0.38,0.92,1) if self.page=="home" else (0.35,0.40,0.48,1)))
        nav.add_widget(self.btn("♡  " + self.t("favorites"), lambda:self.go("favorites"),
                                bg=(0.10,0.38,0.92,1) if self.page=="favorites" else (0.35,0.40,0.48,1)))
        root.add_widget(nav)
        self.root = root

    def home_view(self, root):
        search = TextInput(hint_text=self.t("search"), multiline=False, size_hint_y=None,
                           height=dp(46), padding=[dp(12),dp(12)],
                           background_normal="", background_active="",
                           background_color=(1,1,1,1), foreground_color=(0.12,0.16,0.22,1))
        search.text = self.query
        search.bind(text=self.on_search)
        root.add_widget(search)

        root.add_widget(self.label(self.t("categories"), 17, bold=True, height=28))
        cats = GridLayout(cols=3, spacing=dp(6), size_hint_y=None, height=dp(90))
        cats.bind(minimum_height=cats.setter("height"))
        for key in ["all"] + CATEGORIES[:5]:
            label = self.t(key) if key != "all" else self.t("all")
            color = (0.10,0.38,0.92,1) if self.category == key else (0.88,0.91,0.96,1)
            text_color = (1,1,1,1) if self.category == key else (0.18,0.22,0.28,1)
            b = Button(text=label, background_normal="", background_color=color,
                       color=text_color, font_size=dp(12))
            b.bind(on_release=lambda _, k=key:self.set_category(k))
            cats.add_widget(b)
        root.add_widget(cats)
        root.add_widget(self.btn(self.t("add"), self.add_popup, height=48))
        root.add_widget(self.label(self.t("allcat") if self.category=="all" else self.t(self.category), 17, bold=True, height=30))

        scroll = ScrollView()
        items = GridLayout(cols=1, spacing=dp(9), size_hint_y=None, padding=[0,0,0,dp(8)])
        items.bind(minimum_height=items.setter("height"))
        found = self.filtered()
        for item in found:
            items.add_widget(self.listing_card(item))
        if not found:
            items.add_widget(self.label(self.t("noresults"), 14, height=60))
        scroll.add_widget(items)
        root.add_widget(scroll)

    def filtered(self):
        result = self.listings
        if self.category != "all":
            result = [x for x in result if x["category"] == self.category]
        if self.query.strip():
            q = self.query.lower()
            result = [x for x in result if q in (x["title"]+" "+x["city"]).lower()]
        return result

    def listing_card(self, item):
        card = Surface(orientation="vertical", padding=dp(12), spacing=dp(5),
                       size_hint_y=None, height=dp(112), color=(1,1,1,1))
        top = BoxLayout(size_hint_y=None, height=dp(28))
        top.add_widget(self.label(item["title"], 15, bold=True))
        heart = "♥" if item["id"] in self.favorites else "♡"
        top.add_widget(self.btn(heart, lambda i=item:self.toggle_fav(i["id"]),
                                bg=(0.90,0.93,0.98,1), height=30))
        card.add_widget(top)
        card.add_widget(self.label(item["price"]+" ₼", 18, (0.08,0.30,0.78,1), True, 27))
        card.add_widget(self.label("📍 "+item["city"]+"  ·  "+CATEGORY_LABELS[item["category"]][self.lang], 11, (0.43,0.48,0.55,1), height=22))
        return card

    def favorites_view(self, root):
        root.add_widget(self.label(self.t("favorites"), 21, bold=True, height=36))
        scroll = ScrollView()
        items = GridLayout(cols=1, spacing=dp(9), size_hint_y=None)
        items.bind(minimum_height=items.setter("height"))
        selected = [x for x in self.listings if x["id"] in self.favorites]
        if selected:
            for item in selected:
                items.add_widget(self.listing_card(item))
        else:
            items.add_widget(self.label(self.t("fav_empty"), 14, height=80))
        scroll.add_widget(items)
        root.add_widget(scroll)

    def go(self, page):
        self.page = page
        self.render()

    def on_search(self, instance, value):
        self.query = value
        if self.page == "home":
            self.render_search_results(value)

    def render_search_results(self, value):
        # Search updates on the next redraw to keep the interface simple and stable.
        self.query = value

    def set_category(self, key):
        self.category = key
        self.render()

    def toggle_fav(self, item_id):
        if item_id in self.favorites:
            self.favorites.remove(item_id)
        else:
            self.favorites.add(item_id)
        self.render()

    def language_popup(self):
        content = BoxLayout(orientation="vertical", spacing=dp(8), padding=dp(12))
        for code, name in [("ru","Русский"),("az","Azərbaycan"),("tr","Türkçe"),("en","English")]:
            content.add_widget(self.btn(name, lambda c=code:self.set_language(c)))
        popup = Popup(title=self.t("choose"), content=content, size_hint=(0.8,0.55))
        self._language_popup = popup
        popup.open()

    def set_language(self, code):
        self.lang = code
        self._language_popup.dismiss()
        self.render()

    def add_popup(self):
        content = BoxLayout(orientation="vertical", spacing=dp(8), padding=dp(12))
        title = TextInput(hint_text=self.t("title"), multiline=False, size_hint_y=None, height=dp(44))
        price = TextInput(hint_text=self.t("price"), multiline=False, input_filter="float", size_hint_y=None, height=dp(44))
        city = TextInput(hint_text=self.t("city"), multiline=False, size_hint_y=None, height=dp(44))
        desc = TextInput(hint_text=self.t("details"), multiline=True, size_hint_y=None, height=dp(70))
        cat = Spinner(text=self.t("phones"), values=[CATEGORY_LABELS[k][self.lang] for k in CATEGORIES],
                      size_hint_y=None, height=dp(44))
        content.add_widget(title); content.add_widget(price); content.add_widget(city)
        content.add_widget(desc); content.add_widget(cat)
        actions = BoxLayout(size_hint_y=None, height=dp(44), spacing=dp(8))
        popup = Popup(title=self.t("new"), content=content, size_hint=(0.9,0.82))
        actions.add_widget(self.btn(self.t("cancel"), popup.dismiss, bg=(0.40,0.44,0.50,1)))
        actions.add_widget(self.btn(self.t("publish"), lambda:self.publish(title.text,price.text,city.text,desc.text,cat.text,popup)))
        content.add_widget(actions)
        popup.open()

    def publish(self, title, price, city, desc, cat_label, popup):
        if not title.strip() or not price.strip() or not city.strip():
            return
        category = "other"
        for key in CATEGORIES:
            if CATEGORY_LABELS[key][self.lang] == cat_label:
                category = key
                break
        self.listings.insert(0, {"id":self.next_id,"title":title.strip(),"price":price.strip(),
                                 "city":city.strip(),"category":category,"description":desc.strip()})
        self.next_id += 1
        popup.dismiss()
        self.page = "home"
        self.render()

def sp(value):
    return dp(value)

if __name__ == "__main__":
    MarketplaceApp().run()
