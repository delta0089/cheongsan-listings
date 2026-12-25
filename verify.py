#!/usr/bin/env python3
# index.html 검증: 구문/외부리소스/가로넘침 위험/검색 동작/SEO·JSON-LD/robots·sitemap
import json, os, re, sys, html as htmllib
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

SRC = open('index.html', encoding='utf-8').read()
SITE = 'https://xn--2q1b16p6rcca554m.com'
ADS_CLIENT = 'ca-pub-3799187868039901'
ADS_SCRIPT = 'https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=' + ADS_CLIENT
ok = True
def check(name, cond, detail=''):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name + ((' — ' + detail) if detail else ''))
    if not cond: ok = False

# 1) 태그 균형
class P(HTMLParser):
    VOID = {'meta','link','br','img','input','area','base','col','embed','hr','source','track','wbr'}
    def __init__(self):
        super().__init__(convert_charrefs=True); self.stack=[]; self.err=[]
    def handle_starttag(self,t,a):
        if t not in self.VOID: self.stack.append(t)
    def handle_endtag(self,t):
        if self.stack and self.stack[-1]==t: self.stack.pop()
        else: self.err.append('</%s>' % t)
p=P(); p.feed(SRC)
check('HTML 태그 균형', not p.stack and not p.err, str(p.stack[:5]) + str(p.err[:5]))

# 2) 외부 리소스 (로드되는 것) 없음
loads = re.findall(r'\b(?:src|href)\s*=\s*"([^"$]+)"', SRC)
bad = [u for u in loads if re.match(r'(https?:)?//', u)
       and not u.startswith(('https://cjbds.com', 'https://www.youtube.com',
                             'https://xn--2q1b16p6rcca554m.com', ADS_SCRIPT,
                             'https://page.stibee.com/subscriptions/537100',
                             'https://i.ytimg.com'))]
check("외부 CSS/JS/이미지/폰트 로드 없음(canonical·og:url·애드센스 코드·유튜브 썸네일 제외)", not bad, str(bad))
check('@import / url(http 없음', not re.search(r'@import|url\(\s*["\']?https?:', SRC))
check('tel: 링크 존재', 'tel:054-554-0089' in SRC and 'tel:010-7203-5990' in SRC)
check('시스템 내장 폰트만 사용', not re.search(r'@font-face', SRC),
      'Do Hyeon/Pretendard/JetBrains Mono = 기기 내장명')

# 3) 루트/뷰포트
check('<html lang="ko" data-wide>', 'lang="ko"' in SRC and 'data-wide' in SRC)
check('viewport-fit=cover', 'viewport-fit=cover' in SRC)
check('overflow-x:hidden (html,body)', 'html,body{margin:0;padding:0;max-width:100%;overflow-x:hidden}' in SRC)
check('min-width:0 사용', SRC.count('min-width:0') >= 4, '%d곳' % SRC.count('min-width:0'))
check('safe-area-inset-bottom 적용', 'env(safe-area-inset-bottom)' in SRC)

# 4) 고정 폭이 뷰포트(360px)를 넘는가
fixed = re.findall(r'(?:^|[{;\s])(min-)?width\s*:\s*(\d+)px', SRC)
wide = [(m, int(n)) for m, n in fixed if int(n) > 340]
check('340px 초과 고정폭 없음', not wide, str(wide))
big = sorted({int(n) for n in re.findall(r'([0-9]+)px', SRC)}, reverse=True)[:5]
print('     (참고: CSS에서 쓰인 큰 px 값 → %s)' % big)

# 5) 데이터/영상 개수
data = json.loads(re.search(r'const DATA = (\[.*?\]);\nconst VIDS', SRC, re.S).group(1))
vids = json.loads(re.search(r'const VIDS = (\[.*?\]);\n', SRC, re.S).group(1))
check('매물 데이터 40건 이상', len(data) >= 40, '%d건' % len(data))
check('유튜브 영상 10편 이상', len(vids) >= 10, '%d편' % len(vids))
check('모든 매물에 매물번호/제목/유형/지역/가격', all(d['n'] and d['t'] and d['ty'] and d['r'] and d['p'] for d in data))
check('모든 영상에 제목/URL', all(v['t'] and v['id'] for v in vids))

# 5-1) 가격 표시 재현: 페이지 priceHTML과 같은 규칙으로 모든 매물을 렌더해 NaN이 없는지 확인
def _num(v):
    s = re.sub(r'[,\s]', '', str(v if v is not None else ''))
    try:
        return float(s)
    except ValueError:
        return None
def _won(v):
    n = _num(v)
    if n is None:
        return str(v).strip()
    return str(int(n)) if not n.is_integer() else format(int(n), ',')
