#!/usr/bin/env python3
# 청산부동산 매물 미니앱 빌드: data/*.tsv + data/videos.json -> index.html (+ robots.txt, sitemap.xml)
import json, glob, os, re, sys, html, datetime, hashlib
from zoneinfo import ZoneInfo

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "data")

def norm_deal(deal, title, price):
    if deal in ("매매", "전세", "월세"):
        return deal
    if "/" in price:
        return "월세"
    if "전세" in title:
        return "전세"
    if "월세" in title:
        return "월세"
    if "매매" in title:
        return "매매"
    return "매매"

def clean(s):
    return re.sub(r"\s+", " ", (s or "").replace("|", "/")).strip()

def fix_region(r):
    if re.match(r"^(문경시|상주시|예천군|안동시|봉화군|의성군)", r):
        return "경상북도 " + r
    return r

def new_region_ok(new, old):
    # "경상북도 문경시 모전동" 처럼 더 자세한 주소를 선호
    return len(new) > len(old)

items = {}
order = []
for path in sorted(glob.glob(os.path.join(DATA, "*.tsv"))):
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        f = line.split("|")
        if len(f) < 8:
            continue
        n, title, ty, region, area, deal, price, rooms = f[:8]
        n, title, ty, region = n.strip(), clean(title), ty.strip(), clean(region)
        area, price, rooms = area.strip(), price.strip(), rooms.strip()
        if not n.isdigit() or not title or not ty:
            continue
        if n in items:
            # 더 정보가 많은 쪽 유지
            old = items[n]
            if (not old["a"] and area) or (not old["p"] and price) or (not old["d"]):
                items[n] = {
                    "n": n, "t": title if len(title) >= len(old["t"]) else old["t"],
                    "ty": ty, "r": fix_region(region) if new_region_ok(region, old["r"]) else old["r"],
                    "a": area or old["a"], "p": price or old["p"],
                    "rm": rooms or old["rm"],
                    "d": norm_deal(deal, title, price or old["p"]),
                }
            continue
        items[n] = {
            "n": n, "t": title, "ty": ty, "r": fix_region(region), "a": area,
            "p": price, "rm": rooms, "d": norm_deal(deal, title, price),
        }

rows = sorted(items.values(), key=lambda d: -int(d["n"]))

# 매물 첫 번째 사진: data/photos.json (매물번호 -> cjbds.com 목록 대표 썸네일 파일명)
# 사진이 없는 매물은 ph = "" (화면에서 종류별 아이콘으로 깔끔하게 대체 표시)
PHOTO_PATH = os.path.join(DATA, "photos.json")
PHOTOS = json.load(open(PHOTO_PATH, encoding="utf-8")) if os.path.exists(PHOTO_PATH) else {}
# 2027-01-01: cjbds 목록 썸네일이 비공개(404)인 매물은 로컬 대표사진으로 대체한다.
# data/photo_overrides.json (매물번호 -> 페이지 폴더 기준 상대경로, 예: "images/636078.jpg")
# 같은 폴더를 쓰는 GitHub Pages(청산부동산.com)와 매물찾기 미니앱(폴더 동봉 파일) 양쪽에서 그대로 열린다.
PHOTO_OVERRIDE_PATH = os.path.join(DATA, "photo_overrides.json")
PHOTO_OVERRIDES = json.load(open(PHOTO_OVERRIDE_PATH, encoding="utf-8")) if os.path.exists(PHOTO_OVERRIDE_PATH) else {}
for d in rows:
    d["ph"] = PHOTOS.get(d["n"], "")
    d["pl"] = PHOTO_OVERRIDES.get(d["n"], "")
for _n, _rel in PHOTO_OVERRIDES.items():
    if not os.path.exists(os.path.join(BASE, _rel)):
        print("WARN 대표사진 재정의 파일 없음", _n, _rel)
        sys.exit(1)

