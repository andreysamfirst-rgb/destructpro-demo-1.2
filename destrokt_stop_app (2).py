# -*- coding: utf-8 -*-
"""
Определение вида деструктивного поведения — «ДеструктСТОП!»
ГУ ЯО ЦПОиПП «Ресурс» / ЯГПУ им. К.Д. Ушинского
"""
import tkinter as tk
from tkinter import font as tkfont

APP_TITLE = "Определение вида деструктивного поведения"

# ---------------- ПАЛИТРА (как в веб-версии) ----------------
BG          = "#f7f5f0"   # фон страницы
CARD        = "#ffffff"   # карточки
BORDER      = "#e3ded4"   # рамки карточек
TEXT        = "#33302b"   # основной текст
MUTED       = "#6b6b6b"   # второстепенный текст
HEAD_1      = "#2b2b2b"   # градиент шапки: от
HEAD_2      = "#4a3f55"   # градиент шапки: до
YELLOW      = "#ffd86b"   # слоган
RED_BTN     = "#e6543e"   # главная кнопка
RED_BTN_H   = "#d14430"   # главная кнопка: наведение
TEAL        = "#2a7f7f"   # выбранный маркер
TEAL_BG     = "#eef7f6"   # фон выбранного маркера
TEAL_BG_H   = "#ddefec"   # выбранный маркер: наведение
HOVER_BG    = "#f6f2ea"   # обычный маркер: наведение
CARD_HOVER  = "#faf8f4"   # карточка результата: наведение
PILL_BG     = "#f2efe7"   # «пилюли» подвидов
CRISIS_FG   = "#a63a2a"   # кризисные маркеры
CRISIS_BG   = "#fff3f0"   # тревожный блок
CRISIS_BD   = "#f3c3b8"
BAR_TRACK   = "#eae4d6"
CHECK_BG    = "#ffffff"
CHECK_BD    = "#cfc8bb"
DISABLED_BG = "#cfc6b8"

FONT_FAMILY = "Segoe UI"

# ---------------- ВИДЫ И ПОДВИДЫ (1:1 с сайтом destruct-stop.resurs-yar.ru) ----------------
# (ключ: (название, цвет полосы, [подвиды]))
TYPES = {
    "A":  ("Раннее проблемное поведение (5-8 лет)", "#d98e2b",
           ["Непослушание", "Школьные прогулы", "Ранние самовольные уходы"]),
    "D":  ("Делинквентное (противоправное) поведение", "#7a5aa8",
           ["Преступления против собственности", "Вандальное граффити",
            "Скулшутинг", "Антиэкстремизм, антитерроризм"]),
    "AD": ("Аддиктивное (зависимое) поведение", "#b34fa0",
           ["Употребление ПАВ", "Компьютерная зависимость", "Интернет-зависимость",
            "Кибер-зависимость", "Пищевая зависимость"]),
    "AG": ("Агрессивное поведение", "#e05a7a",
           ["Антибуллинг", "Кибербуллинг, кибермоббинг", "Агрессивность, жестокость"]),
    "AU": ("Аутоагрессивное поведение", "#4a6fd0",
           ["Суицидальное поведение"]),
    "R":  ("Рискованное поведение", "#2a9a9a",
           ["Зацепинг", "Экстремальные увлечения", "Опасное селфи",
            "Сексуальное рискованное поведение", "Половая неприкосновенность"]),
    "S":  ("Социально-психологическая дезадаптация", "#7d8f3a",
           ["Конфликты", "Изоляция", "Неуспеваемость",
            "Вступление в маргинальные субкультуры", "Уходы, бродяжничество, попрошайничество"]),
}
TYPE_ORDER = ["AU", "AD", "AG", "R", "D", "S", "A"]

