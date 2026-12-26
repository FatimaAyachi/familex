import glob, json, re

text = "\n".join(open(f, encoding="utf-8").read() for f in sorted(glob.glob("data/processed/page_*.txt")))
HEAD = re.compile(r"^\W{0,3}الم[ـ ]*ا[دذ][ـ]*ة\S{0,2}\s*(\d{1,4})\W{0,4}$")
SECTION = re.compile(r"^\W*(القسم|الباب|الياب|الفرع|الكتاب|الكتـ)")

arts, cur, skip = {}, None, False
for line in text.splitlines():
    m = HEAD.match(line.strip())
    if m:
        n = int(m.group(1))
        expected = (cur or 0) + 1
        cur = expected if n != expected else n  # headings run in order; fix misread digits
        arts[cur], skip = [], False
    elif SECTION.match(line):
        skip = True  # section titles are not part of the article
    elif cur and not skip and line.strip():
        arts[cur].append(line.strip())

out = [{"article": k, "text": "\n".join(v), "bo": 5184, "reviewed": False} for k, v in arts.items()]
a = {x["article"]: x for x in out}

# Art. 16, paragraph 4 (law 102.15, BO 6433)
t = a[16]["text"]
i = t.index("يعمل بسماع دعوى الزوجية")
a[16]["text"] = t[:i] + "يعمل بسماع دعوى الزوجية في فترة انتقالية لا تتعدى خمسة عشر سنة ابتداء من تاريخ دخول هذا القانون حيز التنفيذ."
a[16]["bo"] = [5184, 6433]

# Art. 15, first paragraph changed + new paragraph (law 65.21, BO 7008)
t = a[15]["text"]
i = t.index("إذا لم توجد هذه المصالح")
a[15]["text"] = (
    "يجب على المغاربة الذين أبرموا عقد الزواج طبقا للقانون المحلي لبلد إقامتهم، أن يودعوا نسخة منه داخل أجل ثلاثة أشهر من تاريخ إبرامه، بالمصالح القنصلية المغربية التابعة لها محل سكنى طالبة أو طالب التسجيل أو محل إبرام العقد.\n"
    "تسري أحكام الفقرة الأولى أعلاه أيضا على عقود الزواج المبرمة، من طرف المغاربة حسب القانون المحلي لبلدان الإقامة، قبل تاريخ نشر هذا القانون بالجريدة الرسمية.\n"
    + t[i:]
)
a[15]["bo"] = [5184, 7008]

# Art. 400: OCR dropped a line; text checked against BO 5184, p. 452
a[400]["text"] = "كل ما لم يرد به نص في هذه المدونة، يرجع فيه إلى المذهب المالكي والاجتهاد الذي يراعى فيه تحقيق قيم الإسلام في العدل والمساواة والمعاشرة بالمعروف."
a[400]["reviewed"] = True

nums = [x["article"] for x in out]
assert nums == list(range(1, 401)), (len(nums), sorted(set(range(1, 401)) - set(nums)))
json.dump(out, open("data/processed/articles.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "articles; shortest:", sorted((len(x["text"]), x["article"]) for x in out)[:6])