# 가격 표시용 형식 점검: 숫자(콤마 허용) 또는 "보증금/월세"만 허용. 비정상은 NaN 표시의 원인이 된다.
def price_ok(p):
    if "/" in p:
        parts = p.split("/")
        return len(parts) == 2 and all(re.fullmatch(r"[\d,]+", x.strip()) for x in parts)
    return bool(re.fullmatch(r"[\d,]+", p))

bad_prices = [(d["n"], d["p"]) for d in rows if not price_ok(d["p"]) or re.search(r"nan", d["p"], re.I)]
if bad_prices:
    print("WARN 비정상 가격 형식", len(bad_prices), bad_prices[:20])
    sys.exit(1)

VIDS = json.load(open(os.path.join(DATA, "videos.json"), encoding="utf-8"))

# ---------------------------------------------------------------- 사무소 정보
# 확인된 값만 사용: 사이트 하단(상호·주소·대표·전화·등록번호·사업자번호),
# 유튜브 채널 @good-house1, 영업시간 월~토 09:00~18:00·일요일 휴무(스마트플레이스 기준).
SITE = "https://xn--2q1b16p6rcca554m.com"          # = https://청산부동산.com (punycode)
SITE_KO = "https://청산부동산.com"
OG_IMAGE = SITE + "/og-image.png"                    # make_og.py가 생성(1200x630)
BIZ_NAME = "문경 청산공인중개사사무소"
TEL = "054-554-0089"
TEL_INTL = "+82-54-554-0089"
ADDR_MAIN = {"@type": "PostalAddress", "streetAddress": "중앙로 276",
             "addressLocality": "문경시", "addressRegion": "경상북도", "addressCountry": "KR"}
ADDR_BRANCH = {"@type": "PostalAddress", "streetAddress": "당교3길 17",
               "addressLocality": "문경시", "addressRegion": "경상북도", "addressCountry": "KR"}

from collections import Counter
region_n = Counter(d["r"].split()[1] if len(d["r"].split()) > 1 else d["r"] for d in rows)
N_ALL = len(rows)
N_MG, N_SJ, N_YC = region_n.get("문경시", 0), region_n.get("상주시", 0), region_n.get("예천군", 0)

DESC = (f"문경 청산공인중개사사무소(대표 박대용)가 문경·상주·예천의 아파트, 농가주택·촌집, "
        f"토지, 상가 매매·임대 매물 {N_ALL}건을 정리했습니다. 매물번호 검색, 유튜브 매물영상, "
        f"전화 {TEL} 상담.")
DESC_OG = (f"문경·상주·예천 아파트·농가주택·촌집·토지·상가 매물 {N_ALL}건을 한 페이지에서. "
           f"문경 청산공인중개사사무소 {TEL}")

# ---------------------------------------------------------------- FAQ (본문·JSON-LD 공통 원천)
FAQ = [
    ("문경 농가주택·촌집 매물도 구할 수 있나요?",
     f"네. 문경시와 상주시·예천군 일대의 농가주택, 촌집, 전원주택, 토지 매물을 다루고 있습니다. "
     f"이 페이지에 문경 {N_MG}건, 상주 {N_SJ}건, 예천 {N_YC}건이 등록되어 있으며, 위쪽 '전원·촌집' 탭에서 바로 보실 수 있습니다. "
     f"마당·밭·면적·가격대 같은 조건을 전화로 말씀해 주시면 맞는 매물을 찾아 안내해 드립니다."),
    ("매물 접수(집·토지 내놓기)는 어떻게 하나요?",
     f"전화 {TEL}로 연락 주시거나 문경시 중앙로 276 본점으로 오시면 됩니다. 소재지와 희망 가격, "
     f"원하시는 거래(매매·전세·월세)를 알려 주시면 청산공인 홈페이지에 매물로 등록되고, "
     f"유튜브 채널 '청산공인' 매물 영상으로도 소개해 드립니다."),
    ("유튜브 영상에 나온 매물은 어떻게 문의하나요?",
     f"영상 제목이나 설명에 적힌 매물번호(예: 635386)를 이 페이지 검색창에 입력하시면 해당 매물을 바로 찾으실 수 있습니다. "
     f"매물번호를 알려 주시고 {TEL}로 전화 주시면 위치와 조건을 자세히 안내해 드립니다."),
    ("운영시간과 방문 상담은 어떻게 되나요?",
     f"월요일부터 토요일까지 오전 9시부터 오후 6시까지 상담하실 수 있고, 일요일은 휴무입니다. "
     f"본점(문경시 중앙로 276)과 시청점(문경시 당교3길 17) 두 곳에서 상담하며, 방문 전에 {TEL}로 연락 주시면 시간을 맞춰 드립니다."),
    ("페이지에 적힌 매물 가격과 조건이 실제와 같나요?",
     f"이 페이지의 매물 정보는 청산공인 홈페이지(cjbds.com)에 등록된 내용을 정리한 것으로, "
     f"가격과 조건은 임대인·매도인 사정에 따라 수시로 바뀔 수 있습니다. "
     f"방문이나 계약 전에 {TEL}로 최신 조건과 거래 가능 여부를 확인해 주세요."),
]