# ---------------- МАРКЕРЫ ----------------
# (текст, {вид: вес}, кризисный)
MARKERS = [
    ("Резкие, необоснованные вспышки раздражения и гнева", {"AG": 3, "S": 1}, False),
    ("Драки, жестокость к сверстникам или животным", {"AG": 3, "D": 1}, False),
    ("Участие в травле (буллинге) — как агрессор", {"AG": 3}, False),
    ("Травля (буллинг) в отношении подростка — как жертва", {"AG": 2, "S": 1}, False),
    ("Унизительные сообщения, травля в соцсетях (кибербуллинг)", {"AG": 3}, False),
    ("Конфликты с учителями и одноклассниками становятся постоянными", {"S": 3, "AG": 1}, False),
    ("Замкнутость, отстранение от друзей и близких, самоизоляция", {"S": 2, "AU": 2}, False),
    ("Внушающие тревогу записи и посты в соцсетях, подписки на деструктивные сообщества", {"AU": 2, "R": 1, "AD": 1, "S": 1}, False),
    ("Разговоры о бессмысленности жизни, «устал быть», «всем будет лучше без меня»", {"AU": 5}, True),
    ("Самоповреждения (порезы, ожоги) или следы, которые подросток скрывает", {"AU": 5, "R": 1}, True),
    ("Раздача личных ценных вещей, «прощание», примирение с бывшими врагами", {"AU": 5}, True),
    ("Потеря интереса к учёбе и прежним увлечениям, резкое падение успеваемости", {"S": 2, "AD": 1}, False),
    ("Систематические прогулы занятий без уважительной причины", {"S": 3, "A": 1}, False),
    ("Уходы из дома, бродяжничество, попрошайничество", {"S": 3, "D": 1}, False),
    ("Непослушание, скрытность, побеги из дома (младший возраст)", {"A": 3, "S": 1}, False),
    ("Новая компания со скомпрометированной репутацией, асоциальная группа", {"S": 2, "D": 2}, False),
    ("Интерес к субкультурам или движениям с деструктивной идеологией, символика", {"R": 2, "S": 2, "D": 2}, False),
    ("Признаки употребления ПАВ: запахи, предметы-упаковка, суженные/расширенные зрачки", {"AD": 5}, False),
    ("Интерес к лекарствам, фармакологии, ассортименту аптек", {"AD": 4}, False),
    ("Резкий набор/потеря веса, скрытое переедание или отказ от еды", {"AD": 3, "AU": 1}, False),
    ("Не отрывается от телефона/компьютера, «жизнь» в играх или соцсетях", {"AD": 3}, False),
    ("Тревога при невозможности выйти в сеть, реакция на лайки и комментарии", {"AD": 4}, False),
    ("Постоянные «катания» на внешних поверхностях транспорта (зацепинг)", {"R": 5}, False),
    ("Опасные фото и видео на высоте, рельсах, с огнём (опасное селфи)", {"R": 5}, False),
    ("Экстремальные увлечения с угрозой жизни: заброшки, «руфинг», опасные челленджи", {"R": 4}, False),
    ("Рискованное сексуальное поведение, общение с незнакомыми взрослыми в сети", {"R": 4, "D": 1}, False),
    ("Порча имущества, граффити на чужих стенах, кражи", {"D": 4}, False),
    ("Ложь, версии поведения, которые постоянно меняются и не выдерживают проверки", {"S": 2, "D": 1}, False),
    ("Небрежность к своим вещам и внешнему виду, которой раньше не было", {"S": 1, "AD": 1}, False),
    ("Нарисованные «жуткие» картинки, заштрихованные листы, записи с именами и угрозами", {"AU": 2, "AG": 2}, False),
    ("Внезапная смена стиля одежды, появление тревожащей символики", {"R": 2, "S": 1, "D": 1}, False),
]

MAX_SCORE = {k: 0 for k in TYPES}
for _, w, _ in MARKERS:
    for t, v in w.items():
        MAX_SCORE[t] += v


def mix_hex(c1, c2, t):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))


def animate_bg(widget, target, steps=5, delay=24):
    cur = widget["bg"]
    if cur == target:
        return
    old = getattr(widget, "_anim_after", None)
    if old:
        widget.after_cancel(old)

    def step(i):
        widget.configure(bg=mix_hex(cur, target, i / steps))
        if i < steps:
            widget._anim_after = widget.after(delay, lambda: step(i + 1))
    step(1)


def flow_pills(container, texts, width, font_obj):
    """Раскладывает «пилюли» по строкам, не выходя за ширину."""
    for w in container.winfo_children():
        w.destroy()
    pills = []
    for t in texts:
        p = tk.Label(container, text=t, font=font_obj, bg=PILL_BG, fg=TEXT,
                     padx=9, pady=3)
        pills.append(p)
    container.update_idletasks()
    row = tk.Frame(container, bg=container["bg"])
    row.pack(anchor="w", pady=(0, 4))
    used = 0
    for p in pills:
        pw = p.winfo_reqwidth() + 6
        if used > 0 and used + pw > width:
            row = tk.Frame(container, bg=container["bg"])
            row.pack(anchor="w", pady=(0, 4))
            used = 0
        p.pack(in_=row, side="left", padx=(0, 6), pady=3)
        used += pw