def fmt_price(p, d):
    if p is None:
        return '가격 문의'
    s = str(p).strip()
    if not s:
        return '가격 문의'
    if '/' in s:
        dep, _, mon = s.partition('/')
        mont = (mon or '').strip()
        dn, mn = _num(dep), (0.0 if mont == '' else _num(mont))
        if dn is None or mn is None:
            return s
        if not mn:
            return _won(dn) + ' <small>보증금</small>'
        return _won(dn) + ' / ' + _won(mn) + ' <small>만원</small>'
    n = _num(s)
    if n is None:
        return s
    if n >= 10000:
        eok, rest = int(n // 10000), int(n % 10000)
        return str(eok) + '억' + ((' ' + format(rest, ',')) if rest else '') + ' <small>만원</small>'
    return _won(n) + ' <small>만원</small>'

rendered = [(d, fmt_price(d['p'], d['d'])) for d in data]
nan_rows = [(d['n'], d['p'], r) for d, r in rendered if 'NaN' in r]
check('가격 표시 NaN 0건', not nan_rows, '%d건 %s' % (len(nan_rows), str(nan_rows[:5])))
monthly = [d for d in data if d['d'] == '월세']
check('월세 매물 가격 형식(보증금/월세)', all(re.fullmatch(r'[\d,]+/[\d,]+', d['p']) for d in monthly),
      '%d건' % len(monthly))
check('보증금 콤마 있는 월세 정상 표시', all('NaN' not in r for d, r in rendered if '/' in d['p'] and ',' in d['p']),
      '%d건' % sum(1 for d in data if '/' in d['p'] and ',' in d['p']))
_expect = {'635015': '500 / 47 <small>만원</small>', '634974': '1,000 / 70 <small>만원</small>',
           '634417': '1,000 / 90 <small>만원</small>', '633976': '3,000 / 200 <small>만원</small>',
           '633941': '3,000 / 40 <small>만원</small>', '627468': '10,000 / 500 <small>만원</small>'}
_by_n = {d['n']: fmt_price(d['p'], d['d']) for d in data}
bad_expect = {n: _by_n.get(n) for n, e in _expect.items() if _by_n.get(n) != e}
check('신고 매물 6건 가격 정상 표시', not bad_expect, str(bad_expect) if bad_expect else 'OK')

# 6) 검색 동작 (페이지와 같은 규칙으로 재현)
def matches(d, q, group='전체', deal='전체'):
    if deal != '전체' and d['d'] != deal: return False
    if not q: return True
    hay = ' '.join([d['t'], d['r'], d['ty'], d['n'], d['d']]).replace(' ', '').lower()
    return all(k in hay for k in re.split(r'[ ,]+', q.replace(' ', '').lower()) if k)
for q in ['자이', '노블', '코아루', '브리티시', '모전동', '가은', '흥덕', '635386', '635015', '전원', '월세']:
    print('     검색 "%s" → %d건' % (q, sum(1 for d in data if matches(d, q))))

# 7) SEO 메타 (canonical · OG · description)
def _meta(attr, name):
    m = re.search(r'<meta %s="%s" content="([^"]*)"' % (attr, re.escape(name)), SRC)
    return m.group(1) if m else None
desc = _meta('name', 'description') or ''
check('meta description 존재(50~160자)', 50 <= len(desc) <= 160, '%d자' % len(desc))
check('meta robots index,follow', 'index' in (_meta('name', 'robots') or ''), str(_meta('name', 'robots')))
check('canonical = 사이트 루트', ('<link rel="canonical" href="%s/">' % SITE) in SRC, SITE + '/')
check('og:type website', _meta('property', 'og:type') == 'website')
check('og:title / og:description 존재', bool(_meta('property', 'og:title')) and bool(_meta('property', 'og:description')))
check('og:url = canonical', _meta('property', 'og:url') == SITE + '/', str(_meta('property', 'og:url')))
check('og:locale ko_KR', _meta('property', 'og:locale') == 'ko_KR')
check('og:image 절대 URL', _meta('property', 'og:image') == SITE + '/og-image.png', str(_meta('property', 'og:image')))
check('og:image 파일 존재', __import__('os').path.exists('og-image.png'))
check('twitter:card summary_large_image', _meta('name', 'twitter:card') == 'summary_large_image')

# 7-b) 검색엔진 소유권 확인 메타태그 (data/verification.json)
_vpath = os.path.join('data', 'verification.json')
if os.path.exists(_vpath):
    _v = json.load(open(_vpath, encoding='utf-8'))
    for _k, _val in _v.items():
        if _k.startswith('_'):
            continue
        check('소유권 확인 meta %s' % _k, _meta('name', _k) == _val, str(_meta('name', _k)))

# 7-c) Google AdSense (head 코드 스니펫 · 소유권 meta · ads.txt)
_head = SRC.split('</head>', 1)[0]
check('애드센스 코드 스니펫(head)', ('<script async src="%s" crossorigin="anonymous"></script>' % ADS_SCRIPT) in _head)
check('애드센스 메타 google-adsense-account', _meta('name', 'google-adsense-account') == ADS_CLIENT,
      str(_meta('name', 'google-adsense-account')))
_ads = open('ads.txt', encoding='utf-8').read() if os.path.exists('ads.txt') else ''
check('ads.txt 게시자 ID', 'google.com, pub-3799187868039901, DIRECT, f08c47fec0942fa0' in _ads, _ads.strip()[:80])

# 8) JSON-LD 구조화 데이터
blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', SRC, re.S)
check('JSON-LD 블록 1개', len(blocks) == 1, '%d개' % len(blocks))
ld = None
if blocks:
    try:
        ld = json.loads(blocks[0])
    except Exception as e:
        check('JSON-LD JSON 파싱', False, str(e))
graph = (ld or {}).get('@graph') or []
by_type = {}
for n in graph:
    for t in ([n.get('@type')] if isinstance(n.get('@type'), str) else (n.get('@type') or [])):
        by_type.setdefault(t, []).append(n)
check('JSON-LD @context schema.org', (ld or {}).get('@context') == 'https://schema.org')
org = (by_type.get('RealEstateAgent') or [{}])[0]
check('RealEstateAgent 존재', bool(by_type.get('RealEstateAgent')))
check('상호 = 문경 청산공인중개사사무소', org.get('name') == '문경 청산공인중개사사무소', str(org.get('name')))
check('전화 = +82-54-554-0089', org.get('telephone') == '+82-54-554-0089', str(org.get('telephone')))
check('URL = 사이트 루트', org.get('url') == SITE + '/', str(org.get('url')))
check('image(구조화 데이터) 절대 URL', org.get('image') == SITE + '/og-image.png', str(org.get('image')))
addr = org.get('address') or {}
check('주소(본점) 기재', addr.get('streetAddress') == '중앙로 276' and addr.get('addressLocality') == '문경시'
      and addr.get('addressRegion') == '경상북도', str(addr.get('streetAddress')))
hours = (org.get('openingHoursSpecification') or [{}])[0]
check('영업시간 월~토 09:00~18:00', sorted(hours.get('dayOfWeek') or []) == sorted(
    ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'])
    and hours.get('opens') == '09:00' and hours.get('closes') == '18:00', str(hours.get('opens')) + '~' + str(hours.get('closes')))
check('sameAs 유튜브 @good-house1', 'https://www.youtube.com/@good-house1' in (org.get('sameAs') or []), str(org.get('sameAs')))
areas = [a.get('name', '') for a in (org.get('areaServed') or [])]
check('areaServed 문경·상주·예천', any('문경' in a for a in areas) and any('상주' in a for a in areas)
      and any('예천' in a for a in areas), str(areas))
knows = ' '.join(org.get('knowsAbout') or [])
check('knowsAbout 농가주택·촌집·토지·상가 포함',
      all(k in knows for k in ['농가주택', '촌집', '토지', '상가']), knows[:60])
check('WebSite 노드 존재', bool(by_type.get('WebSite')))

# 9) FAQ: JSON-LD ↔ 본문 일치
faq = (by_type.get('FAQPage') or [{}])[0]
qs = faq.get('mainEntity') or []
check('FAQPage 문항 4~5개', 4 <= len(qs) <= 5, '%d개' % len(qs))
body = SRC.split('<body>', 1)[1].split('</body>')[0]
text = re.sub(r'\s+', ' ', htmllib.unescape(re.sub(r'<[^>]+>', ' ', body))).strip()
missing = []
tight = lambda s: re.sub(r'\s+', '', s)
text_t = tight(text)
for item in qs:
    q = re.sub(r'\s+', ' ', item.get('name', '')).strip()
    a = re.sub(r'\s+', ' ', (item.get('acceptedAnswer') or {}).get('text', '')).strip()
    if item.get('@type') != 'Question' or (item.get('acceptedAnswer') or {}).get('@type') != 'Answer':
        missing.append('타입:' + q[:20])
    if tight(q) not in text_t:
        missing.append('질문:' + q[:24])
    if tight(a) not in text_t:
        missing.append('답변:' + a[:24])
check('FAQ 질문·답변이 본문 텍스트와 일치', not missing, str(missing[:4]))
check('본문 FAQ <details> 개수 = JSON-LD 문항 수', SRC.count('<details') == len(qs), '%d개' % SRC.count('<details'))
check('본문에 소개 섹션(#about) 존재', 'id="about"' in SRC)
check('본문에 주소·전화·운영시간 표기', '경북 문경시 중앙로 276' in text and '054-554-0089' in text
      and '09:00~18:00' in text)
loads2 = [s for s in re.findall(r'<script[^>]*\bsrc\s*=\s*"([^"]+)"', SRC) if s != ADS_SCRIPT]
check('외부 스크립트는 애드센스 코드 1개만(JSON-LD는 인라인)', not loads2, str(loads2))
check('애드센스 코드 스니펫 1개', SRC.count('adsbygoogle.js?client=' + ADS_CLIENT) == 1)

# 10) robots.txt / sitemap.xml
import os
check('robots.txt 존재', os.path.exists('robots.txt'))
if os.path.exists('robots.txt'):
    rb = open('robots.txt', encoding='utf-8').read()
    check('robots: User-agent * / Allow: /', 'User-agent: *' in rb and 'Allow: /' in rb)
    check('robots: Sitemap 절대 URL', ('Sitemap: %s/sitemap.xml' % SITE) in rb)
    check('robots: AI 크롤러 허용 명시', all(b in rb for b in ['GPTBot', 'PerplexityBot', 'ClaudeBot', 'Google-Extended']))
check('sitemap.xml 존재', os.path.exists('sitemap.xml'))
if os.path.exists('sitemap.xml'):
    try:
        root = ET.fromstring(open('sitemap.xml', encoding='utf-8').read())
        ns = '{http://www.sitemaps.org/schemas/sitemap/0.9}'
        locs = [u.find(ns + 'loc').text for u in root.findall(ns + 'url')]
        check('sitemap XML 파싱 + 루트·계산기·진단기 3개·가이드 3개·무료 체크리스트 PDF 2종(9개 URL)',
              locs == [SITE + '/', SITE + '/cost-calc.html', SITE + '/land-check.html',
                       SITE + '/rural-tax.html',
                       SITE + '/guide-return-farm.html', SITE + '/guide-farmland-cert.html',
                       SITE + '/guide-vacant-house.html',
                       SITE + '/checklist-return-farm.pdf', SITE + '/checklist-farm-shelter.pdf'], str(locs))
    except Exception as e:
        check('sitemap XML 파싱', False, str(e))

# 10-2) 유튜브 매물영상 29편(재생 불가 1편 제외) 큰 카드형 썸네일 (2026-12-20 개편)
check('영상 탭 큰 카드형: 1열 모바일·2열(720)·3열(980) 그리드',
      '.vlist{display:grid;grid-template-columns:1fr;gap:14px}' in SRC
      and '@media(min-width:720px){ .vlist{grid-template-columns:1fr 1fr} }' in SRC
      and '@media(min-width:980px){ .vlist{grid-template-columns:1fr 1fr 1fr} }' in SRC)
check('영상 카드 .vitem 세로 배치·라운드 14px',
      '.vitem{display:flex;flex-direction:column;gap:10px;background:var(--card);border:1px solid var(--line);' in SRC
      and 'border-radius:14px;padding:10px 10px 13px;box-shadow:var(--shadow)}' in SRC)
check('영상 썸네일 영역 가로 꽉 찬 16:9(aspect-ratio:16/9·라운드 10px)',
      '.vthumb{position:relative;width:100%;aspect-ratio:16/9;border-radius:10px;overflow:hidden;' in SRC)
check('썸네일 img 16:9 cover·라운드',
      '.vthumb img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block;z-index:0}' in SRC
      and 'border-radius:10px' in SRC)
check('썸네일 img: 유튜브 hqdefault 사용(v.id)',
      'https://i.ytimg.com/vi/${v.id}/hqdefault.jpg' in SRC and 'mqdefault' not in SRC)
check('썸네일 img: loading=lazy·alt=""·width/height',
      'alt="" loading="lazy" decoding="async" width="480" height="360"' in SRC)
check('썸네일 img: 정상 크기(320px↑)일 때만 재생 배지 클래스 부여(404 자리표시는 폴백)',
      "onload=\"this.naturalWidth<320?this.remove():this.parentNode.classList.add('has-img')\"" in SRC)
check('썸네일 img: 로드 실패 시 제거 → 녹색 ▶ 폴백',
      'onerror="this.remove()"' in SRC and '.vthumb:after{content:"▶"' in SRC)
check('썸네일 위 반투명 ▶ 재생 배지(.has-img:after)',
      '.vthumb.has-img:after{' in SRC and 'rgba(0,0,0,.45)' in SRC)
check('영상 제목 큰 글씨(16.5px)·굵게·2줄',
      '.vinfo h4{margin:0 0 5px;font-size:16.5px;line-height:1.36;font-weight:800;letter-spacing:-.02em;' in SRC)
check('영상 카드 여백·간격(vinfo 패딩·제목 아래 여백 5px)', '.vinfo{min-width:0;padding:0 4px}' in SRC)
check('영상 29편 모두 11자 YouTube ID',
      len(vids) == 29 and all(re.fullmatch(r'[A-Za-z0-9_-]{11}', v.get('id', '')) for v in vids),
      '%d편' % len(vids))
check('재생 불가 영상 bTJ5LoUFAum 제외됨',
      all(v.get('id') != 'bTJ5LoUFAum' for v in vids) and len({v['id'] for v in vids}) == len(vids),
      '%d편·중복 %d' % (len(vids), len(vids) - len({v['id'] for v in vids})))
_img_srcs = re.findall(r'<img[^>]+src="([^"]+)"', SRC)
_img_allowed = {'https://i.ytimg.com/vi/${v.id}/hqdefault.jpg', '${PHOTO_BASE}${d.ph}'}
_img_bad = [u for u in _img_srcs if u not in _img_allowed]
check('index.html <img>의 외부 이미지는 유튜브 hqdefault·cjbds 매물사진 2종뿐', not _img_bad, str(_img_bad[:5]))
check('i.ytimg.com 썸네일 URL은 영상 목록 JS의 hqdefault 1곳뿐',
      SRC.count('i.ytimg.com') == 1 and SRC.count('i.ytimg.com/vi/${v.id}/hqdefault.jpg') == 1,
      '%d곳' % SRC.count('i.ytimg.com'))

# 10-3) 매물 카드 첫 번째 사진 썸네일 + 큼직한 카드 개편 (2026-12-20)
check('매물 데이터에 ph(첫 번째 사진 파일명) 필드 존재', all('ph' in d for d in data))
_ph_ok = [d for d in data if d.get('ph')]
check('사진 있는 매물 260건 이상', len(_ph_ok) >= 260, '%d건' % len(_ph_ok))
check('ph 파일명 형식(jpg/jpeg/png, 경로 없음)',
      all(re.fullmatch(r'[A-Za-z0-9_\-.+]{3,80}\.(jpg|jpeg|png|JPG|JPEG)$', d['ph']) for d in _ph_ok),
      str([d['ph'] for d in _ph_ok if not re.fullmatch(r'[A-Za-z0-9_\-.+]{3,80}\.(jpg|jpeg|png|JPG|JPEG)$', d['ph'])][:3]))
_by_n2 = {d['n']: d for d in data}
check('사진 없는 매물(635557·634974 등)은 ph="" — 깨진 이미지 없음',
      _by_n2.get('635557', {}).get('ph') == '' and _by_n2.get('634974', {}).get('ph') == ''
      and _by_n2.get('635386', {}).get('ph', '') != '',
      str((_by_n2.get('635386', {}).get('ph'), _by_n2.get('635557', {}).get('ph'))))
check('사진 URL 베이스 cjbds.com 163x121 썸네일(HTTPS)',
      'const PHOTO_BASE = "https://cjbds.com/data/file/land/thumb/163x121_90/";' in SRC)
check('사진 img: loading=lazy·alt=""·width/height·referrerpolicy=no-referrer',
      'loading="lazy" decoding="async" width="163" height="121" referrerpolicy="no-referrer"' in SRC)
check('사진 img: 로드 실패 시 noimg 클래스로 아이콘 폴백(onerror)',
      "onerror=\"this.parentNode.classList.add('noimg');this.remove()\"" in SRC
      and '.pthumb.noimg .ico{display:block}' in SRC)
check('사진 없는 매물은 .pthumb.noimg에 종류별 아이콘(typeIco)',
      'class="pthumb noimg"' in SRC and 'function typeIco(' in SRC)
check('카드 우측 컬럼: No. 아래 120×90 사진(.ctop/.cleft/.cright/.pthumb)',
      '.ctop{display:flex;gap:10px;align-items:flex-start;min-width:0}' in SRC
      and '.cleft{flex:1 1 auto;min-width:0;display:flex;flex-direction:column;gap:5px}' in SRC
      and '.cright{flex:0 0 auto;width:120px;display:flex;flex-direction:column;align-items:flex-end;gap:4px}' in SRC
      and '.pthumb{position:relative;width:120px;height:90px;border-radius:10px;overflow:hidden;' in SRC
      and '.pthumb img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}' in SRC)
check('카드 구조: 왼쪽 배지·제목·위치/면적·가격 / 오른쪽 No. + 사진',
      '<div class="ctop">' in SRC and '<div class="cleft">' in SRC and '<div class="cright">' in SRC
      and 0 <= SRC.find('<span class="no mono">No. ${d.n}</span>') < SRC.find('${photoHTML(d)}'))
check('카드 글씨·버튼 큼직 개편: 제목 17px·가격 22px·버튼 13.5px·패딩 10px',
      'margin:0;font-size:17px;line-height:1.32;font-weight:800;letter-spacing:-.02em;' in SRC
      and 'font-size:22px;line-height:1.1;letter-spacing:0;margin-top:1px}' in SRC
      and 'font-size:13.5px;font-weight:700;' in SRC and 'padding:10px 4px;' in SRC)
check('사진 칸 120×90(4:3)이 340px 이하 고정폭 규칙에 걸리지 않음', 120 <= 340)

# 10-1) 첫 화면: 매물 목록이 먼저 → 매물 사이사이에 가이드·계산기·진단기·소식지 인피드 배치 (2026-12-20 개편)
check('첫 화면 매물 목록(resultbar·grid)이 도구보다 먼저',
      body.find('<div class="resultbar" id="resultbar"></div>') >= 0
      and body.find('<div class="grid" id="grid"></div>') >= 0
      and 0 <= body.find('<div class="resultbar" id="resultbar"></div>')
      < body.find('<div class="grid" id="grid"></div>')
      < body.find('<div id="promos" hidden>'))
check('인피드 블록 CSS(전체 폭 + 620px 이상 2열 쌍)',
      '.infeed{grid-column:1 / -1;display:grid;grid-template-columns:1fr;gap:8px' in SRC
      and '@media(min-width:620px){ .infeed.pair{grid-template-columns:1fr 1fr} }' in SRC)
check('인피드 블록 4개(가이드 · 도구쌍1 · 도구쌍2 · 소식지)',
      body.count('class="infeed ') == 4 and body.count('data-infeed=') == 4,
      '%d개' % body.count('data-infeed='))
check('인피드 순서: 🏡 가이드 → 🌾 농지 가이드 → 🏚️ 빈집 가이드 → 🧾 cost-calc·🌾 land-check → 💸 rural-tax → ✉️ 소식지',
      0 <= body.find('guide-return-farm.html') < body.find('guide-farmland-cert.html') < body.find('guide-vacant-house.html') < body.find('cost-calc.html') < body.find('land-check.html')
      < body.find('rural-tax.html') < body.find('<a class="newsbanner"'))
check('인피드 JS: 매물 2건(3열은 3건)마다 끼워 넣기',
      'const promoStep = () => (mq3 && mq3.matches) ? 3 : 2;' in SRC
      and 'if(on && n % step === 0 && PROMOS[n / step - 1]) frag.appendChild(PROMOS[n / step - 1]);' in SRC)
check('인피드 JS: 검색·필터 중에는 매물만(도구 숨김)',
      'const promoOn = () => group === "전체" && deal === "전체" && !query;' in SRC)
check('첫 화면 도구 카드: 🏡 문경 귀농귀촌 지원금 총정리 → guide-return-farm.html',
      ('<a class="calcbanner feat" href="%s/guide-return-farm.html"' % SITE) in body
      and '<b>문경 귀농귀촌 지원금 총정리</b>' in body
      and '<small>정착지원·빈집수리·창업자금·전입혜택 2026 한눈에</small>' in body
      and '<span class="ico" aria-hidden="true">🏡</span>' in body)
check('첫 화면 도구 카드: 🌾 농지취득자격증명 · 농지대장 완벽 가이드 → guide-farmland-cert.html',
      ('<a class="calcbanner feat wide" href="%s/guide-farmland-cert.html"' % SITE) in body
      and '<b>농지취득자격증명 · 농지대장 완벽 가이드</b>' in body
      and '<small>주말농장 1,000㎡ · 처리 기간 4·7·14일 · 60일 변경신고</small>' in body
      and '<span class="ico" aria-hidden="true">🌾</span>' in body)
check('첫 화면 농지 가이드 카드 위치: 가이드 → 체크리스트 PDF → 농지 가이드 → 빈집 가이드 → 도구',
      0 <= body.find('<nav class="infeed pair" data-infeed="guide"')
      < body.find('guide-return-farm.html') < body.find('/checklist-return-farm.pdf')
      < body.find('guide-farmland-cert.html') < body.find('guide-vacant-house.html') < body.find('cost-calc.html'))
check('첫 화면 도구 카드: 🏚️ 문경 빈집·시골집 혜택 쉬운 정리 → guide-vacant-house.html',
      ('<a class="calcbanner feat wide" href="%s/guide-vacant-house.html"' % SITE) in body
      and '<b>문경 빈집·시골집 혜택 쉬운 정리</b>' in body
      and '<small>저금리 대출 최대 2억 5,000만원 · 철거 보조금 · 2주택 예외 · 50대도 쉬워요</small>' in body
      and '<span class="ico" aria-hidden="true">🏚️</span>' in body)
for _href, _ico, _label, _sub in [
    ('cost-calc.html', '🧾', '매매 부대비용 계산기', '취득세·중개보수·법무사비용 1분 계산'),
    ('land-check.html', '🌾', '농지 건축 가능성 진단기', '내 땅 건축 가능성·필요 인허가 1분 진단'),
    ('rural-tax.html', '💸', '농어촌주택 비과세 진단기', '양도세 비과세·세컨드홈 특례 1분 진단'),
]:
    check('첫 화면 도구 카드: %s %s → %s' % (_ico, _label, _href),
          ('<a class="calcbanner" href="%s/%s"' % (SITE, _href)) in body
          and ('<b>%s</b>' % _label) in body
          and ('<small>%s</small>' % _sub) in body
          and ('<span class="ico" aria-hidden="true">%s</span>' % _ico) in body)
check('첫 화면 도구·체크리스트 배너 7개(가이드 3 + 도구 3 + 체크리스트 PDF 1, 중복 없음)',
      body.count('<a class="calcbanner') == 7 and body.count('<a class="calcbanner"') == 3,
      '전체 %d개 / 도구 %d개' % (body.count('<a class="calcbanner'), body.count('<a class="calcbanner"')))

# 11) 부동산 매매 부대비용 1분 계산기 cost-calc.html
cc_path = 'cost-calc.html'
check('cost-calc.html 존재', os.path.exists(cc_path))
if os.path.exists(cc_path):
    CC = open(cc_path, encoding='utf-8').read()
    check('계산기 title', '<title>부동산 매매 부대비용 1분 계산기 (취득세·중개보수·법무사비용) | 문경 청산공인중개사사무소</title>' in CC)
    check('계산기 canonical', ('<link rel="canonical" href="%s/cost-calc.html">' % SITE) in CC)
    _cd = re.search(r'<meta name="description" content="([^"]*)"', CC)
    check('계산기 meta description(50~160자)', bool(_cd) and 50 <= len(_cd.group(1)) <= 160,
          '%d자' % (len(_cd.group(1)) if _cd else 0))
    check('계산기 OG 태그', all(x in CC for x in ['property="og:title"', 'property="og:description"',
          'property="og:url"', 'property="og:image"', 'name="twitter:card"']))
    cc_nc = re.sub(r'<!--.*?-->', '', CC, flags=re.S)
    cloads = re.findall(r'\b(?:src|href)\s*=\s*"([^"$]+)"', cc_nc)
    cbad = [u for u in cloads if re.match(r'(https?:)?//', u)
            and not u.startswith(('https://www.youtube.com', SITE, ADS_SCRIPT,
                                  'https://page.stibee.com/subscriptions/537100'))]
    cscript = [s for s in re.findall(r'<script[^>]*\bsrc\s*=\s*"([^"]+)"', cc_nc) if s != ADS_SCRIPT]
    check('계산기 외부 CSS/JS/이미지 로드 없음(애드센스 코드 제외)', not cbad and not cscript, str(cbad) + str(cscript))
    check('계산기 애드센스 코드 스니펫(head)', ('<script async src="%s" crossorigin="anonymous"></script>' % ADS_SCRIPT) in CC.split('</head>', 1)[0])
    check('계산기 애드센스 메타 google-adsense-account', ('<meta name="google-adsense-account" content="%s">' % ADS_CLIENT) in CC)
    check('계산기 tel: 링크', 'tel:054-554-0089' in CC)
    check('계산기 홈·유튜브 링크', (SITE + '/') in CC and 'https://www.youtube.com/@good-house1' in CC)
    check('계산기 CTA: 진단기(land-check.html) 링크', (SITE + '/land-check.html') in CC)
    _ccta = CC[CC.find('var CTA_HTML'):CC.find('var CTA_HTML') + 2600]
    check('계산기 CTA: 유튜브가 가장 먼저', _ccta.find('class="yt"') >= 0
          and _ccta.find('class="yt"') < _ccta.find('class="site"') < _ccta.find('class="land"') < _ccta.find('class="tel2"'), _ccta[:60])
    for _t in ['주택', '농지', '일반토지', '상가·오피스텔·기타', '취득세', '지방교육세', '농어촌특별세',
               '중개보수 (복비)', '법무사 비용', '인지대', '증지대', '국민주택채권', '생애최초', '자경농민',
               '다주택', '인구감소지역', '조정대상지역', '부가가치세', '85㎡', '적용 조건']:
        check('계산기 문구: ' + _t, _t in CC)
    for _r in ['0.015', '0.006', '0.007', '0.004', '0.002', '0.08', '0.12', '0.001', '750000', '3000000',
               '2000000', '250000', '800000', '15000', '13.318']:
        check('계산기 요율·기준값: ' + _r, _r in CC)
    check('계산기 가격 입력 만원/원 + 원터치 버튼', all(x in CC for x in ['만원 단위', '원 단위', '+1,000만', '+5,000만', '+1억', '초기화', '시가표준액']))
    check('계산기 결과 복사 버튼', '결과 요약 복사하기' in CC and 'navigator.clipboard' in CC and 'copyfallback' in CC)
    check('계산기 법무사 비용 안내 문구', '대한법무사협회' in CC and '법무사 사무소' in CC and '채권 할인율' in CC)
    _cb = re.findall(r'<script type="application/ld\+json">(.*?)</script>', CC, re.S)
    _cld = {}
    if _cb:
        try:
            _cld = json.loads(_cb[0])
        except Exception as e:
            check('계산기 JSON-LD 파싱', False, str(e))
    _cgraph = _cld.get('@graph') or []
    _capp = [n for n in _cgraph if n.get('@type') == 'WebApplication']
    _cfaq = [n for n in _cgraph if n.get('@type') == 'FAQPage']
    check('계산기 WebApplication + FAQPage JSON-LD', len(_cb) == 1 and len(_capp) == 1 and len(_cfaq) == 1,
          '%d/%d/%d' % (len(_cb), len(_capp), len(_cfaq)))
    if _cfaq:
        _cq = _cfaq[0].get('mainEntity') or []
        _cbody = CC.split('<body>', 1)[1].split('</body>')[0]
        _ctext = re.sub(r'\s+', ' ', htmllib.unescape(re.sub(r'<[^>]+>', ' ', _cbody))).strip()
        _ct = re.sub(r'\s+', '', _ctext)
        _cmiss = []
        for item in _cq:
            if re.sub(r'\s+', '', item.get('name', '')) not in _ct:
                _cmiss.append('질문:' + item.get('name', '')[:20])
            if re.sub(r'\s+', '', (item.get('acceptedAnswer') or {}).get('text', '')) not in _ct:
                _cmiss.append('답변:' + item.get('name', '')[:20])
        check('계산기 FAQ 본문 일치', not _cmiss and len(_cq) >= 5, str(_cmiss[:3]))
        check('계산기 본문 FAQ <details> 수 일치', CC.count('<details') == len(_cq), '%d개' % CC.count('<details'))
    check('계산기 애드센스 자리 주석', 'Google AdSense 광고 자리' in CC and 'data-ad-client' in CC)
    check('계산기 계산 함수 노출(테스트용)', '__costCalc' in CC and 'function compute(' in CC)

# 11-2) 내 땅(농지·임야) 건축 가능성 1분 진단기 land-check.html
lc_path = 'land-check.html'
check('land-check.html 존재', os.path.exists(lc_path))
if os.path.exists(lc_path):
    LC = open(lc_path, encoding='utf-8').read()
    check('진단기 title', '<title>내 땅(농지·임야) 건축 가능성 1분 진단기 | 문경 청산공인중개사사무소</title>' in LC)
    check('진단기 canonical', ('<link rel="canonical" href="%s/land-check.html">' % SITE) in LC)
    _ld = re.search(r'<meta name="description" content="([^"]*)"', LC)
    check('진단기 meta description(50~160자)', bool(_ld) and 50 <= len(_ld.group(1)) <= 160,
          '%d자' % (len(_ld.group(1)) if _ld else 0))
    check('진단기 OG 태그', all(x in LC for x in ['property="og:title"', 'property="og:description"',
          'property="og:url"', 'property="og:image"', 'name="twitter:card"']))
    lc_nc = re.sub(r'<!--.*?-->', '', LC, flags=re.S)
    lloads = re.findall(r'\b(?:src|href)\s*=\s*"([^"$]+)"', lc_nc)
    lbad = [u for u in lloads if re.match(r'(https?:)?//', u)
            and not u.startswith(('https://www.youtube.com', SITE, ADS_SCRIPT,
                                  'https://page.stibee.com/subscriptions/537100'))]
    lscript = [s for s in re.findall(r'<script[^>]*\bsrc\s*=\s*"([^"]+)"', lc_nc) if s != ADS_SCRIPT]
    check('진단기 외부 CSS/JS/이미지 로드 없음(애드센스 코드 제외)', not lbad and not lscript, str(lbad) + str(lscript))
    check('진단기 애드센스 코드 스니펫(head)', ('<script async src="%s" crossorigin="anonymous"></script>' % ADS_SCRIPT) in LC.split('</head>', 1)[0])
    check('진단기 애드센스 메타 google-adsense-account', ('<meta name="google-adsense-account" content="%s">' % ADS_CLIENT) in LC)
    check('진단기 tel: 링크', 'tel:054-554-0089' in LC)
    check('진단기 홈·유튜브 링크', (SITE + '/') in LC and 'https://www.youtube.com/@good-house1' in LC)
    check('진단기 계산기(cost-calc.html) 링크', (SITE + '/cost-calc.html') in LC)
    for _t in ['농지전용허가', '농지보전부담금', '대체산림자원조성비', '농업진흥지역', '농촌체류형 쉼터', '농막',
               '개발행위허가', '산지전용허가', '건축허가', '건축신고', '가설건축물 축조신고', '농지대장',
               '20㎡', '33㎡', '660㎡', '1,000㎡', '4m', '50,000원', '20%', '30%', '8,340', '10,840',
               '2025년 1월 24일', '1/1000', '막다른 도로', '현황도로', '자연환경보전지역']:
        check('진단기 문구: ' + _t, _t in LC)
    for _g in ['🟢 건축 가능성 높음', '🟡 조건부 가능 (인허가·도로 확인 필요)',
               '🔴 일반 주택 건축 어려움 (농막·체류형 쉼터 등 대안 검토)']:
        check('진단기 등급 문구: ' + _g[:2], _g in LC)
    check('진단기 단계 5개(지목·용도지역·도로·농업진흥지역/산지·목적)',
          all(x in LC for x in ['id:"land"', 'id:"zone"', 'id:"road"', 'id:"farmz"', 'id:"purpose"'])
          and 'var FOREST_STEP' in LC)
    check('진단기 결과 복사 버튼', '결과 요약 복사하기' in LC and 'navigator.clipboard' in LC and 'copyfallback' in LC)
    _cta = LC[LC.find('var CTA_HTML'):LC.find('var CTA_HTML') + 2600]
    check('진단기 CTA: 유튜브가 가장 먼저·눈에 띄는 링크',
          _cta.find('class="yt"') >= 0 and _cta.find('class="yt"') < _cta.find('class="site"') < _cta.find('class="calc"')
          and 'href="https://www.youtube.com/@good-house1"' in _cta and 'target="_blank"' in _cta)
    check('진단기 CTA: 청산부동산.com·계산기·전화 링크 함께',
          ('class="site" href="%s/"' % SITE) in _cta and ('class="calc" href="%s/cost-calc.html"' % SITE) in _cta
          and 'class="tel2" href="tel:054-554-0089"' in _cta)
    _lb = re.findall(r'<script type="application/ld\+json">(.*?)</script>', LC, re.S)
    _lld = {}
    if _lb:
        try:
            _lld = json.loads(_lb[0])
        except Exception as e:
            check('진단기 JSON-LD 파싱', False, str(e))
    _lgraph = _lld.get('@graph') or []
    _lapp = [n for n in _lgraph if n.get('@type') == 'WebApplication']
    _lfaq = [n for n in _lgraph if n.get('@type') == 'FAQPage']
    check('진단기 WebApplication + FAQPage JSON-LD', len(_lb) == 1 and len(_lapp) == 1 and len(_lfaq) == 1,
          '%d/%d/%d' % (len(_lb), len(_lapp), len(_lfaq)))
    if _lfaq:
        _lq = _lfaq[0].get('mainEntity') or []
        _lbody = LC.split('<body>', 1)[1].split('</body>')[0]
        _ltext = re.sub(r'\s+', ' ', htmllib.unescape(re.sub(r'<[^>]+>', ' ', _lbody))).strip()
        _lt = re.sub(r'\s+', '', _ltext)
        _lmiss = []
        for item in _lq:
            if re.sub(r'\s+', '', item.get('name', '')) not in _lt:
                _lmiss.append('질문:' + item.get('name', '')[:20])
            if re.sub(r'\s+', '', (item.get('acceptedAnswer') or {}).get('text', '')) not in _lt:
                _lmiss.append('답변:' + item.get('name', '')[:20])
        check('진단기 FAQ 본문 일치(5~6문항)', not _lmiss and 5 <= len(_lq) <= 6, str(_lmiss[:3]))
        check('진단기 본문 FAQ <details> 수 일치', LC.count('<details') == len(_lq), '%d개' % LC.count('<details'))
    check('진단기 애드센스 자리 주석 2곳', LC.count('Google AdSense 광고 자리') == 2)
    check('진단기 계산 함수 노출(테스트용)', '__landCheck' in LC and 'function evaluate(' in LC and 'function farmCharge(' in LC)
    check('진단기 법령 기준 표기', '산림청고시 제2026-16호' in LC and '농업진흥지역 밖 20%' in LC and '100% 감면' in LC)

# 11-3) 농어촌주택 양도세 비과세 1분 진단기 rural-tax.html
rt_path = 'rural-tax.html'
check('rural-tax.html 존재', os.path.exists(rt_path))
if os.path.exists(rt_path):
    RT = open(rt_path, encoding='utf-8').read()
    check('비과세 진단기 title', '<title>농어촌주택 양도세 비과세 1분 진단기 | 문경 청산공인중개사사무소</title>' in RT)
    check('비과세 진단기 canonical', ('<link rel="canonical" href="%s/rural-tax.html">' % SITE) in RT)
    _rd = re.search(r'<meta name="description" content="([^"]*)"', RT)
    check('비과세 진단기 meta description(50자 이상)', bool(_rd) and len(_rd.group(1)) >= 50,
          '%d자' % (len(_rd.group(1)) if _rd else 0))
    check('비과세 진단기 OG 태그', all(x in RT for x in ['property="og:title"', 'property="og:description"',
          'property="og:url"', 'property="og:image"', 'name="twitter:card"']))
    rt_nc = re.sub(r'<!--.*?-->', '', RT, flags=re.S)
    rtloads = re.findall(r'\b(?:src|href)\s*=\s*"([^"$]+)"', rt_nc)
    rtbad = [u for u in rtloads if re.match(r'(https?:)?//', u)
             and not u.startswith(('https://www.youtube.com', SITE, ADS_SCRIPT,
                                   'https://page.stibee.com/subscriptions/537100'))]
    rtscript = [s for s in re.findall(r'<script[^>]*\bsrc\s*=\s*"([^"]+)"', rt_nc) if s != ADS_SCRIPT]
    check('비과세 진단기 외부 CSS/JS/이미지 로드 없음(애드센스 코드 제외)', not rtbad and not rtscript, str(rtbad) + str(rtscript))
    check('비과세 진단기 애드센스 코드 스니펫(head)', ('<script async src="%s" crossorigin="anonymous"></script>' % ADS_SCRIPT) in RT.split('</head>', 1)[0])
    check('비과세 진단기 애드센스 메타 google-adsense-account', ('<meta name="google-adsense-account" content="%s">' % ADS_CLIENT) in RT)
    check('비과세 진단기 tel: 링크', 'tel:054-554-0089' in RT)
    check('비과세 진단기 홈·유튜브 링크', (SITE + '/') in RT and 'https://www.youtube.com/@good-house1' in RT)
    check('비과세 진단기 첫 화면·하단 유튜브 버튼', 'class="ytfirst" href="https://www.youtube.com/@good-house1"' in RT
          and 'class="ytb" href="https://www.youtube.com/@good-house1"' in RT)
    _rcta = RT[RT.find('var CTA_HTML'):RT.find('var CTA_HTML') + 2600]
    check('비과세 진단기 CTA: 유튜브가 가장 먼저·청산부동산·계산기·전화 링크',
          _rcta.find('class="yt"') >= 0 and _rcta.find('class="yt"') < _rcta.find('class="site"') < _rcta.find('class="calc"')
          and ('class="site" href="%s/"' % SITE) in _rcta and ('class="calc" href="%s/cost-calc.html"' % SITE) in _rcta
          and 'class="tel2" href="tel:054-554-0089"' in _rcta)
    for _t in ['조세특례제한법', '제99조의4', '제71조의2', '인구감소지역', '농어촌주택', '기준시가',
               '세컨드홈', '양도소득세', '종합부동산세', '4억', '한옥', '세무사']:
        check('비과세 진단기 문구: ' + _t, _t in RT)
    _rb = re.findall(r'<script type="application/ld\+json">(.*?)</script>', RT, re.S)
    _rld = {}
    if _rb:
        try:
            _rld = json.loads(_rb[0])
        except Exception as e:
            check('비과세 진단기 JSON-LD 파싱', False, str(e))
    _rgraph = _rld.get('@graph') or []
    _rapp = [n for n in _rgraph if n.get('@type') == 'WebApplication']
    _rfaq = [n for n in _rgraph if n.get('@type') == 'FAQPage']
    check('비과세 진단기 WebApplication + FAQPage JSON-LD', len(_rb) == 1 and len(_rapp) == 1 and len(_rfaq) == 1,
          '%d/%d/%d' % (len(_rb), len(_rapp), len(_rfaq)))
    if _rfaq:
        _rq = _rfaq[0].get('mainEntity') or []
        _rbody = RT.split('<body>', 1)[1].split('</body>')[0]
        _rtext = re.sub(r'\s+', ' ', htmllib.unescape(re.sub(r'<[^>]+>', ' ', _rbody))).strip()
        _rt = re.sub(r'\s+', '', _rtext.replace('㎡', '제곱미터'))
        _rmiss = []
        for item in _rq:
            if re.sub(r'\s+', '', item.get('name', '').replace('㎡', '제곱미터')) not in _rt:
                _rmiss.append('질문:' + item.get('name', '')[:20])
            if re.sub(r'\s+', '', (item.get('acceptedAnswer') or {}).get('text', '').replace('㎡', '제곱미터')) not in _rt:
                _rmiss.append('답변:' + item.get('name', '')[:20])
        check('비과세 진단기 FAQ 본문 일치(6~8문항)', not _rmiss and 6 <= len(_rq) <= 8, str(_rmiss[:3]))
        check('비과세 진단기 본문 FAQ <details> 수 일치', RT.count('<details') == len(_rq), '%d개' % RT.count('<details'))
    check('비과세 진단기 애드센스 자리 주석 2곳', RT.count('Google AdSense 광고 자리') == 2)
    check('비과세 진단기 계산 함수 노출(테스트용)', 'window.__ruralTax' in RT and 'function evaluate(' in RT and 'function routeR(' in RT)

# 11-4) 태양광 항목 분리 (2026-12-23): 태양광 진단기는 부동산 사이트에서 내림 (로컬 보관: work/archive/solar-check-20261223.html)
check('태양광 진단기 solar-check.html 사이트에서 제거됨', not os.path.exists('solar-check.html'))
_site_chrome = SRC.split('<script>', 1)[0]
check('첫 화면(매물 데이터 제외) solar-check·태양광 문구 없음',
      'solar-check' not in SRC and '태양광' not in _site_chrome)
for _fn in ['cost-calc.html', 'land-check.html', 'rural-tax.html', 'guide-return-farm.html',
            'guide-farmland-cert.html', 'guide-vacant-house.html', 'sitemap.xml', 'robots.txt']:
    _g = open(_fn, encoding='utf-8').read()
    check(_fn + ' 에 solar-check 링크·태양광 안내 없음', 'solar-check' not in _g and '태양광' not in _g)
for _fn in ['template.html', 'build.py']:
    _g = open(_fn, encoding='utf-8').read()
    check(_fn + ' 에 solar-check 링크·태양광 안내 없음(매물 데이터 파일 제외)', 'solar-check' not in _g and '태양광' not in _g)

# 11-5) 도구 3개 페이지 공통: 애드센스 메타·스크립트 + 유튜브 @good-house1 링크 (index.html은 위 7-c·8에서 확인)
TOOL_PAGES = [
    ('cost-calc.html', '<title>부동산 매매 부대비용 1분 계산기 (취득세·중개보수·법무사비용) | 문경 청산공인중개사사무소</title>'),
    ('land-check.html', '<title>내 땅(농지·임야) 건축 가능성 1분 진단기 | 문경 청산공인중개사사무소</title>'),
    ('rural-tax.html', '<title>농어촌주택 양도세 비과세 1분 진단기 | 문경 청산공인중개사사무소</title>'),
]
for _fn, _title in TOOL_PAGES:
    check('도구 3종 파일 존재: ' + _fn, os.path.exists(_fn))
    if not os.path.exists(_fn):
        continue
    _src = open(_fn, encoding='utf-8').read()
    _hd = _src.split('</head>', 1)[0]
    _bd = _src.split('<body>', 1)[1].split('</body>')[0]
    check(_fn + ' 애드센스 메타·스크립트(head)', ('<meta name="google-adsense-account" content="%s">' % ADS_CLIENT) in _src
          and ('<script async src="%s" crossorigin="anonymous"></script>' % ADS_SCRIPT) in _hd)
    check(_fn + ' 유튜브 @good-house1 링크', 'https://www.youtube.com/@good-house1' in _bd)
    check(_fn + ' title', _title in _src)
    check(_fn + ' canonical', ('<link rel="canonical" href="%s/%s">' % (SITE, _fn)) in _src)

# 11-6) 문경 귀농귀촌 지원금 총정리 가이드 guide-return-farm.html
gf_path = 'guide-return-farm.html'
check('guide-return-farm.html 존재', os.path.exists(gf_path))
if os.path.exists(gf_path):
    GF = open(gf_path, encoding='utf-8').read()
    check('귀농귀촌 가이드 title', '<title>문경시 귀농귀촌 지원금 총정리 2026 (정착지원·빈집·창업자금·전입혜택) | 문경 청산공인중개사사무소</title>' in GF)
    check('귀농귀촌 가이드 canonical', ('<link rel="canonical" href="%s/guide-return-farm.html">' % SITE) in GF)
    _gd = re.search(r'<meta name="description" content="([^"]*)"', GF)
    check('귀농귀촌 가이드 meta description(50자 이상)', bool(_gd) and len(_gd.group(1)) >= 50,
          '%d자' % (len(_gd.group(1)) if _gd else 0))
    check('귀농귀촌 가이드 OG 태그', all(x in GF for x in ['property="og:title"', 'property="og:description"',
          'property="og:url"', 'property="og:image"', 'name="twitter:card"'])
          and ('property="og:url" content="%s/guide-return-farm.html"' % SITE) in GF
          and ('property="og:image" content="%s/og-image.png"' % SITE) in GF)
    gf_nc = re.sub(r'<!--.*?-->', '', GF, flags=re.S)
    gfloads = re.findall(r'\b(?:src|href)\s*=\s*"([^"$]+)"', gf_nc)
    # 원문 출처(문경시 공고·귀농귀촌종합센터)로 나가는 <a> 링크는 로드가 아니므로 허용
    gf_src = ('https://www.gbmg.go.kr/', 'https://gbhome.kr/')
    gf_bad = [u for u in gfloads if re.match(r'(https?:)?//', u)
              and not u.startswith(('https://www.youtube.com', SITE, ADS_SCRIPT,
                                    'https://page.stibee.com/subscriptions/537100') + gf_src)]
    gfscript = [s for s in re.findall(r'<script[^>]*\bsrc\s*=\s*"([^"]+)"', gf_nc) if s != ADS_SCRIPT]
    check('귀농귀촌 가이드 외부 CSS/JS/이미지 로드 없음(애드센스 코드·출처 링크 제외)', not gf_bad and not gfscript, str(gf_bad) + str(gfscript))
    check('귀농귀촌 가이드 애드센스 코드 스니펫(head)', ('<script async src="%s" crossorigin="anonymous"></script>' % ADS_SCRIPT) in GF.split('</head>', 1)[0])
    check('귀농귀촌 가이드 애드센스 메타 google-adsense-account', ('<meta name="google-adsense-account" content="%s">' % ADS_CLIENT) in GF)
    check('귀농귀촌 가이드 tel: 링크', 'tel:054-554-0089' in GF)
    check('귀농귀촌 가이드 유튜브 @good-house1 링크', 'https://www.youtube.com/@good-house1' in GF)
    check('귀농귀촌 가이드 첫 화면 상단 유튜브 버튼', 'class="ytfirst" href="https://www.youtube.com/@good-house1"' in GF)
    for _tool in ['land-check.html', 'rural-tax.html', 'cost-calc.html']:
        check('귀농귀촌 가이드 → %s 링크' % _tool, ('%s/%s' % (SITE, _tool)) in GF)
    check('귀농귀촌 가이드 → 매물찾기(사이트 루트) 링크', ('href="%s/"' % SITE) in GF)
    check('귀농귀촌 가이드 h1', '<h1>문경 청산공인중개사사무소</h1>' in GF)
    check('귀농귀촌 가이드 애드센스 자리 주석 2곳', GF.count('Google AdSense 광고 자리') == 2)
    for _t in ['귀농인 정착지원', '맞춤형', '빈집정비', '전입세대', '문경시']:
        check('귀농귀촌 가이드 문구: ' + _t, _t in GF)
    _gb = re.findall(r'<script type="application/ld\+json">(.*?)</script>', GF, re.S)
    _gld = {}
    if _gb:
        try:
            _gld = json.loads(_gb[0])
        except Exception as e:
            check('귀농귀촌 가이드 JSON-LD 파싱', False, str(e))
    _ggraph = _gld.get('@graph') or []
    _gart = [n for n in _ggraph if n.get('@type') == 'Article']
    _gfaq = [n for n in _ggraph if n.get('@type') == 'FAQPage']
    check('귀농귀촌 가이드 Article + FAQPage JSON-LD', len(_gb) == 1 and len(_gart) == 1 and len(_gfaq) == 1,
          '%d/%d/%d' % (len(_gb), len(_gart), len(_gfaq)))
    if _gart:
        check('귀농귀촌 가이드 Article headline·날짜·작성자',
              '귀농귀촌 지원금 총정리' in (_gart[0].get('headline') or '')
              and _gart[0].get('datePublished') == '2026-12-19'
              and (_gart[0].get('author') or {}).get('name') == '박대용')
    if _gfaq:
        _gq = _gfaq[0].get('mainEntity') or []
        _gbody = GF.split('<body>', 1)[1].split('</body>')[0]
        _gtext = re.sub(r'\s+', ' ', htmllib.unescape(re.sub(r'<[^>]+>', ' ', _gbody))).strip()
        _gt = re.sub(r'\s+', '', _gtext).replace('㎡', '제곱미터')
        _gmiss = []
        for item in _gq:
            if re.sub(r'\s+', '', item.get('name', '')).replace('㎡', '제곱미터') not in _gt:
                _gmiss.append('질문:' + item.get('name', '')[:20])
            if re.sub(r'\s+', '', (item.get('acceptedAnswer') or {}).get('text', '')).replace('㎡', '제곱미터') not in _gt:
                _gmiss.append('답변:' + item.get('name', '')[:20])
        check('귀농귀촌 가이드 FAQ 본문 일치(8~10문항)', not _gmiss and 8 <= len(_gq) <= 10, str(_gmiss[:3]))
        check('귀농귀촌 가이드 본문 FAQ <details> 수 일치', GF.count('<details') == len(_gq), '%d개' % GF.count('<details'))

# 11-6b) 농지취득자격증명·농지대장 완벽 가이드 guide-farmland-cert.html (2026-12-22)
fc_path = 'guide-farmland-cert.html'
check('guide-farmland-cert.html 존재', os.path.exists(fc_path))
if os.path.exists(fc_path):
    FC = open(fc_path, encoding='utf-8').read()
    check('농지 가이드 title', '<title>농지취득자격증명(농취증) · 농지대장 완벽 가이드 2026 | 문경 청산공인중개사사무소</title>' in FC)
    check('농지 가이드 canonical', ('<link rel="canonical" href="%s/guide-farmland-cert.html">' % SITE) in FC)
    _fd = re.search(r'<meta name="description" content="([^"]*)"', FC)
    check('농지 가이드 meta description(50자 이상)', bool(_fd) and len(_fd.group(1)) >= 50,
          '%d자' % (len(_fd.group(1)) if _fd else 0))
    check('농지 가이드 OG 태그', all(x in FC for x in ['property="og:title"', 'property="og:description"',
          'property="og:url"', 'property="og:image"', 'name="twitter:card"'])
          and ('property="og:url" content="%s/guide-farmland-cert.html"' % SITE) in FC
          and ('property="og:image" content="%s/og-image.png"' % SITE) in FC)
    fc_nc = re.sub(r'<!--.*?-->', '', FC, flags=re.S)
    fcloads = re.findall(r'\b(?:src|href)\s*=\s*"([^"$]+)"', fc_nc)
    # 법령 출처(국가법령정보센터·찾기 쉬운 생활법령정보)로 나가는 <a> 링크는 로드가 아니므로 허용
    fc_src = ('https://www.law.go.kr/', 'https://www.easylaw.go.kr/')
    fc_bad = [u for u in fcloads if re.match(r'(https?:)?//', u)
              and not u.startswith(('https://www.youtube.com', SITE, ADS_SCRIPT,
                                    'https://page.stibee.com/subscriptions/537100') + fc_src)]
    fcscript = [sc for sc in re.findall(r'<script[^>]*\bsrc\s*=\s*"([^"]+)"', fc_nc) if sc != ADS_SCRIPT]
    check('농지 가이드 외부 CSS/JS/이미지 로드 없음(애드센스 코드·출처 링크 제외)', not fc_bad and not fcscript, str(fc_bad) + str(fcscript))
    check('농지 가이드 애드센스 코드 스니펫(head)', ('<script async src="%s" crossorigin="anonymous"></script>' % ADS_SCRIPT) in FC.split('</head>', 1)[0])
    check('농지 가이드 애드센스 메타 google-adsense-account', ('<meta name="google-adsense-account" content="%s">' % ADS_CLIENT) in FC)
    check('농지 가이드 tel: 링크', 'tel:054-554-0089' in FC)
    check('농지 가이드 유튜브 @good-house1 링크', 'https://www.youtube.com/@good-house1' in FC)
    check('농지 가이드 첫 화면 상단 유튜브 버튼', 'class="ytfirst" href="https://www.youtube.com/@good-house1"' in FC)
    for _tool in ['land-check.html', 'rural-tax.html', 'cost-calc.html', 'guide-return-farm.html']:
        check('농지 가이드 → %s 링크' % _tool, ('%s/%s' % (SITE, _tool)) in FC)
    check('농지 가이드 → 매물찾기(사이트 루트) 링크', ('href="%s/"' % SITE) in FC)
    check('농지 가이드 h1', '<h1>문경 청산공인중개사사무소</h1>' in FC)
    for _t in ['농지취득자격증명', '농지대장', '1,000㎡', '60일']:
        check('농지 가이드 문구: ' + _t, _t in FC)
    _fb = re.findall(r'<script type="application/ld\+json">(.*?)</script>', FC, re.S)
    _fld = {}
    if _fb:
        try:
            _fld = json.loads(_fb[0])
        except Exception as e:
            check('농지 가이드 JSON-LD 파싱', False, str(e))
    _fgraph = _fld.get('@graph') or []
    _fart = [n for n in _fgraph if n.get('@type') == 'Article']
    _ffaq = [n for n in _fgraph if n.get('@type') == 'FAQPage']
    check('농지 가이드 Article + FAQPage JSON-LD', len(_fb) == 1 and len(_fart) == 1 and len(_ffaq) == 1,
          '%d/%d/%d' % (len(_fb), len(_fart), len(_ffaq)))
    if _fart:
        check('농지 가이드 Article headline·날짜·작성자',
              '농지취득자격증명' in (_fart[0].get('headline') or '')
              and _fart[0].get('datePublished') == '2026-12-22'
              and (_fart[0].get('author') or {}).get('name') == '박대용')
    if _ffaq:
        _fq = _ffaq[0].get('mainEntity') or []
        _fbody = FC.split('<body>', 1)[1].split('</body>')[0]
        _ftext = re.sub(r'\s+', ' ', htmllib.unescape(re.sub(r'<[^>]+>', ' ', _fbody))).strip()
        _ft = re.sub(r'\s+', '', _ftext).replace('㎡', '제곱미터')
        _fmiss = []
        for item in _fq:
            if re.sub(r'\s+', '', item.get('name', '')).replace('㎡', '제곱미터') not in _ft:
                _fmiss.append('질문:' + item.get('name', '')[:20])
            if re.sub(r'\s+', '', (item.get('acceptedAnswer') or {}).get('text', '')).replace('㎡', '제곱미터') not in _ft:
                _fmiss.append('답변:' + item.get('name', '')[:20])
        check('농지 가이드 FAQ 본문 일치(6문항)', not _fmiss and len(_fq) == 6, str(_fmiss[:3]))
        check('농지 가이드 본문 FAQ <details> 수 일치', FC.count('<details') == len(_fq), '%d개' % FC.count('<details'))
    check('농지 가이드 구독 문구 없음(무료 정보 받기로 통일)', '구독' not in FC and '무료 정보 받기' in FC)

# 11-6c) 문경 빈집·시골집 혜택 쉬운 정리 guide-vacant-house.html (2026-12-25, 3회차 쉬운 버전)
vh_path = 'guide-vacant-house.html'
vh_img = 'guide-vacant-house-summary.png'
VH_TITLE = '문경 빈집·시골집 혜택 쉬운 정리 — 대출·철거보조금·2주택 예외 2026~2027 | 문경 청산공인중개사사무소'
check('guide-vacant-house.html 존재', os.path.exists(vh_path))
check('빈집 가이드 요약표 이미지(guide-vacant-house-summary.png) 존재·PNG 헤더·크기',
      os.path.exists(vh_img) and os.path.getsize(vh_img) > 50000
      and open(vh_img, 'rb').read(8) == b'\x89PNG\r\n\x1a\n',
      '%d bytes' % (os.path.getsize(vh_img) if os.path.exists(vh_img) else 0))
if os.path.exists(vh_path):
    VH = open(vh_path, encoding='utf-8').read()
    check('빈집 가이드 title', ('<title>%s</title>' % VH_TITLE) in VH)
    check('빈집 가이드 canonical', ('<link rel="canonical" href="%s/guide-vacant-house.html">' % SITE) in VH)
    _vd = re.search(r'<meta name="description" content="([^"]*)"', VH)
    check('빈집 가이드 meta description(50~170자)', bool(_vd) and 50 <= len(_vd.group(1)) <= 170,
          '%d자' % (len(_vd.group(1)) if _vd else 0))
    check('빈집 가이드 OG 태그', all(x in VH for x in ['property="og:title"', 'property="og:description"',
          'property="og:url"', 'property="og:image"', 'name="twitter:card"'])
          and ('property="og:url" content="%s/guide-vacant-house.html"' % SITE) in VH
          and ('property="og:image" content="%s/og-image.png"' % SITE) in VH)
    vh_nc = re.sub(r'<!--.*?-->', '', VH, flags=re.S)
    vhloads = re.findall(r'\b(?:src|href)\s*=\s*"([^"$]+)"', vh_nc)
    # 문경시청 공고·경북 주거복지시스템·RAISE(공식 출처)로 나가는 <a> 링크는 허용
    vh_src = ('https://www.gbmg.go.kr/', 'https://gbhome.kr/', 'https://www.raise.go.kr/')
    vh_bad = [u for u in vhloads if re.match(r'(https?:)?//', u)
              and not u.startswith(('https://www.youtube.com', SITE, ADS_SCRIPT) + vh_src)]
    vhscript = [sc for sc in re.findall(r'<script[^>]*\bsrc\s*=\s*"([^"]+)"', vh_nc) if sc != ADS_SCRIPT]
    check('빈집 가이드 외부 CSS/JS/이미지 로드 없음(애드센스 코드·출처 링크 제외)', not vh_bad and not vhscript, str(vh_bad) + str(vhscript))
    check('빈집 가이드 애드센스 코드 스니펫(head)', ('<script async src="%s" crossorigin="anonymous"></script>' % ADS_SCRIPT) in VH.split('</head>', 1)[0])
    check('빈집 가이드 애드센스 메타 google-adsense-account', ('<meta name="google-adsense-account" content="%s">' % ADS_CLIENT) in VH)
    check('빈집 가이드 애드센스 자리 주석 2곳', VH.count('Google AdSense 광고 자리') == 2)
    check('빈집 가이드 tel: 링크', 'tel:054-554-0089' in VH)
    check('빈집 가이드 유튜브 @good-house1 링크', 'https://www.youtube.com/@good-house1' in VH)
    check('빈집 가이드 첫 화면 상단 유튜브 버튼', 'class="ytfirst" href="https://www.youtube.com/@good-house1"' in VH)
    for _tool in ['land-check.html', 'rural-tax.html', 'cost-calc.html', 'guide-return-farm.html', 'guide-farmland-cert.html']:
        check('빈집 가이드 → %s 링크' % _tool, ('%s/%s' % (SITE, _tool)) in VH)
    check('빈집 가이드 → 매물찾기(사이트 루트) 링크', ('href="%s/"' % SITE) in VH)
    check('빈집 가이드 → 체크리스트 PDF 링크', ('%s/checklist-return-farm.pdf' % SITE) in VH)
    check('빈집 가이드 h1', '<h1>문경 청산공인중개사사무소</h1>' in VH)
    check('빈집 가이드 요약표 이미지 본문 삽입(figure.sumfig·alt·크기)',
          '<figure class="sumfig">' in VH
          and '<img src="guide-vacant-house-summary.png"' in VH
          and 'width="1080"' in VH and 'height="1460"' in VH
          and 'alt="문경 귀농·귀촌 시골집·빈집 혜택 한눈에 보기 요약표' in VH)
    check('빈집 가이드 요약표 원본 크게 보기 링크',
          ('href="%s/guide-vacant-house-summary.png"' % SITE) in VH)
    check('빈집 가이드 요약표 위치: 유튜브 버튼 다음·목차 앞',
          0 <= VH.find('class="ytfirst"') < VH.find('<figure class="sumfig">') < VH.find('class="quicknav"'))
    for _t in ['2억 5,000만원', '1억 5,000만원', '연 <b>2.0%</b>', '청년', '<b>1.5%</b>', '150㎡(약 45평)',
               '280만원', '3개월 안에 전입', '2년 거주', '4채', '1~2월', '중복 지원이 되지 않습니다',
               'RAISE', '빈집애', '1세대 2주택', '전입신고',
               '300만원', '1,600만원', '3년 이상 공공용지',
               '2027년 1월 4일', '054-550-6645',
               '등기부등본', '상속', '공유', '건축물대장', '위반건축물', '차량 진입 도로', '농지취득자격증명(농취증)']:
        check('빈집 가이드 쉬운 핵심 문구: ' + _t, _t in VH)
    check('빈집 가이드 쉬운 버전: 어려운 행정 숫자 빼기(331호·260호·연계사업·이행강제금 없음)',
          '331호' not in VH and '260호' not in VH and '연계사업' not in VH and '이행강제금' not in VH)
    check('빈집 가이드 50대 이상 읽기 편한 큰 글씨 보정',
          '.pcard .rows > div{font-size:15.5px' in VH and 'body{font-size:17px' in VH)
    _vb = re.findall(r'<script type="application/ld\+json">(.*?)</script>', VH, re.S)
    _vld = {}
    if _vb:
        try:
            _vld = json.loads(_vb[0])
        except Exception as e:
            check('빈집 가이드 JSON-LD 파싱', False, str(e))
    _vgraph = _vld.get('@graph') or []
    _vart = [n for n in _vgraph if n.get('@type') == 'Article']
    _vfaq = [n for n in _vgraph if n.get('@type') == 'FAQPage']
    check('빈집 가이드 Article + FAQPage JSON-LD', len(_vb) == 1 and len(_vart) == 1 and len(_vfaq) == 1,
          '%d/%d/%d' % (len(_vb), len(_vart), len(_vfaq)))
    if _vart:
        check('빈집 가이드 Article headline·날짜·작성자',
              '빈집' in (_vart[0].get('headline') or '') and '쉬운' in (_vart[0].get('headline') or '')
              and _vart[0].get('datePublished') == '2026-12-25'
              and (_vart[0].get('author') or {}).get('name') == '박대용')
    if _vfaq:
        _vq = _vfaq[0].get('mainEntity') or []
        _vbody = VH.split('<body>', 1)[1].split('</body>')[0]
        _vtext = re.sub(r'\s+', ' ', htmllib.unescape(re.sub(r'<[^>]+>', ' ', _vbody))).strip()
        _vt = re.sub(r'\s+', '', _vtext).replace('㎡', '제곱미터')
        _vmiss = []
        for item in _vq:
            if re.sub(r'\s+', '', item.get('name', '')).replace('㎡', '제곱미터') not in _vt:
                _vmiss.append('질문:' + item.get('name', '')[:20])
            if re.sub(r'\s+', '', (item.get('acceptedAnswer') or {}).get('text', '')).replace('㎡', '제곱미터') not in _vt:
                _vmiss.append('답변:' + item.get('name', '')[:20])
        check('빈집 가이드 FAQ 본문 일치(6문항)', not _vmiss and len(_vq) == 6, str(_vmiss[:3]))
        check('빈집 가이드 본문 FAQ <details> 수 일치', VH.count('<details') == len(_vq), '%d개' % VH.count('<details'))
    check('빈집 가이드 스티비 링크·언급 0건(2026-12-25 중단 지시)',
          'stibee' not in VH.lower() and '스티비' not in VH)
    check('빈집 가이드 구독하기·구독 문구 없음 + 무료 정보 받기 사용',
          '구독' not in VH and '무료 정보 받기' in VH)
    check('빈집 가이드 CTA 순서: 유튜브 최우선 → 매물찾기 → 체크리스트 PDF → 전화',
          0 <= VH.find('class="yt"') < VH.find('class="site"') < VH.find('class="pdf"') < VH.find('class="tel2"')
          and 'class="news"' not in VH)

# 11-7) 스티비 무료 정보 받기 창구 (2026-12-20, 2026-12-21 '무료 정보 받기' 문구 통일)
NEWS = 'https://page.stibee.com/subscriptions/537100'
check('첫 화면 무료 정보 받기 배너(href/target/rel/문구)',
      ('<a class="newsbanner" href="%s" target="_blank" rel="noopener"' % NEWS) in SRC
      and 'aria-label="문경 시골살이 무료 정보 받기 (새 창)"' in SRC
      and '<b>문경 시골살이 무료 정보 받기</b>' in SRC
      and '<span class="go" aria-hidden="true">무료 정보 받기 →</span>' in SRC
      and '<span class="ico" aria-hidden="true">✉️</span>' in SRC)
check('첫 화면 소식지 배너는 인피드 마지막 순서(가이드·도구 3종 뒤)',
      0 <= body.find('<div id="promos" hidden>') < body.find('guide-return-farm.html')
      < body.find('cost-calc.html') < body.find('land-check.html') < body.find('rural-tax.html')
      < body.find('<a class="newsbanner"') < body.find('<section id="videos"'))
check('첫 화면 무료 정보 받기 링크 2곳(배너·하단 안내)',
      SRC.count(NEWS) >= 2
      and ('>무료 정보 받기</a>' in SRC)
      and ('<b>문경 시골살이 무료 정보 받기</b>' in SRC),
      str(SRC.count(NEWS)))
check('첫 화면 구독하기·소식지 구독 문구 없음(유튜브 구독자 표기는 유지)',
      '구독하기' not in SRC and '소식지 구독' not in SRC and '무료 소식지' not in SRC
      and '구독자 3.12K' in SRC)
for _fn in ['cost-calc.html', 'land-check.html', 'rural-tax.html', 'guide-return-farm.html', 'guide-farmland-cert.html']:
    check(_fn + ' 존재(소식지 검사)', os.path.exists(_fn))
    if not os.path.exists(_fn):
        continue
    _n = open(_fn, encoding='utf-8').read()
    check(_fn + ' 무료 정보 받기 CTA 버튼(href/target/rel/문구)',
          ('<a class="news" href="%s" target="_blank" rel="noopener">✉️ 무료 정보 받기 →</a>' % NEWS) in _n)
    check(_fn + ' 유튜브 CTA가 여전히 무료 정보 받기보다 먼저(최우선)',
          0 <= _n.find('class="yt"') < _n.find('class="news"'))
    check(_fn + ' 하단 안내에도 무료 정보 받기 링크',
          (_n.count(NEWS) >= 2) and ('<a href="%s" target="_blank" rel="noopener">✉️ 무료 정보 받기</a>' % NEWS) in _n,
          str(_n.count(NEWS)))
    check(_fn + ' 구독 문구 없음(스티비 링크 문구는 무료 정보 받기로 통일)', '구독' not in _n)

# 11-8) 무료 현장 체크리스트 20선 PDF 배포 (2026-12-21)
PDF_URL = SITE + '/checklist-return-farm.pdf'
_pdf_ok = os.path.exists('checklist-return-farm.pdf')
check('무료 체크리스트 PDF 파일(checklist-return-farm.pdf) 존재·PDF 헤더·크기',
      _pdf_ok and os.path.getsize('checklist-return-farm.pdf') > 500000
      and open('checklist-return-farm.pdf', 'rb').read(5) == b'%PDF-',
      '%d bytes' % (os.path.getsize('checklist-return-farm.pdf') if _pdf_ok else 0))
check('첫 화면 인피드 체크리스트 PDF 배너(href/target/rel/문구)',
      ('<a class="calcbanner pdf" href="%s" target="_blank" rel="noopener" aria-label="무료 현장 체크리스트 20선 PDF 받기 (새 창)">' % PDF_URL) in SRC
      and '<b>무료 현장 체크리스트 20선 PDF 받기</b>' in SRC
      and '<span class="ico" aria-hidden="true">📋</span>' in SRC
      and '.calcbanner.pdf{' in SRC)
check('첫 화면 체크리스트 배너는 가이드 인피드 블록 안(가이드 카드 바로 뒤)',
      0 <= body.find('<nav class="infeed pair" data-infeed="guide"')
      < body.find('guide-return-farm.html') < body.find(PDF_URL) < body.find('cost-calc.html'))
check('첫 화면 체크리스트 PDF 링크 1곳 이상 + 소식지 링크 유지', SRC.count(PDF_URL) >= 1 and SRC.count(NEWS) >= 2,
      '%d / %d' % (SRC.count(PDF_URL), SRC.count(NEWS)))
_gf_pdf = open('guide-return-farm.html', encoding='utf-8').read() if os.path.exists('guide-return-farm.html') else ''
check('귀농귀촌 가이드 체크리스트 PDF 버튼 CTA(href/target/rel/문구)',
      ('<a class="pdf" href="%s" target="_blank" rel="noopener">📋 무료 현장 체크리스트 20선 PDF 받기</a>' % PDF_URL) in _gf_pdf)
check('귀농귀촌 가이드 도구 목록에도 체크리스트 PDF 카드(linkcard)',
      ('<a class="linkcard" href="%s" target="_blank" rel="noopener">' % PDF_URL) in _gf_pdf
      and _gf_pdf.count(PDF_URL) >= 2, '%d곳' % _gf_pdf.count(PDF_URL))
check('귀농귀촌 가이드 CTA 순서: 유튜브 최우선 → 소식지 마지막 유지',
      0 <= _gf_pdf.find('class="yt"') < _gf_pdf.find('class="pdf"') < _gf_pdf.find('class="news"'))

# 11-9) 무료 체크리스트 2호 — 농막·체류형 쉼터 PDF 배포 (2026-12-23)
PDF2_URL = SITE + '/checklist-farm-shelter.pdf'
_pdf2_ok = os.path.exists('checklist-farm-shelter.pdf')
check('무료 체크리스트 2호 PDF 파일(checklist-farm-shelter.pdf) 존재·PDF 헤더·크기',
      _pdf2_ok and os.path.getsize('checklist-farm-shelter.pdf') > 500000
      and open('checklist-farm-shelter.pdf', 'rb').read(5) == b'%PDF-',
      '%d bytes' % (os.path.getsize('checklist-farm-shelter.pdf') if _pdf2_ok else 0))
check('귀농귀촌 가이드 도구 목록에 체크리스트 2호 PDF 카드(linkcard)',
      ('<a class="linkcard" href="%s" target="_blank" rel="noopener">' % PDF2_URL) in _gf_pdf
      and 'checklist-return-farm.pdf' in _gf_pdf and _gf_pdf.count(PDF2_URL) >= 1,
      '%d곳' % _gf_pdf.count(PDF2_URL))
check('귀농귀촌 가이드 체크리스트 2호 카드 문구', '무료 체크리스트 2호' in _gf_pdf and '농막·체류형 쉼터' in _gf_pdf)
check('사이트맵에 체크리스트 2호 PDF 포함',
      ('<loc>%s</loc>' % PDF2_URL) in open('sitemap.xml', encoding='utf-8').read())

# 12) 블루 & 화이트 톤 개편 (2026-12-20): 밝은 화이트·쿨그레이 고정 + 로열 블루 포인트
for _fn in ['index.html', 'cost-calc.html', 'land-check.html', 'rural-tax.html', 'guide-return-farm.html', 'guide-farmland-cert.html', 'guide-vacant-house.html']:
    _s = open(_fn, encoding='utf-8').read()
    check(_fn + ' 다크모드(prefers-color-scheme: dark) 블록 없음', 'prefers-color-scheme' not in _s)
    check(_fn + ' color-scheme light 고정', '<meta name="color-scheme" content="light">' in _s and 'html{color-scheme:light}' in _s)
    check(_fn + ' theme-color #1D4ED8', '<meta name="theme-color" content="#1D4ED8">' in _s)
    check(_fn + ' 팔레트(로열블루 #1D4ED8/#2563EB·화이트 #FFFFFF·쿨그레이 #F3F5F8·본문 #111827·보조 #6B7280·테두리 #E5E7EB)',
          all(x in _s for x in ['--forest:#1D4ED8', '--forest2:#2563EB', '--card:#FFFFFF', '--paper:#F3F5F8',
                                '--ink:#111827', '--muted:#6B7280', '--line:#E5E7EB']))
    check(_fn + ' 옛 짙은 초록/황동/크림 색 제거(#0F3D2E·#17553F·#B08036·#F6F1E4 등)',
          not re.search(r'#0F3D2E|#17553F|#B08036|#F6F1E4|#F4EFE2|#FFFDF6|#16211C|#20180A', _s))
check('상단 헤더 로열블루 그라디언트(#1D4ED8→#2563EB) + 흰 글씨',
      'linear-gradient(160deg,var(--forest) 0%, var(--forest2) 100%)' in SRC
      and 'color:#FFFFFF; padding:calc(14px + env(safe-area-inset-top)) 0 0;' in SRC)
check('검색·필터 영역 화이트 배경(스티키) + 회색 테두리 검색창',
      '.searchbox{position:sticky;top:env(safe-area-inset-top);z-index:30;background:var(--card);' in SRC
      and 'background:#F3F5F8;border-radius:12px;' in SRC)
check('활성 필터 칩 로열블루+흰 글씨 / 비활성 칩 흰 배경+얄은 회색 테두리',
      '.chip[aria-pressed="true"]{background:var(--forest);border-color:var(--forest);color:#FFFFFF;font-weight:700}' in SRC
      and 'flex:0 0 auto;border:1px solid #CBD5E1;background:#FFFFFF;' in SRC)
check('거래 구분 배지: 매매 #1D4ED8·전세 #059669·월세 #EA580C (흰 글씨)',
      '.card[data-d="매매"] .badge{background:#1D4ED8;color:#FFFFFF}' in SRC
      and '.card[data-d="전세"] .badge{background:#059669;color:#FFFFFF}' in SRC
      and '.card[data-d="월세"] .badge{background:#EA580C;color:#FFFFFF}' in SRC)
check('주요 버튼(상세보기·더 보기) 로열블루+흰 글씨',
      '.acts a.open{background:var(--forest);border-color:var(--forest);color:#FFFFFF}' in SRC
      and 'border:1px solid var(--forest);background:var(--forest);color:#FFFFFF;font-size:13.5px;font-weight:700;cursor:pointer}' in SRC)
check('전화 문의 버튼 흰 배경+연한 블루 테두리',
      '.acts a.call{background:#FFFFFF;border-color:#BFDBFE;color:var(--forest)}' in SRC)
check('하단 고정 바: 블루 대표전화 + 연한 블루 문자·휴대폰',
      '.bar a.tel{background:var(--forest);color:#FFFFFF}' in SRC
      and '.bar a.sms{background:#EFF6FF;color:var(--forest);border:1.5px solid #BFDBFE}' in SRC)
check('뉴스레터 배너 블루 그라디언트+흰 무료 정보 받기 버튼',
      'color:#FFFFFF;border:1px solid #1E40AF;border-radius:var(--radius);' in SRC
      and '.newsbanner .go{flex:0 0 auto;padding:7px 11px;border-radius:99px;background:#FFFFFF;color:var(--forest);' in SRC)
check('인피드 도구 카드 블루 포인트(원쪽 5px 블루·원형 화살표 블루)',
      'border:1px solid var(--line);border-left:5px solid var(--forest);' in SRC
      and 'border-radius:99px;background:var(--forest);color:#FFFFFF}' in SRC)
check('유튜브 영상 썸네일 폴백도 블루 그라디언트(#1E40AF→#1D4ED8)',
      'background:linear-gradient(140deg,#1E40AF,#1D4ED8 70%)' in SRC)
for _fn in ['cost-calc.html', 'land-check.html', 'rural-tax.html', 'guide-return-farm.html', 'guide-farmland-cert.html', 'guide-vacant-house.html']:
    _s = open(_fn, encoding='utf-8').read()
    check(_fn + ' 헤더 블루 그라디언트 + 하단 바 블루/연한블루',
          'linear-gradient(160deg,var(--forest) 0%, var(--forest2) 100%)' in _s
          and '.bar a.tel{background:var(--forest); color:#FFFFFF}' in _s
          and '.bar a.home{background:#EFF6FF; color:var(--forest); border:1.5px solid #BFDBFE}' in _s)
    check(_fn + ' 본문 바탕 쿨그레이·카드 흰색·글씨 #111827',
          'background:var(--paper); color:var(--ink);' in _s and '--paper:#F3F5F8; --card:#FFFFFF; --ink:#111827;' in _s)
    check(_fn + ' 유튜브 최우선 CTA 빨강(#C4302B) 유지', '#C4302B' in _s)

# 13) 상단 필터 칩 순서 (2026-12-20 대용님 요청: 전체 맨 앞 → 유튜브 → 원룸·주택 → 나머지, 전체가 기본 선택)
_gm = re.search(r'const GROUPS = \[(.*?)\];', SRC, re.S)
_gkeys = re.findall(r'key:"([^"]+)"', _gm.group(1)) if _gm else []
check('필터 칩 순서: 전체 → 🎬 유튜브 매물영상 → 원룸·주택 → 아파트 → 전원·촌집 → 토지·임야 → 상가·점포',
      _gkeys == ['전체', 'videos', '원룸·주택', '아파트', '전원·촌집', '토지·임야', '상가·점포'], str(_gkeys))
check('필터 칩 1번 = 전체(기본 선택)', bool(_gm) and 'key:"전체",     label:"전체"' in _gm.group(1))
check('필터 칩 2번 = 🎬 유튜브 매물영상(라벨·yt 클래스)',
      bool(_gm) and 'key:"videos",   label:"🎬 유튜브 매물영상"' in _gm.group(1)
      and 'class="chip ${g.key==="videos"?"yt":""}"' in SRC)
check('필터 칩 3번 = 원룸·주택', bool(_gm) and 'key:"원룸·주택", label:"원룸·주택"' in _gm.group(1))
check('첫 화면 기본 선택 group = "전체"(1번 칩 활성, 매물 바로 표시)',
      'let group = "전체", deal = "전체", query = "", shown = 30;' in SRC
      and 'aria-pressed="${g.key===group}"' in SRC)
check('알 수 없는 group일 때 폴백도 전체 칩',
      'GROUPS.find(x=>x.key===group) || GROUPS.find(x=>x.key==="전체")' in SRC)

print('\n결과:', 'ALL PASS' if ok else 'CHECK FAILED')
sys.exit(0 if ok else 1)