def faq_html(items):
    out = []
    for i, (q, a) in enumerate(items):
        esc = html.escape(a, quote=False)
        esc = esc.replace(TEL, f'<a href="tel:{TEL}">{TEL}</a>')
        out.append(f'      <details{" open" if i == 0 else ""}>\n'
                   f'        <summary>{html.escape(q, quote=False)}</summary>\n'
                   f'        <div class="a">{esc}</div>\n'
                   f'      </details>')
    return "\n".join(out)

def jsonld():
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "RealEstateAgent",
                "@id": SITE + "/#organization",
                "name": BIZ_NAME,
                "alternateName": ["청산공인중개사사무소", "청산부동산", "청산공인"],
                "url": SITE + "/",
                "description": (f"경상북도 문경시에서 2010년부터 운영 중인 공인중개사사무소. "
                                f"문경·상주·예천의 아파트, 농가주택·촌집, 토지·임야, 상가·점포 매매·임대를 중개합니다."),
                "telephone": TEL_INTL,
                "image": OG_IMAGE,
                "address": ADDR_MAIN,
                "location": [{"@type": "Place", "name": f"{BIZ_NAME} 본점", "address": ADDR_MAIN},
                             {"@type": "Place", "name": f"{BIZ_NAME} 시청점", "address": ADDR_BRANCH}],
                "areaServed": [{"@type": "City", "name": "경상북도 문경시"},
                               {"@type": "City", "name": "경상북도 상주시"},
                               {"@type": "AdministrativeArea", "name": "경상북도 예천군"}],
                "openingHoursSpecification": [{
                    "@type": "OpeningHoursSpecification",
                    "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
                    "opens": "09:00", "closes": "18:00",
                }],
                "knowsAbout": ["문경 농가주택 매매", "촌집 매매", "전원주택", "토지·임야 매매",
                               "아파트 매매", "아파트 전세", "아파트 월세", "상가·점포 임대", "부동산 중개"],
                "foundingDate": "2010",
                "employee": {"@type": "Person", "name": "박대용", "jobTitle": "대표"},
                "identifier": {"@type": "PropertyValue", "name": "중개업소 등록번호", "value": "126"},
                "contactPoint": {"@type": "ContactPoint", "telephone": TEL_INTL,
                                 "contactType": "고객 상담", "areaServed": "KR", "availableLanguage": "Korean"},
                "sameAs": ["https://www.youtube.com/@good-house1"],
            },
            {
                "@type": "WebSite",
                "@id": SITE + "/#website",
                "url": SITE + "/",
                "name": "청산부동산 매물찾기",
                "alternateName": f"{BIZ_NAME} 매물 안내",
                "inLanguage": "ko",
                "publisher": {"@id": SITE + "/#organization"},
            },
            {
                "@type": "FAQPage",
                "@id": SITE + "/#faq",
                "url": SITE + "/",
                "inLanguage": "ko",
                "mainEntity": [
                    {"@type": "Question", "name": q,
                     "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in FAQ
                ],
            },
        ],
    }
    return json.dumps(ld, ensure_ascii=False, indent=2)