class MarkerCard(tk.Frame):
    def __init__(self, master, app, idx):
        super().__init__(master, bg=CARD, highlightthickness=1,
                         highlightbackground=BORDER, cursor="hand2")
        self.app = app
        self.idx = idx
        self.selected = False
        self.crisis = MARKERS[idx][2]

        self.box = tk.Canvas(self, width=17, height=17, bg=CHECK_BG,
                             highlightthickness=1, highlightbackground=CHECK_BD)
        self.check = self.box.create_text(9, 9, text="✓", fill="#ffffff",
                                          font=(FONT_FAMILY, 10, "bold"), state="hidden")
        f = app.fonts["marker_crisis"] if self.crisis else app.fonts["marker"]
        self.label = tk.Label(self, text=MARKERS[idx][0], font=f, bg=CARD,
                              fg=CRISIS_FG if self.crisis else TEXT,
                              justify="left", anchor="w")
        self.box.pack(side="left", padx=(10, 7), pady=9)
        self.label.pack(side="left", fill="both", expand=True, padx=(0, 10), pady=7)

        for wdg in (self, self.label, self.box):
            wdg.bind("<Button-1>", self.toggle)
            wdg.bind("<Enter>", self.on_enter)
            wdg.bind("<Leave>", self.on_leave)

    @property
    def base_bg(self):
        return TEAL_BG if self.selected else CARD

    def on_enter(self, _):
        animate_bg(self, TEAL_BG_H if self.selected else HOVER_BG)

    def on_leave(self, _):
        animate_bg(self, self.base_bg)

    def toggle(self, _):
        self.selected = not self.selected
        if self.selected:
            self.configure(bg=TEAL_BG, highlightbackground=TEAL)
            self.box.itemconfigure(self.check, state="normal")
            self.box.configure(bg=TEAL, highlightbackground=TEAL)
        else:
            self.configure(bg=CARD, highlightbackground=BORDER)
            self.box.itemconfigure(self.check, state="hidden")
            self.box.configure(bg=CHECK_BG, highlightbackground=CHECK_BD)
        self.app.update_counter()


class ResultCard(tk.Frame):
    def __init__(self, master, app, tkey, pct, main):
        super().__init__(master, bg=CARD, highlightthickness=1,
                         highlightbackground=BORDER)
        self.app = app
        name, color, subs = TYPES[tkey]
        stripe = tk.Frame(self, bg=color, width=5)
        stripe.pack(side="left", fill="y")
        body = tk.Frame(self, bg=CARD)
        body.pack(side="left", fill="both", expand=True, padx=14, pady=10)

        tk.Label(body, text=name, font=app.fonts["res_title"], bg=CARD,
                 fg=TEXT, justify="left", anchor="w").pack(anchor="w")
        if main:
            tk.Label(body, text=f"Совпадение по маркерам: {pct}%",
                     font=app.fonts["res_pct"], bg=CARD, fg=color,
                     justify="left", anchor="w").pack(anchor="w", pady=(3, 5))
            self.bar = tk.Canvas(body, height=5, bg=BAR_TRACK, highlightthickness=0)
            self.bar.pack(fill="x", pady=(0, 8))
            self.bar_pct = pct
            self.bar_color = color
        else:
            self.bar = None
        pill_box = tk.Frame(body, bg=CARD)
        pill_box.pack(anchor="w")
        tk.Label(pill_box, text="Подвиды:", font=app.fonts["res_small"],
                 bg=CARD, fg=TEXT, anchor="w", justify="left").pack(side="left", padx=(0, 8))
        self.pill_box = pill_box
        self.pill_frame = tk.Frame(pill_box, bg=CARD)
        self.pill_frame.pack(side="left")
        flow_pills(self.pill_frame, subs, app.content_width() - 140, app.fonts["pill"])

        tk.Label(body,
                 text=f"→ Перейдите к навигационной карте «{name}» "
                      f"(комплект «ДеструктСТОП!»)",
                 font=app.fonts["res_map"], bg=CARD, fg=color, anchor="w",
                 justify="left").pack(anchor="w", pady=(8, 0))

        for wdg in (self, body):
            wdg.bind("<Enter>", lambda e: animate_bg(self, CARD_HOVER))
            wdg.bind("<Leave>", lambda e: animate_bg(self, CARD))
        self.body = body

    def set_subs(self, subs):
        self._subs = subs

    def relayout(self, width):
        flow_pills(self.pill_frame, self._subs, width, self.app.fonts["pill"])
        if self.bar is not None:
            bar_w = max(60, int(width * 0.92))
            self.bar.configure(width=bar_w)
            self.bar.delete("all")
            self.bar.create_rectangle(0, 0, max(8, int(bar_w * self.bar_pct / 100)), 5,
                                      fill=self.bar_color, width=0)