# ---------------------------------------------------------------- 검색엔진 소유권 확인
# data/verification.json 의 값(Google Search Console·네이버 서치어드바이저가 준 값)을
# <head> 메타태그로 그대로 넣는다. 값이 없으면 빈 문자열.
def verify_meta():
    path = os.path.join(DATA, "verification.json")
    if not os.path.exists(path):
        return ""
    v = json.load(open(path, encoding="utf-8"))
    return "\n".join('<meta name="%s" content="%s">' % (k, val)
                     for k, val in v.items() if not k.startswith("_"))


tpl = open(os.path.join(BASE, "template.html"), encoding="utf-8").read()
out = tpl.replace("__VERIFY_META__", verify_meta())
out = out.replace("__DATA__", json.dumps(rows, ensure_ascii=False, separators=(",", ":")))
out = out.replace("__VIDS__", json.dumps(VIDS, ensure_ascii=False, separators=(",", ":")))
out = out.replace("__DESC_OG__", DESC_OG).replace("__DESC__", DESC)
out = out.replace("__SITE__", SITE)
out = out.replace("__JSONLD__", jsonld())
out = out.replace("__FAQ_HTML__", faq_html(FAQ))
# 상단 배지: 매물 집계를 매 빌드마다 다시 계산해 넣음(2026-12-29 하드코딩 제거)
REGION_BADGE = f"문경 <b>{N_MG}</b> · 상주 <b>{N_SJ}</b> · 예천 <b>{N_YC}</b>건"
out = out.replace("__REGION_BADGE__", REGION_BADGE)
open(os.path.join(BASE, "index.html"), "w", encoding="utf-8").write(out)

# ---------------------------------------------------------------- robots.txt / sitemap.xml
# cost-calc.html(매매 부대비용 계산기)·land-check.html(농지 건축 가능성 진단기)·
# rural-tax.html(농어촌주택 비과세 진단기)·
# guide-return-farm.html(문경 귀농귀촌 지원금 총정리 가이드)·guide-farmland-cert.html(농지취득자격증명·농지대장 완벽 가이드)·
# guide-vacant-house.html(문경 빈집·시골집 혜택 쉬운 정리, 2026-12-25)·
# guide-road-access.html(맹지·도로·건축물대장 확인법, 2026-12-29)·
# guide-2027-transfer-tax.html(2027년 시골집·귀촌 양도세, 2027-01-01)와
# checklist-return-farm.pdf(무료 현장 체크리스트 20선 PDF, 2026-12-21)·
# checklist-farm-shelter.pdf(무료 체크리스트 2호 농막·체류형 쉼터 PDF, 2026-12-23)·
# checklist-shelter-modular.pdf(무료 체크리스트 3호 농막·모듈러 낭패 사례 PDF, 2026-12-30)는
# 손으로 쓴 정적 파일입니다(build.py가 만들지 않음). 사이트맵에는 루트와 함께 그 주소를 넣습니다.
ROBOTS = f"""User-agent: *
Allow: /

# AI 검색·생성엔진 크롤러 허용 (ChatGPT, Gemini, Perplexity, Claude 등)
User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: Googlebot
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Claude-SearchBot
Allow: /

Sitemap: {SITE}/sitemap.xml
"""
open(os.path.join(BASE, "robots.txt"), "w", encoding="utf-8").write(ROBOTS)

TODAY = datetime.datetime.now(ZoneInfo("Asia/Seoul")).date().isoformat()
# 사이트맵 15개 URL. lastmod는 매 빌드 오늘 날짜로 덮어쓰지 않고,
# 페이지 파일 내용(SHA-256)이 바뀔 때만 오늘 날짜로 갱신해 data/lastmod.json에 기록한다(2026-12-29).
SITEMAP_PAGES = [
    "/", "cost-calc.html", "land-check.html", "rural-tax.html",
    "guide-return-farm.html", "guide-farmland-cert.html", "guide-vacant-house.html",
    "guide-road-access.html",
    "guide-2027-transfer-tax.html",
    "about.html", "privacy.html", "terms.html",
    "checklist-return-farm.pdf", "checklist-farm-shelter.pdf", "checklist-shelter-modular.pdf",
]
LM_PATH = os.path.join(DATA, "lastmod.json")
LM = json.load(open(LM_PATH, encoding="utf-8")) if os.path.exists(LM_PATH) else {}
def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()
_lastmod = {}
for _path in SITEMAP_PAGES:
    _fn = "index.html" if _path == "/" else _path.lstrip("/")
    _fp = os.path.join(BASE, _fn)
    if not os.path.exists(_fp):
        print("WARN sitemap 대상 파일 없음:", _fn)
        continue
    _sha = sha256_file(_fp)
    _prev = LM.get(_path) or {}
    if _prev.get("sha") == _sha and _prev.get("date"):
        _lastmod[_path] = _prev["date"]
    else:
        _lastmod[_path] = TODAY
    LM[_path] = {"sha": _sha, "date": _lastmod[_path]}
json.dump(LM, open(LM_PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
_SM_META = {
    "/": ("daily", "1.0"), "cost-calc.html": ("monthly", "0.8"), "land-check.html": ("monthly", "0.8"),
    "rural-tax.html": ("monthly", "0.8"), "guide-return-farm.html": ("monthly", "0.8"),
    "guide-farmland-cert.html": ("monthly", "0.8"), "guide-vacant-house.html": ("monthly", "0.8"),
    "guide-road-access.html": ("monthly", "0.8"),
    "guide-2027-transfer-tax.html": ("monthly", "0.8"),
    "about.html": ("monthly", "0.7"), "privacy.html": ("yearly", "0.3"), "terms.html": ("yearly", "0.3"),
    "checklist-return-farm.pdf": ("monthly", "0.6"), "checklist-farm-shelter.pdf": ("monthly", "0.6"),
    "checklist-shelter-modular.pdf": ("monthly", "0.6"),
}
_sm_urls = []
for _path in SITEMAP_PAGES:
    if _path not in _lastmod:
        continue
    _cf, _pr = _SM_META[_path]
    _loc = SITE + ("/" if _path == "/" else "/" + _path)
    _sm_urls.append(f"  <url>\n    <loc>{_loc}</loc>\n    <lastmod>{_lastmod[_path]}</lastmod>\n"
                    f"    <changefreq>{_cf}</changefreq>\n    <priority>{_pr}</priority>\n  </url>")
SITEMAP = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + "\n".join(_sm_urls) + "\n</urlset>\n")
open(os.path.join(BASE, "sitemap.xml"), "w", encoding="utf-8").write(SITEMAP)

# ---------------------------------------------------------------- ads.txt (Google AdSense)
# 애드센스 계정(pitequs@gmail.com, 게시자 ID pub-3799187868039901)이 발급한 ads.txt 값.
ADS_TXT = "google.com, pub-3799187868039901, DIRECT, f08c47fec0942fa0\n"
open(os.path.join(BASE, "ads.txt"), "w", encoding="utf-8").write(ADS_TXT)

c = Counter(d["ty"] for d in rows)
print("items", len(rows), "bytes", os.path.getsize(os.path.join(BASE, "index.html")))
for k, v in c.most_common():
    print(" ", k, v)
print("deals", Counter(d["d"] for d in rows))
print("region", Counter(d["r"].split()[1] if len(d["r"].split()) > 1 else d["r"] for d in rows))
print("videos", len(VIDS))
print("price format OK", len(rows))
print("photos", sum(1 for d in rows if d.get("ph")), "/", len(rows), "(data/photos.json", len(PHOTOS), "entries)")
print("local photos", sum(1 for d in rows if d.get("pl")), "/", len(rows), "(data/photo_overrides.json", len(PHOTO_OVERRIDES), "entries)")