class App:
    def __init__(self, root):
        self.root = root
        root.title(APP_TITLE)
        root.geometry("1180x820")
        root.minsize(720, 560)
        root.configure(bg=BG)

        fam = FONT_FAMILY if FONT_FAMILY in tkfont.families() else "TkDefaultFont"
        specs = {
            "title":        (fam, 19, "bold"),
            "slogan":       (fam, 11, "bold"),
            "desc":         (fam, 10, "normal"),
            "h2":           (fam, 15, "bold"),
            "hint":         (fam, 9,  "normal"),
            "counter":      (fam, 10, "normal"),
            "marker":       (fam, 10, "normal"),
            "marker_crisis":(fam, 10, "bold"),
            "btn":          (fam, 11, "bold"),
            "res_title":    (fam, 13, "bold"),
            "res_pct":      (fam, 10, "bold"),
            "pill":         (fam, 9,  "normal"),
            "res_small":    (fam, 10, "bold"),
            "res_map":      (fam, 10, "normal"),
            "crisis":       (fam, 10, "normal"),
            "crisis_phone": (fam, 12, "bold"),
            "footer":       (fam, 9,  "normal"),
        }
        self.fonts = {k: tkfont.Font(family=f, size=s, weight=w) for k, (f, s, w) in specs.items()}
        self._font_sizes = {k: (s, w) for k, (f, s, w) in specs.items()}

        # прокрутка
        self.canvas = tk.Canvas(root, bg=BG, highlightthickness=0)
        self.vbar = tk.Scrollbar(root, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.vbar.set)
        self.vbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)
        self.inner = tk.Frame(self.canvas, bg=BG)
        self.canvas.create_window((0, 0), window=self.inner, anchor="nw", tags="inner")
        self.inner.bind("<Configure>", lambda e: self.canvas.configure(
            scrollregion=self.canvas.bbox("all")))
        self.canvas.bind("<Configure>", self._canvas_cfg)
        self.canvas.bind_all("<MouseWheel>", lambda e: self.canvas.yview_scroll(
            -int(e.delta / 120), "units"))
        self.canvas.bind_all("<Button-4>", lambda e: self.canvas.yview_scroll(-1, "units"))
        self.canvas.bind_all("<Button-5>", lambda e: self.canvas.yview_scroll(1, "units"))

        self._resize_job = None
        root.bind("<Configure>", self._root_cfg)

        self._build()

    # ---------- построение ----------
    def _build(self):
        inner = self.inner

        # --- шапка ---
        self.header = tk.Canvas(inner, highlightthickness=0)
        self.header.pack(fill="x", padx=14, pady=(14, 10))
        self.header.bind("<Configure>", lambda e: self._redraw_header())
        self.h_title = self.header.create_text(0, 0, text="ДеструктСТОП! · "
                                               "Определение вида деструктивного поведения",
                                               font=self.fonts["title"], fill="#ffffff",
                                               anchor="nw", justify="left", width=0)
        self.h_slogan = self.header.create_text(0, 0,
                                                text="Останови деструкт! Созидай! "
                                                     "Конструктив меняет реальность.",
                                                font=self.fonts["slogan"], fill=YELLOW,
                                                anchor="nw", justify="left", width=0)
        self.h_desc = self.header.create_text(0, 0,
                                              text="Отметьте наблюдаемые признаки (маркеры) — "
                                                   "и определитель подскажет, к какому виду "
                                                   "деструктивного поведения они чаще всего "
                                                   "относятся. Это скрининг, а не диагноз: "
                                                   "результаты — ориентир для выбора "
                                                   "навигационной карты и обращения к специалисту.",
                                              font=self.fonts["desc"], fill="#e8e4de",
                                              anchor="nw", justify="left", width=0)

        # --- секция 1: маркеры ---
        sec1 = tk.Frame(inner, bg=CARD, highlightthickness=1, highlightbackground=BORDER)
        sec1.pack(fill="x", padx=14, pady=(0, 10))
        box1 = tk.Frame(sec1, bg=CARD)
        box1.pack(fill="x", padx=18, pady=14)
        tk.Label(box1, text="1. Отметьте маркеры", font=self.fonts["h2"],
                 bg=CARD, fg=TEXT, anchor="w", justify="left").pack(anchor="w")
        tk.Label(box1, text="Можно выбрать любое количество. Чем больше отмечено — "
                            "тем точнее результат.",
                 font=self.fonts["hint"], bg=CARD, fg=MUTED, anchor="w",
                 justify="left").pack(anchor="w", pady=(2, 8))
        self.counter = tk.Label(box1, text="Выбрано маркеров: 0",
                                font=self.fonts["counter"], bg=CARD, fg=MUTED,
                                anchor="w", justify="left")
        self.counter.pack(anchor="w", pady=(0, 4))
        self.progress = tk.Canvas(box1, height=6, bg=BAR_TRACK, highlightthickness=0)
        self.progress.pack(fill="x", pady=(0, 10))

        self.markers_box = tk.Frame(box1, bg=CARD)
        self.markers_box.pack(fill="x")
        self.marker_cards = [MarkerCard(self.markers_box, self, i) for i in range(len(MARKERS))]

        # --- секция 2: результат ---
        sec2 = tk.Frame(inner, bg=CARD, highlightthickness=1, highlightbackground=BORDER)
        sec2.pack(fill="x", padx=14, pady=(0, 10))
        box2 = tk.Frame(sec2, bg=CARD)
        box2.pack(fill="x", padx=18, pady=14)
        tk.Label(box2, text="2. Узнайте предполагаемый вид деструкта",
                 font=self.fonts["h2"], bg=CARD, fg=TEXT, anchor="w",
                 justify="left").pack(anchor="w", pady=(0, 10))

        btn_row = tk.Frame(box2, bg=CARD)
        btn_row.pack(anchor="w", pady=(0, 8))
        self.btn_main = tk.Button(btn_row, text="Узнать предполагаемый вид "
                                  "деструктивного поведения", font=self.fonts["btn"],
                                  bg=RED_BTN, fg="#ffffff", relief="flat", bd=0,
                                  padx=18, pady=9, cursor="hand2",
                                  activebackground=RED_BTN_H, activeforeground="#ffffff",
                                  command=self.show_results, state="disabled")
        self.btn_main.pack(side="left")
        self.btn_main.bind("<Enter>", lambda e: self.btn_main["state"] != "disabled"
                           and animate_bg(self.btn_main, RED_BTN_H))
        self.btn_main.bind("<Leave>", lambda e: self.btn_main["state"] != "disabled"
                           and animate_bg(self.btn_main, RED_BTN))
        self.btn_reset = tk.Button(btn_row, text="Сбросить", font=self.fonts["btn"],
                                   bg=CARD, fg=RED_BTN, relief="flat", bd=1,
                                   highlightthickness=1, highlightbackground=RED_BTN,
                                   padx=16, pady=8, cursor="hand2",
                                   activebackground="#fdeeea", activeforeground=RED_BTN,
                                   command=self.reset)
        self.btn_reset.pack(side="left", padx=(10, 0))
        self.btn_reset.bind("<Enter>", lambda e: animate_bg(self.btn_reset, "#fdeeea"))
        self.btn_reset.bind("<Leave>", lambda e: animate_bg(self.btn_reset, CARD))

        self.hint = tk.Label(box2, text="Пока не выбран ни один маркер.",
                             font=self.fonts["hint"], bg=CARD, fg=MUTED,
                             anchor="w", justify="left")
        self.hint.pack(anchor="w")

        self.results = tk.Frame(box2, bg=CARD)
        self.results.pack(fill="x")
        self._result_cards = []
        self._last_selection = None

        # --- тревожный блок ---
        self.crisis_box = tk.Frame(inner, bg=CRISIS_BG, highlightthickness=1,
                                   highlightbackground=CRISIS_BD)
        self.crisis_box.pack_forget()
        crisis_lbl = tk.Label(self.crisis_box, font=self.fonts["crisis"],
                              bg=CRISIS_BG, fg=CRISIS_FG, anchor="w", justify="left",
                              text="⚠️ Среди выбранных маркеров есть признаки риска для жизни "
                                   "и здоровья (суицидальные высказывания, самоповреждение). "
                                   "В этом случае не ждите «точного определения» — обратитесь "
                                   "за помощью сразу: детский телефон доверия "
                                   "8-800-2000-122 (бесплатно, круглосуточно), телефон ГУ ЯО "
                                   "ЦПОиПП «Ресурс» (4852) 72-95-00 — запись на бесплатную "
                                   "консультацию.")
        crisis_lbl.pack(fill="x", padx=16, pady=12)
        self.crisis_lbl = crisis_lbl

        # --- подвал ---
        self.footer1 = tk.Label(inner, font=self.fonts["footer"], bg=BG, fg=MUTED,
                                justify="center",
                                text="Определитель основан на комплекте материалов "
                                     "«ДеструктСТОП!» (ГУ ЯО ЦПОиПП «Ресурс», ЯГПУ им. "
                                     "К.Д. Ушинского).")
        self.footer1.pack(pady=(4, 0))
        self.footer2 = tk.Label(inner, font=self.fonts["footer"], bg=BG, fg=MUTED,
                                justify="center",
                                text="Результат носит ориентировочный характер и не заменяет "
                                     "диагностику специалиста.")
        self.footer2.pack(pady=(0, 14))

        self._apply_layout()

    # ---------- геометрия ----------
    def content_width(self):
        w = self.canvas.winfo_width() - 28 - 36 - 60
        return max(220, w)

    def _canvas_cfg(self, e):
        self.canvas.itemconfigure("inner", width=max(1, e.width - 28))
        self._schedule_layout()

    def _root_cfg(self, e):
        if e.widget is self.root:
            self._schedule_layout()

    def _schedule_layout(self):
        if self._resize_job:
            self.root.after_cancel(self._resize_job)
        self._resize_job = self.root.after(120, self._apply_layout)

    def _apply_layout(self):
        self._resize_job = None
        w = self.canvas.winfo_width()
        if w <= 10:
            return
        # масштаб шрифтов от ширины окна
        s = min(1.18, max(0.82, w / 1250.0))
        for key, (base, weight) in self._font_sizes.items():
            self.fonts[key].configure(size=max(8, round(base * s)), weight=weight)
        self._redraw_header()
        self._relayout_markers(w)
        self.crisis_lbl.configure(wraplength=self.content_width())
        self.footer1.configure(wraplength=max(220, w - 60))
        self.footer2.configure(wraplength=max(220, w - 60))
        if self._last_selection is not None:
            self._render_results(self._last_selection)
        self._update_progress()

    def _redraw_header(self):
        c = self.header
        w = c.winfo_width()
        if w <= 10:
            return
        c.delete("grad")
        pad = 22
        for i in range(w):
            c.create_line(i, 0, i, 400, fill=mix_hex(HEAD_1, HEAD_2, i / max(1, w)), tags="grad")
        tw = w - 2 * pad
        c.itemconfigure(self.h_title, width=tw)
        c.itemconfigure(self.h_slogan, width=tw)
        c.itemconfigure(self.h_desc, width=tw)
        c.coords(self.h_title, pad, 18)
        c.coords(self.h_slogan, pad, 18 + self._th(self.h_title) + 8)
        c.coords(self.h_desc, pad, 18 + self._th(self.h_title) + 8 + self._th(self.h_slogan) + 8)
        total = 18 + self._th(self.h_title) + 8 + self._th(self.h_slogan) + 8 \
            + self._th(self.h_desc) + 20
        c.configure(height=total)

    def _th(self, item):
        b = self.header.bbox(item)
        return (b[3] - b[1]) if b else 0

    def _relayout_markers(self, w):
        cols = 3 if w >= 1000 else (2 if w >= 660 else 1)
        grid_w = w - 28 - 36 - 4
        col_w = (grid_w - (cols - 1) * 10) / cols
        wrap = max(120, int(col_w - 55))
        for c in self.marker_cards:
            c.grid_forget()
        for i in range(cols):
            self.markers_box.columnconfigure(i, weight=1, uniform="col")
        for i, c in enumerate(self.marker_cards):
            c.label.configure(wraplength=wrap)
            c.grid(row=i // cols, column=i % cols, sticky="nsew", padx=5, pady=5)
        for r in range((len(MARKERS) + cols - 1) // cols):
            self.markers_box.rowconfigure(r, weight=0)

    def _update_progress(self):
        self.progress.update_idletasks()
        w = self.progress.winfo_width()
        if w <= 2:
            return
        n = sum(1 for c in self.marker_cards if c.selected)
        pct = n / len(MARKERS)
        self.progress.delete("all")
        if n:
            fill = int(w * pct)
            for i in range(fill):
                self.progress.create_line(i, 0, i, 6,
                                          fill=mix_hex(TEAL, RED_BTN, min(1.0, pct * 2)))
        self.counter.configure(
            text=f"Выбрано маркеров: {n}",
            fg="#c0392b" if n else MUTED)

    def update_counter(self):
        n = sum(1 for c in self.marker_cards if c.selected)
        if n:
            self.btn_main.configure(state="normal", bg=RED_BTN, fg="#ffffff")
            self.hint.configure(text="Нажмите кнопку, чтобы увидеть результат.")
        else:
            self.btn_main.configure(state="disabled", bg=DISABLED_BG, fg="#ffffff")
            self.hint.configure(text="Пока не выбран ни один маркер.")
        self._update_progress()

    # ---------- расчёт ----------
    def compute(self, sel):
        scores = {k: 0 for k in TYPES}
        for i in sel:
            for t, v in MARKERS[i][1].items():
                scores[t] += v
        pct = {t: min(100, round(scores[t] / MAX_SCORE[t] * 100)) for t in TYPES}
        ranked = sorted(pct.items(), key=lambda kv: -kv[1])
        main = [t for t, p in ranked if p >= 40]
        if not main and ranked and ranked[0][1] > 0:
            main = [ranked[0][0]]
        partial = [t for t, p in ranked if p >= 15 and t not in main]
        crisis = any(MARKERS[i][2] for i in sel)
        return main, partial, crisis

    # ---------- результат ----------
    def show_results(self, sel=None):
        if sel is None:
            sel = [i for i, c in enumerate(self.marker_cards) if c.selected]
        self._last_selection = sel
        self._render_results(sel)

    def _render_results(self, sel):
        for wdg in self.results.winfo_children():
            wdg.destroy()
        self._result_cards = []
        if not sel:
            return
        main, partial, crisis = self.compute(sel)

        if crisis:
            self.crisis_box.pack(fill="x", padx=14, pady=(0, 10))
            self.crisis_lbl.configure(wraplength=self.content_width())
        else:
            self.crisis_box.pack_forget()

        tk.Label(self.results, text="Наиболее вероятные виды деструкций "
                 "по выбранным маркерам:", font=self.fonts["res_small"], bg=CARD,
                 fg=MUTED, anchor="w", justify="left").pack(anchor="w", pady=(6, 6))
        for t in main:
            card = ResultCard(self.results, self, t,
                              min(100, round(self._score(sel, t) / MAX_SCORE[t] * 100)), True)
            card.set_subs(TYPES[t][2])
            card.pack(fill="x", pady=5)
            self._result_cards.append(card)
        if partial:
            tk.Label(self.results, text="Также частично совпадают:",
                     font=self.fonts["res_small"], bg=CARD, fg=MUTED,
                     anchor="w", justify="left").pack(anchor="w", pady=(12, 6))
            for t in partial:
                card = ResultCard(self.results, self, t, 0, False)
                card.set_subs(TYPES[t][2])
                card.pack(fill="x", pady=5)
                self._result_cards.append(card)
        self.inner.update_idletasks()
        cw = self.content_width() + 60
        for card in self._result_cards:
            card.relayout(cw)
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _score(self, sel, t):
        return sum(MARKERS[i][1].get(t, 0) for i in sel)

    def reset(self):
        for c in self.marker_cards:
            if c.selected:
                c.selected = False
                c.configure(bg=CARD, highlightbackground=BORDER)
                c.box.itemconfigure(c.check, state="hidden")
                c.box.configure(bg=CHECK_BG, highlightbackground=CHECK_BD)
        self._last_selection = None
        for wdg in self.results.winfo_children():
            wdg.destroy()
        self.crisis_box.pack_forget()
        self.update_counter()


def main():
    root = tk.Tk()
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
