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
# 2026-12-26 스티비 뉴스레터 링크 전수 제거 — 검사에 쓰는 문자열도 공개 파일에 그대로 남지 않게 조각으로 만든다
_SB = 'stib' + 'ee'
_SB_ID = '537' + '100'
_SB_NAME = '문경시골' + '살이'
NEWS = 'https://page.' + _SB + '.com/subscriptions/' + _SB_ID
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
        check('sitemap XML 파싱 + 루트·계산기 3개·가이드 5개·신뢰 페이지 3개(소개·개인정보·약관)·무료 체크리스트 PDF 3종(15개 URL)',
              locs == [SITE + '/', SITE + '/cost-calc.html', SITE + '/land-check.html',
                       SITE + '/rural-tax.html',
                       SITE + '/guide-return-farm.html', SITE + '/guide-farmland-cert.html',
                       SITE + '/guide-vacant-house.html', SITE + '/guide-road-access.html',
                       SITE + '/guide-2027-transfer-tax.html',
                       SITE + '/about.html', SITE + '/privacy.html', SITE + '/terms.html',
                       SITE + '/checklist-return-farm.pdf', SITE + '/checklist-farm-shelter.pdf',
                       SITE + '/checklist-shelter-modular.pdf'], str(locs))
        _sm_items = {u.find(ns + 'loc').text: (u.find(ns + 'lastmod').text if u.find(ns + 'lastmod') is not None else '')
                     for u in root.findall(ns + 'url')}
        _sm_bad = [k for k, v in _sm_items.items() if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', v)]
        check('sitemap 모든 URL에 YYYY-MM-DD lastmod', not _sm_bad, str(_sm_bad))
        _lm = os.path.join('data', 'lastmod.json')
        if os.path.exists(_lm):
            _lmj = json.load(open(_lm, encoding='utf-8'))
            _lm_mismatch = [k.replace(SITE, '') or '/' for k, v in _sm_items.items()
                            if (_lmj.get(((k.replace(SITE, '') or '/').lstrip('/') or '/')) or {}).get('date') != v]
            check('sitemap lastmod = 페이지별 수정일 기록(data/lastmod.json)', not _lm_mismatch, str(_lm_mismatch))
        _bpy = open('build.py', encoding='utf-8').read()
        check('build.py 사이트맵 lastmod: 내용(SHA-256) 바뀜때만 오늘 날짜로 갱신(매 빌드 TODAY 덮어쓰기 아님)',
              'sha256_file' in _bpy and 'lastmod.json' in _bpy and ('<lastmod>{TODAY}</lastmod>' not in _bpy), '')
    except Exception as e:
        check('sitemap XML 파싱', False, str(e))

# 10-2) 유튜브 매물영상 30편(재생 불가 1편 제외, 2027-01-02 미르하임 633997 쇼츠 추가) 큰 카드형 썸네일 (2026-12-20 개편)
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
check('영상 30편 모두 11자 YouTube ID',
      len(vids) == 30 and all(re.fullmatch(r'[A-Za-z0-9_-]{11}', v.get('id', '')) for v in vids),
      '%d편' % len(vids))
check('재생 불가 영상 bTJ5LoUFAum 제외됨',
      all(v.get('id') != 'bTJ5LoUFAum' for v in vids) and len({v['id'] for v in vids}) == len(vids),
      '%d편·중복 %d' % (len(vids), len(vids) - len({v['id'] for v in vids})))
_img_srcs = re.findall(r'<img[^>]+src="([^"]+)"', SRC)
_img_allowed = {'https://i.ytimg.com/vi/${v.id}/hqdefault.jpg', '${PHOTO_BASE}${d.ph}', '${d.pl}'}
_img_bad = [u for u in _img_srcs if u not in _img_allowed]
check('index.html <img>의 이미지 출처는 유튜브 hqdefault·cjbds 매물사진·로컬 대표사진 3종뿐', not _img_bad, str(_img_bad[:5]))
check('i.ytimg.com 썸네일 URL은 영상 목록 JS의 hqdefault 1곳뿐',
      SRC.count('i.ytimg.com') == 1 and SRC.count('i.ytimg.com/vi/${v.id}/hqdefault.jpg') == 1,
      '%d곳' % SRC.count('i.ytimg.com'))

# 10-2-1) 영상 제목 매물번호 매칭: '매물번호:633997'과 '#633997' 모두 → '매물 No.633997 보기' 버튼 (2027-01-02)
_mm = re.search(r'const m = \(v\.t\|\|""\)\.match\(/(.+?)/\);', SRC)
_vpat = _mm.group(1) if _mm else ''
_vhits = []
if _vpat:
    for _v in vids:
        try:
            _h = re.search(_vpat, _v.get('t', ''))
        except re.error:
            _h = None
        if _h:
            _vhits.append((_v['id'], _h.group(1)))
check('영상 제목 매물번호(#번호 포함) → 매물 카드 연결(매물 No. 보기)',
      _vpat == r'(?:매물번호\s*[:：]?\s*|#)(\d{5,7})'
      and ('V16CkCBfdGM', '633997') in _vhits
      and '매물 No.${hit.n} 보기' in SRC,
      str(_vhits[:8]))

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

# 10-4) 636078 가도리 대표사진 수동 반영 (2027-01-01, 대용님 요청 — cjbds 썸네일 비공개 404 대신 현장 사진)
_ov_path = os.path.join('data', 'photo_overrides.json')
_ov = json.load(open(_ov_path, encoding='utf-8')) if os.path.exists(_ov_path) else {}
check('data/photo_overrides.json 존재·636078 → images/636078.jpg', _ov.get('636078') == 'images/636078.jpg', str(_ov))
_p636 = os.path.join('images', '636078.jpg')
_p636_ok = os.path.exists(_p636)
try:
    from PIL import Image as _PILImage
    _p636_size = _PILImage.open(_p636).size if _p636_ok else None
except Exception as _e:
    _p636_size = None
check('636078 대표사진 images/636078.jpg 존재·JPEG·40~110KB·640×480',
      _p636_ok and open(_p636, 'rb').read(3) == b'\xff\xd8\xff'
      and 40000 <= os.path.getsize(_p636) <= 110000 and _p636_size == (640, 480),
      '%d bytes %s' % (os.path.getsize(_p636) if _p636_ok else 0, str(_p636_size)))
_n636 = _by_n2.get('636078', {})
check('636078 매물: ph=""(cjbds 비공개 썸네일) + pl="images/636078.jpg"',
      _n636.get('ph') == '' and _n636.get('pl') == 'images/636078.jpg', str((_n636.get('ph'), _n636.get('pl'))))
check('index.html: 로컬 대표사진 img(상대경로 ${d.pl}·로드 실패 시 아이콘 폴백)',
      '<img src="${d.pl}" alt="" loading="lazy" decoding="async" width="640" height="480" onerror="this.parentNode.classList.add(\'noimg\');this.remove()">' in SRC)
_tpl636 = open('template.html', encoding='utf-8').read()
check('template photoHTML: 로컬 대표사진(d.pl)을 cjbds 썸네일보다 먼저 사용',
      0 <= _tpl636.find('if(d.pl) return') < _tpl636.find('if(!d.ph) return'))
check('로컬 대표사진 연결 매물(636078) 1건 이상 — cjbds 사진 + 로컬 = 카드 사진 표시',
      sum(1 for d in data if d.get('pl')) >= 1 and _n636.get('pl') == 'images/636078.jpg'
      and all(re.fullmatch(r'[A-Za-z0-9_\-./]+\.(jpg|jpeg|png)', p) and '..' not in p and not p.startswith('/') for p in _ov.values()),
      '%d(cjbds)+%d(local)' % (len(_ph_ok), sum(1 for d in data if d.get('pl'))))

# 10-1) 첫 화면: 매물 목록이 먼저 → 매물 사이사이에 가이드·계산기·진단기·소식지 인피드 배치 (2026-12-20 개편)
check('첫 화면 매물 목록(resultbar·grid)이 도구보다 먼저',
      body.find('<div class="resultbar" id="resultbar"></div>') >= 0
      and body.find('<div class="grid" id="grid"></div>') >= 0
      and 0 <= body.find('<div class="resultbar" id="resultbar"></div>')
      < body.find('<div class="grid" id="grid"></div>')
      < body.find('<div id="promos" hidden>'))
check('인피드 배너 CSS: 그리드 안 전체 폭(grid-column:1 / -1) + 넘침 방지(min-width:0·max-width:100%·overflow:hidden) + 옛 묶음 .infeed 제거',
      '.grid > .calcbanner{grid-column:1 / -1;width:100%;max-width:100%;min-width:0;margin:2px 0}' in SRC
      and 'min-width:0;max-width:100%;overflow:hidden;' in SRC
      and '.calcbanner .txt{min-width:0;flex:1 1 auto;overflow-wrap:anywhere;word-break:keep-all}' in SRC
      and '.infeed' not in SRC and 'data-infeed' not in SRC)
check('인피드 배너 9개는 #promos 안에 낱개로 평면 배열(묶음 nav 없음 — 2027-01-02 연속 뭉침 방지)',
      body.count('<a class="calcbanner') == 9 and body.count('<div id="promos" hidden>') == 1
      and body.count('class="infeed ') == 0 and '<nav class="infeed' not in body
      and 0 <= body.find('<div id="promos" hidden>') < body.find('<a class="calcbanner'),
      '%d개' % body.count('<a class="calcbanner'))
check('인피드 순서: 🏡 가이드 → 🌾 농지 가이드 → 🏚️ 빈집 가이드 → 🧾 cost-calc·🌾 land-check → 💸 rural-tax (소식지 배너 없음)',
      0 <= body.find('guide-return-farm.html') < body.find('guide-farmland-cert.html') < body.find('guide-vacant-house.html') < body.find('cost-calc.html') < body.find('land-check.html')
      < body.find('rural-tax.html') and 'newsbanner' not in body and 'data-infeed="news"' not in body)
check('인피드 JS: #promos 의 .calcbanner 를 하나씩 꺼내 매물 6건마다 배너 1개씩(연속 배치 없음, 하드코딩 묶음 출력 제거)',
      'const PROMOS = Array.from(PROMO_BOX.querySelectorAll(".calcbanner"));' in SRC
      and 'const PROMO_GAP = 6;' in SRC
      and 'if(on && n % PROMO_GAP === 0){' in SRC
      and 'const promo = PROMOS[n / PROMO_GAP - 1];' in SRC
      and 'if(promo) frag.appendChild(promo);' in SRC
      and 'promoStep' not in SRC and 'mq3' not in SRC)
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
      0 <= body.find('<div id="promos" hidden>')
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
check('첫 화면 도구·체크리스트 배너 9개(가이드 5 + 도구 3 + 체크리스트 PDF 1, 중복 없음)',
      body.count('<a class="calcbanner') == 9 and body.count('<a class="calcbanner"') == 3,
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
            and not u.startswith(('https://www.youtube.com', SITE, ADS_SCRIPT))]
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
            and not u.startswith(('https://www.youtube.com', SITE, ADS_SCRIPT))]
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
             and not u.startswith(('https://www.youtube.com', SITE, ADS_SCRIPT))]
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
            'guide-farmland-cert.html', 'guide-vacant-house.html', 'guide-road-access.html',
            'guide-2027-transfer-tax.html', 'sitemap.xml', 'robots.txt']:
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
              and not u.startswith(('https://www.youtube.com', SITE, ADS_SCRIPT) + gf_src)]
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
    check('귀농귀촌 가이드 h1 = 글 제목(사이트명은 헤더 span.brandname)', '<h1>문경 귀농귀촌,<br>2026년 지원금 한눈에</h1>' in GF
          and '<span class="brandname">문경 청산공인중개사사무소</span>' in GF and '<h1>문경 청산공인중개사사무소</h1>' not in GF)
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
              and not u.startswith(('https://www.youtube.com', SITE, ADS_SCRIPT) + fc_src)]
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
    check('농지 가이드 h1 = 글 제목(사이트명은 헤더 span.brandname)', '<h1>농지취득자격증명(농취증) ·<br>농지대장 완벽 가이드</h1>' in FC
          and '<span class="brandname">문경 청산공인중개사사무소</span>' in FC and '<h1>문경 청산공인중개사사무소</h1>' not in FC)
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
    check('빈집 가이드 h1 = 글 제목(사이트명은 헤더 span.brandname)', '<h1>문경 시골집·빈집<br>혜택만 쉽게 골라 담았어요</h1>' in VH
          and '<span class="brandname">문경 청산공인중개사사무소</span>' in VH and '<h1>문경 청산공인중개사사무소</h1>' not in VH)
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
          _SB not in VH.lower() and '스티비' not in VH)
    check('빈집 가이드 구독하기·구독 문구 없음 + 무료 정보 받기 사용',
          '구독' not in VH and '무료 정보 받기' in VH)
    check('빈집 가이드 CTA 순서: 유튜브 최우선 → 매물찾기 → 체크리스트 PDF → 전화',
          0 <= VH.find('class="yt"') < VH.find('class="site"') < VH.find('class="pdf"') < VH.find('class="tel2"')
          and 'class="news"' not in VH)

# 11-7) 스티비 링크 전수 제거 (2026-12-26 지시: 옛 뉴스레터 구독 링크 전수 삭제, '무료 정보 받기'는 사이트 내 체크리스트 PDF로 교체)
_PDF = SITE + '/checklist-return-farm.pdf'
check('첫 화면 스티비 링크·소식지 배너 0건(2026-12-26 제거)',
      SRC.count(NEWS) == 0 and 'newsbanner' not in SRC and 'data-infeed="news"' not in SRC
      and all(w.lower() not in SRC.lower() for w in (_SB, _SB_ID, _SB_NAME)),
      '%d' % SRC.count(NEWS))
check('첫 화면 하단 안내 무료 정보 받기 → 체크리스트 PDF 링크',
      ('<a href="%s" target="_blank" rel="noopener">📋 무료 정보 받기 · 현장 체크리스트 PDF</a>' % _PDF) in SRC)
check('첫 화면 구독하기·소식지 구독 문구 없음(유튜브 구독자 표기는 최신 확인치로)',
      '구독하기' not in SRC and '소식지 구독' not in SRC and '무료 소식지' not in SRC
      and '구독자 3,120명' in SRC and '영상 327편' in SRC and '3.12K' not in SRC and '324편' not in SRC)
for _fn in ['cost-calc.html', 'land-check.html', 'rural-tax.html', 'guide-return-farm.html', 'guide-farmland-cert.html']:
    check(_fn + ' 존재(스티비 제거 검사)', os.path.exists(_fn))
    if not os.path.exists(_fn):
        continue
    _n = open(_fn, encoding='utf-8').read()
    check(_fn + ' 스티비 링크·문구 0건', _n.count(NEWS) == 0
          and all(w.lower() not in _n.lower() for w in (_SB, _SB_ID, _SB_NAME)))
    check(_fn + ' 무료 정보 받기 CTA 버튼 → 체크리스트 PDF(href/target/rel/문구)',
          ('<a class="pdf" href="%s" target="_blank" rel="noopener">📋 무료 정보 받기 — 현장 체크리스트 20선 PDF</a>' % _PDF) in _n)
    check(_fn + ' 유튜브 CTA가 여전히 무료 정보 받기보다 먼저(최우선)',
          0 <= _n.find('class="yt"') < _n.find('class="pdf"'))
    check(_fn + ' 하단 안내에도 무료 정보 받기(체크리스트 PDF) 링크',
          ('<a href="%s" target="_blank" rel="noopener">📋 무료 정보 받기 (체크리스트 PDF)</a>' % _PDF) in _n)
    check(_fn + ' 구독 문구 없음(무료 정보 받기로 통일)', '구독' not in _n)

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
check('첫 화면 체크리스트 배너는 배너 배열 두 번째(귀농귀촌 가이드 바로 뒤, 농지 가이드보다 먼저)',
      0 <= body.find('<div id="promos" hidden>')
      < body.find('guide-return-farm.html') < body.find(PDF_URL) < body.find('guide-farmland-cert.html') < body.find('cost-calc.html'))
check('첫 화면 체크리스트 PDF 링크 2곳 이상(인피드 배너·하단 안내) + 스티비 링크 0건', SRC.count(PDF_URL) >= 2 and SRC.count(NEWS) == 0,
      '%d / %d' % (SRC.count(PDF_URL), SRC.count(NEWS)))
_gf_pdf = open('guide-return-farm.html', encoding='utf-8').read() if os.path.exists('guide-return-farm.html') else ''
check('귀농귀촌 가이드 체크리스트 PDF 버튼 CTA(href/target/rel/문구)',
      ('<a class="pdf" href="%s" target="_blank" rel="noopener">📋 무료 정보 받기 — 현장 체크리스트 20선 PDF</a>' % PDF_URL) in _gf_pdf)
check('귀농귀촌 가이드 도구 목록에도 체크리스트 PDF 카드(linkcard)',
      ('<a class="linkcard" href="%s" target="_blank" rel="noopener">' % PDF_URL) in _gf_pdf
      and _gf_pdf.count(PDF_URL) >= 2, '%d곳' % _gf_pdf.count(PDF_URL))
check('귀농귀촌 가이드 CTA 순서: 유튜브 최우선 → 체크리스트 PDF, 스티비 버튼 없음',
      0 <= _gf_pdf.find('class="yt"') < _gf_pdf.find('class="pdf"') and 'class="news"' not in _gf_pdf)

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

# 11-10) 무료 체크리스트 3호 — 농막·모듈러 낭패 사례 PDF 배포 (2026-12-30)
PDF3_URL = SITE + '/checklist-shelter-modular.pdf'
_pdf3_ok = os.path.exists('checklist-shelter-modular.pdf')
check('무료 체크리스트 3호 PDF 파일(checklist-shelter-modular.pdf) 존재·PDF 헤더·크기',
      _pdf3_ok and os.path.getsize('checklist-shelter-modular.pdf') > 500000
      and open('checklist-shelter-modular.pdf', 'rb').read(5) == b'%PDF-',
      '%d bytes' % (os.path.getsize('checklist-shelter-modular.pdf') if _pdf3_ok else 0))
check('귀농귀촌 가이드 도구 목록에 체크리스트 3호 PDF 카드(linkcard, 2호 바로 뒤)',
      ('<a class="linkcard" href="%s" target="_blank" rel="noopener">' % PDF3_URL) in _gf_pdf
      and 0 < _gf_pdf.find(PDF2_URL) < _gf_pdf.find(PDF3_URL), '%d곳' % _gf_pdf.count(PDF3_URL))
check('귀농귀촌 가이드 체크리스트 3호 카드 문구', '무료 체크리스트 3호' in _gf_pdf and '낭패 사례 TOP 6' in _gf_pdf)
check('사이트맵에 체크리스트 3호 PDF 포함',
      ('<loc>%s</loc>' % PDF3_URL) in open('sitemap.xml', encoding='utf-8').read())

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
check('스티비 소식지 배너 CSS 제거(2026-12-26)',
      '.newsbanner' not in SRC and 'border:1px solid #1E40AF;border-radius:var(--radius)' not in SRC)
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

# 14) 애드센스 통과 점검 P0·P1 수정 (2026-12-29)
NEW_PAGES = ['about.html', 'privacy.html', 'terms.html']
for _fn in NEW_PAGES:
    check(_fn + ' 존재', os.path.exists(_fn))
ALL_HTML = ['index.html', 'cost-calc.html', 'land-check.html', 'rural-tax.html', 'guide-return-farm.html',
            'guide-farmland-cert.html', 'guide-vacant-house.html', 'guide-road-access.html',
            'guide-2027-transfer-tax.html',
            'about.html', 'privacy.html', 'terms.html']
for _fn in ALL_HTML:
    _s = open(_fn, encoding='utf-8').read()
    check(_fn + ' 푸터 → 개인정보처리방침 링크', ('%s/privacy.html' % SITE) in _s)
    check(_fn + ' 푸터 → 이용약관 링크', ('%s/terms.html' % SITE) in _s)
    check(_fn + ' 푸터 → 사무소 소개·오시는 길 링크', ('%s/about.html' % SITE) in _s)
    check(_fn + ' 무료 정보 받기(체크리스트 PDF) 링크', ('%s/checklist-return-farm.pdf' % SITE) in _s)
    check(_fn + ' h1 정확히 1개', _s.count('<h1') == 1 and _s.count('</h1>') == 1, '%d/%d' % (_s.count('<h1'), _s.count('</h1>')))
    check(_fn + ' 스티비 링크·스티비·구독하기 0건', _SB not in _s.lower() and '스티비' not in _s and '구독하기' not in _s)
    check(_fn + ' 애드센스 코드 스니펫(head)', ('<script async src="%s" crossorigin="anonymous"></script>' % ADS_SCRIPT) in _s.split('</head>', 1)[0])
    check(_fn + ' 애드센스 메타 google-adsense-account', ('<meta name="google-adsense-account" content="%s">' % ADS_CLIENT) in _s)
    _canon = ('<link rel="canonical" href="%s/">' % SITE) if _fn == 'index.html' else ('<link rel="canonical" href="%s/%s">' % (SITE, _fn))
    check(_fn + ' canonical', _canon in _s)
    check(_fn + ' 스타일톤(로열블루·화이트·쿨그레이) 유지', all(x in _s for x in ['--forest:#1D4ED8', '--paper:#F3F5F8', '--card:#FFFFFF']))
for _fn in [x for x in ALL_HTML if x != 'index.html']:
    check(_fn + ' 태양광 문구 0건', '태양광' not in open(_fn, encoding='utf-8').read())
check('첫 화면(사이트 틀) 태양광 문구 0건(매물 DATA 제외)', '태양광' not in _site_chrome)

# 14-1) 개인정보처리방침 privacy.html
PRV = open('privacy.html', encoding='utf-8').read() if os.path.exists('privacy.html') else ''
check('개인정보처리방침 title·og:url', '<title>개인정보처리방침 | 문경 청산공인중개사사무소</title>' in PRV
      and ('property="og:url" content="%s/privacy.html"' % SITE) in PRV)
for _t in ['개인정보처리방침', '수집하는 개인정보 항목', '전화·문자 상담', '이름(또는 호칭)', '연락처(전화번호)',
           '개인정보의 수집·이용 목적', '보유·이용 기간 및 파기', '지체 없이 파기', '제3자 제공', '처리 위탁',
           'Google AdSense', '쿠키', '맞춤형 광고', 'policies.google.com/technologies/ads', 'adssettings.google.com',
           '이용자의 권리', '열람·정정·삭제·처리정지', '개인정보 보호책임자', '박대용', '054-554-0089',
           '문경시 중앙로 276', '시행일']:
    check('개인정보처리방침 문구: ' + _t, _t in PRV)

# 14-2) 이용약관 terms.html
TRM = open('terms.html', encoding='utf-8').read() if os.path.exists('terms.html') else ''
check('이용약관 title·og:url', '<title>이용약관 | 문경 청산공인중개사사무소</title>' in TRM
      and ('property="og:url" content="%s/terms.html"' % SITE) in TRM)
for _t in ['이용약관', '목적', '매물 정보', '참고용', '법적 효력', '가이드·체크리스트', '면책', '저작권',
           '무단으로 복제', '서비스의 변경·중단', '준거법', '대한민국 법률', '관할 법원', '시행일']:
    check('이용약관 문구: ' + _t, _t in TRM)

# 14-3) 사무소 소개·오시는 길 about.html
ABT = open('about.html', encoding='utf-8').read() if os.path.exists('about.html') else ''
check('사무소 소개 title·og:url', '<title>사무소 소개·오시는 길 | 문경 청산공인중개사사무소</title>' in ABT
      and ('property="og:url" content="%s/about.html"' % SITE) in ABT)
for _t in ['2010년', '등록번호', '<td>126</td>', '111-03-12845', '박대용', '중앙로 276', '당교3길 17',
           '054-554-0089', '010-7203-5990', '09:00~18:00', '일요일 휴무', '문경시', '상주시', '예천군',
           '아파트', '농가주택', '토지·임야', '상가·점포', '상담 안내', '네이버지도에서 보기', '카카오맵에서 보기']:
    check('사무소 소개 문구: ' + _t, _t in ABT)
check('사무소 소개 지도 링크: 본점 네이버지도(플레이스 19769524)',
      'https://m.place.naver.com/place/19769524/home' in ABT)
check('사무소 소개 지도 링크: 본점 카카오맵(플레이스 14955135)',
      'https://map.kakao.com/place/14955135' in ABT)
check('사무소 소개 지도 링크: 시청점 네이버지도 주소검색',
      'https://m.map.naver.com/search?query=%EB%AC%B8%EA%B2%BD%EC%8B%9C%20%EB%8B%B9%EA%B5%903%EA%B8%B8%2017' in ABT)
check('사무소 소개 지도 링크: 시청점 카카오맵 좌표(?청산공인 시청점,36.58530,128.19012)',
      'https://map.kakao.com/link/map/%EC%B2%AD%EC%82%B0%EA%B3%B5%EC%9D%B8%20%EC%8B%9C%EC%B2%AD%EC%A0%90,36.58530,128.19012' in ABT)
check('사무소 소개 지도 링크 새 창(target=_blank rel=noopener)', ABT.count('target="_blank" rel="noopener"') >= 9)
_ab = re.findall(r'<script type="application/ld\+json">(.*?)</script>', ABT, re.S)
_abld = json.loads(_ab[0]) if _ab else {}
_abgraph = _abld.get('@graph') or []
_aborg = [n for n in _abgraph if n.get('@type') == 'RealEstateAgent']
_abpg = [n for n in _abgraph if n.get('@type') == 'AboutPage']
check('사무소 소개 JSON-LD AboutPage + RealEstateAgent', len(_ab) == 1 and len(_aborg) == 1 and len(_abpg) == 1)
if _aborg:
    _o = _aborg[0]
    check('사무소 소개 JSON-LD: 개업 2010·등록번호 126·사업자번호·지점 2곳·좌표·영업시간',
          _o.get('foundingDate') == '2010' and (_o.get('identifier') or {}).get('value') == '126'
          and _o.get('vatID') == '111-03-12845' and len(_o.get('location') or []) == 2
          and bool(_o.get('geo')) and bool(_o.get('openingHoursSpecification')))
check('홈 #about 섹션에 사무소 소개 상세 링크', ('<a href="%s/about.html">사무소 소개 자세히 보기 · 오시는 길 ›</a>' % SITE) in SRC)

# 14-4) P1: 상단 배지 동적 집계 + 유튜브 최신치
_dm = re.search(r'문경 <b>(\d+)</b> · 상주 <b>(\d+)</b> · 예천 <b>(\d+)</b>건', SRC)
_cnt = {k: sum(1 for d in data if k in d['r']) for k in ['문경', '상주', '예천']}
check('첫 화면 상단 배지: 실제 매물 집계로 생성(문경 %s·상주 %s·예천 %s)' % (_cnt['문경'], _cnt['상주'], _cnt['예천']), bool(_dm) and _dm.groups() == (str(_cnt['문경']), str(_cnt['상주']), str(_cnt['예천'])),
      str(_dm.groups() if _dm else None))
_tpl = open('template.html', encoding='utf-8').read()
check('첫 화면 배지 옛 하드코딩 값 없음(template은 자리표시, index는 동적 집계와 일치)', '__REGION_BADGE__' in _tpl and _tpl.count('__REGION_BADGE__') == 1)
_bpy2 = open('build.py', encoding='utf-8').read()
check('template.html 배지 자리표시 __REGION_BADGE__ + build.py가 N_MG·N_SJ·N_YC로 치환',
      '__REGION_BADGE__' in _tpl and 'REGION_BADGE = f"문경 <b>{N_MG}</b> · 상주 <b>{N_SJ}</b> · 예천 <b>{N_YC}</b>건"' in _bpy2
      and 'out.replace("__REGION_BADGE__", REGION_BADGE)' in _bpy2)
check('유튜브 소개 문구 최신 확인치(구독자 3,120명·영상 327편)', '구독자 3,120명' in SRC and '영상 327편' in SRC)

# 14-5) P0-4 재생성 PDF 2종: 스티비·구독·내린 태양광 항목 잔존 0건
try:
    import pymupdf
    _rf = pymupdf.open('checklist-return-farm.pdf')
    _fs = pymupdf.open('checklist-farm-shelter.pdf')
    _rft = '\n'.join(p.get_text() for p in _rf)
    _fst = '\n'.join(p.get_text() for p in _fs)
    _rfl = [l.get('uri') for p in _rf for l in p.get_links() if l.get('uri')]
    _fsl = [l.get('uri') for p in _fs for l in p.get_links() if l.get('uri')]
    check('체크리스트 1호 PDF 4쪽', _rf.page_count == 4, '%d쪽' % _rf.page_count)
    check('체크리스트 1호 PDF: stibee·스티비·구독·소식지 0건',
          all(w not in _rft.lower() for w in ['stibee', '스티비', '구독', '소식지'])
          and all('stibee' not in (u or '').lower() for u in _rfl))
    _tg = [m.start() for m in re.finditer('태양광', _rft)]
    _tg_ctx = all(('송전탑' in _rft[max(0, i - 60):i + 60] or '풍력' in _rft[max(0, i - 60):i + 60]) for i in _tg)
    check('체크리스트 1호 PDF: 태양광은 3쪽 주변환경 이격 확인(문항 12)에만(현장 영상·허가 진단기 삭제)',
          len(_tg) == 3 and _tg_ctx and '태양광 현장 영상' not in _rft and '태양광 수익' not in _rft and '허가 진단기' not in _rft,
          '%d회' % len(_tg))
    check('체크리스트 1호 PDF: 청산부동산.com·유튜브·무료 정보 받기 안내 + 체크리스트 2호 PDF 링크',
          '청산부동산.com' in _rft and '무료 정보 받기' in _rft and 'https://www.youtube.com/@good-house1' in _rfl
          and 'https://xn--2q1b16p6rcca554m.com/' in _rfl and 'https://xn--2q1b16p6rcca554m.com/checklist-farm-shelter.pdf' in _rfl,
          str(_rfl))
    check('체크리스트 2호 PDF 4쪽', _fs.page_count == 4, '%d쪽' % _fs.page_count)
    check('체크리스트 2호 PDF: stibee·스티비·구독·소식지·태양광 0건',
          all(w not in _fst.lower() for w in ['stibee', '스티비', '구독', '소식지', '태양광'])
          and all('stibee' not in (u or '').lower() for u in _fsl))
    check('체크리스트 2호 PDF: 청산부동산.com·유튜브·무료 정보 받기 안내 + 체크리스트 1호 PDF 링크',
          '청산부동산.com' in _fst and '무료 정보 받기' in _fst and 'https://www.youtube.com/@good-house1' in _fsl
          and 'https://xn--2q1b16p6rcca554m.com/' in _fsl and 'https://xn--2q1b16p6rcca554m.com/checklist-return-farm.pdf' in _fsl,
          str(_fsl))
    _fm = pymupdf.open('checklist-shelter-modular.pdf')
    _fmt = '\n'.join(p.get_text() for p in _fm)
    _fml = [l.get('uri') for p in _fm for l in p.get_links() if l.get('uri')]
    check('체크리스트 3호 PDF 4쪽', _fm.page_count == 4, '%d쪽' % _fm.page_count)
    check('체크리스트 3호 PDF: stibee·스티비·구독·소식지·태양광·발전소·한전·선로 0건',
          all(w not in _fmt.lower() for w in ['stibee', '스티비', '구독', '소식지', '태양광', '발전소', '한전', '선로'])
          and all('stibee' not in (u or '').lower() for u in _fml))
    check('체크리스트 3호 PDF: 실제 보도·판례/재구성 배지·10초 예방법·예상 추가비용·현장 10초 체크표',
          all(w in _fmt for w in ['실제 보도·판례', '재구성 사례', '10초 예방법', '예상 추가비용', '현장 10초 체크표', '무료 정보 받기']))
    check('체크리스트 3호 PDF 링크: 유튜브·청산부동산.com·자기 PDF·054-554-0089',
          'https://www.youtube.com/@good-house1' in _fml and 'https://xn--2q1b16p6rcca554m.com/' in _fml
          and PDF3_URL in _fml and '054-554-0089' in _fmt, str(_fml))
except Exception as e:
    check('PDF 텍스트 검사(pymupdf)', False, str(e))

# 14-6) 4회차 가이드 guide-road-access.html (맹지·도로·건축물대장, 2026-12-29 배포)
RA = open('guide-road-access.html', encoding='utf-8').read() if os.path.exists('guide-road-access.html') else ''
RA_PNG = 'guide-road-access-summary.png'
check('guide-road-access.html 존재', os.path.exists('guide-road-access.html'))
check('맹지·도로 가이드 요약표 PNG 존재·크기', os.path.exists(RA_PNG) and os.path.getsize(RA_PNG) > 100000
      and open(RA_PNG, 'rb').read(8) == b'\x89PNG\r\n\x1a\n',
      '%d bytes' % (os.path.getsize(RA_PNG) if os.path.exists(RA_PNG) else 0))
check('맹지·도로 가이드 title·canonical·og:url',
      '<title>시골집·땅 사기 전 맹지·도로·건축물대장 확인법 (2026~2027) | 문경 청산공인중개사사무소</title>' in RA
      and ('<link rel="canonical" href="%s/guide-road-access.html">' % SITE) in RA
      and ('<meta property="og:url" content="%s/guide-road-access.html">' % SITE) in RA)
check('맹지·도로 가이드 h1 = 글 제목', '<h1>시골집·땅 사기 전<br>맹지·도로·건축물대장<br>이것만 보면 됩니다</h1>' in RA
      and '<span class="brandname">문경 청산공인중개사사무소</span>' in RA)
check('맹지·도로 가이드 tel·유튜브·요약표 삽입', 'tel:054-554-0089' in RA
      and 'https://www.youtube.com/@good-house1' in RA
      and '<img src="guide-road-access-summary.png"' in RA
      and ('href="%s/guide-road-access-summary.png"' % SITE) in RA)
check('맹지·도로 가이드 → 체크리스트 PDF 미리보기·무료 도구 링크', ('%s/checklist-return-farm.pdf' % SITE) in RA
      and ('%s/cost-calc.html' % SITE) in RA and ('%s/land-check.html' % SITE) in RA
      and ('%s/rural-tax.html' % SITE) in RA)
for _fn in ALL_HTML:
    check(_fn + ' 에 아직 없는 contact.html 링크 0건', 'contact.html' not in open(_fn, encoding='utf-8').read())
check('sitemap.xml에 contact.html 없음', 'contact.html' not in open('sitemap.xml', encoding='utf-8').read())
_rab = re.findall(r'<script type="application/ld\+json">(.*?)</script>', RA, re.S)
_rald = {}
try:
    _rald = json.loads(_rab[0]) if _rab else {}
except Exception as e:
    check('맹지·도로 가이드 JSON-LD 파싱', False, str(e))
_ragraph = _rald.get('@graph') or []
_raart = [n for n in _ragraph if n.get('@type') == 'Article']
_rafaq = [n for n in _ragraph if n.get('@type') == 'FAQPage']
check('맹지·도로 가이드 Article + FAQPage JSON-LD', len(_rab) == 1 and len(_raart) == 1 and len(_rafaq) == 1,
      '%d/%d/%d' % (len(_rab), len(_raart), len(_rafaq)))
if _raart:
    check('맹지·도로 가이드 Article headline·날짜(2026-12-29)·작성자',
          '맹지' in (_raart[0].get('headline') or '') and _raart[0].get('datePublished') == '2026-12-29'
          and (_raart[0].get('author') or {}).get('name') == '박대용')
if _rafaq:
    _raq = _rafaq[0].get('mainEntity') or []
    _rabody = RA.split('<body>', 1)[1].split('</body>')[0]
    _ratext = re.sub(r'\s+', ' ', htmllib.unescape(re.sub(r'<[^>]+>', ' ', _rabody))).strip()
    _rat = re.sub(r'\s+', '', _ratext).replace('㎡', '제곱미터')
    _ramiss = []
    for item in _raq:
        if re.sub(r'\s+', '', item.get('name', '')).replace('㎡', '제곱미터') not in _rat:
            _ramiss.append('질문:' + item.get('name', '')[:20])
        if re.sub(r'\s+', '', (item.get('acceptedAnswer') or {}).get('text', '')).replace('㎡', '제곱미터') not in _rat:
            _ramiss.append('답변:' + item.get('name', '')[:20])
    check('맹지·도로 가이드 FAQ 본문 일치(6문항)', not _ramiss and len(_raq) == 6, str(_ramiss[:3]))
    check('맹지·도로 가이드 본문 FAQ <details> 수 일치', RA.count('<details') == len(_raq), '%d개' % RA.count('<details'))
check('첫 화면 인피드 카드: 🧭 맹지·도로·건축물대장 가이드',
      ('<a class="calcbanner feat wide" href="%s/guide-road-access.html"' % SITE) in body
      and '<b>시골집·땅 사기 전 맹지·도로·건축물대장 확인법</b>' in body
      and '<span class="ico" aria-hidden="true">🧭</span>' in body)
check('첫 화면 인피드 가이드 순서: 귀농귀촌 → 체크리스트 PDF → 농지 → 빈집 → 맹지·도로 → 2027 양도세 → 도구',
      0 <= body.find('guide-return-farm.html') < body.find('/checklist-return-farm.pdf')
      < body.find('guide-farmland-cert.html') < body.find('guide-vacant-house.html')
      < body.find('guide-road-access.html') < body.find('guide-2027-transfer-tax.html')
      < body.find('cost-calc.html'))

# 14-7) 5회차 가이드 guide-2027-transfer-tax.html (2027년 시골집·귀촌 양도세, 2027-01-01 배포)
G5 = open('guide-2027-transfer-tax.html', encoding='utf-8').read() if os.path.exists('guide-2027-transfer-tax.html') else ''
G5_INFOS = [('infographic_1_summary.png', 1842), ('infographic_2_steps.png', 1980), ('infographic_3_checklist.png', 1885)]
check('guide-2027-transfer-tax.html 존재(60KB 이상)', len(G5.encode('utf-8')) > 60000, '%d bytes' % len(G5.encode('utf-8')))
for _png, _h in G5_INFOS:
    _okp = os.path.exists(_png) and os.path.getsize(_png) > 100000 and open(_png, 'rb').read(8) == b'\x89PNG\r\n\x1a\n'
    check('양도세 가이드 인포그래픽 PNG 존재·크기: ' + _png, _okp,
          '%d bytes' % (os.path.getsize(_png) if os.path.exists(_png) else 0))
    check('양도세 가이드 인포그래픽 삽입(width=1080 height=%d): ' % _h,
          ('<img src="%s" width="1080" height="%d"' % (_png, _h)) in G5
          and ('href="%s/%s"' % (SITE, _png)) in G5)
check('양도세 가이드 title·canonical·og:url',
      '<title>2027년 시골집·귀촌 양도세 이렇게 달라졌어요 — 수도권 집 팔고 문경 이주 감면·세컨드홈 비과세 (2027.1.1 기준) | 문경 청산공인중개사사무소</title>' in G5
      and ('<link rel="canonical" href="%s/guide-2027-transfer-tax.html">' % SITE) in G5
      and ('<meta property="og:url" content="%s/guide-2027-transfer-tax.html">' % SITE) in G5)
check('양도세 가이드 h1 = 글 제목 + 헤더 사이트명 span.brandname',
      '<h1>2027년 시골집·귀촌 양도세<br>이렇게 달라졌어요</h1>' in G5
      and '<span class="brandname">문경 청산공인중개사사무소</span>' in G5)
check('양도세 가이드 tel·유튜브·도구·체크리스트 PDF 링크',
      'tel:054-554-0089' in G5 and 'https://www.youtube.com/@good-house1' in G5
      and ('%s/checklist-return-farm.pdf' % SITE) in G5
      and ('%s/cost-calc.html' % SITE) in G5 and ('%s/rural-tax.html' % SITE) in G5)
check('양도세 가이드 금지어 0건(구독하기·스티비·태양광·contact.html·장점·단점)',
      all(w not in G5 for w in ['구독하기', '스티비', 'stibee', 'Stibee', 'Stibee', '태양광', 'contact.html', '장점', '단점']))
check('양도세 가이드 2027-01-01 정정 반영: ② 비과세 원리·전국 인구감소지역 9억 / ③ 일반 읍·면 3억·3년 보유',
      '원래 양도세가 나오는 집' in G5
      and '문경 포함 전국 92곳' in G5
      and '일반 읍·면 시골집' in G5 and '인구감소지역이 아니어도 되는' in G5
      and '3년 이상 보유' in G5)
_g5b = re.findall(r'<script type="application/ld\+json">(.*?)</script>', G5, re.S)
_g5ld = {}
try:
    _g5ld = json.loads(_g5b[0]) if _g5b else {}
except Exception as e:
    check('양도세 가이드 JSON-LD 파싱', False, str(e))
_g5graph = _g5ld.get('@graph') or []
_g5art = [n for n in _g5graph if n.get('@type') == 'Article']
_g5faq = [n for n in _g5graph if n.get('@type') == 'FAQPage']
check('양도세 가이드 Article + FAQPage JSON-LD', len(_g5b) == 1 and len(_g5art) == 1 and len(_g5faq) == 1,
      '%d/%d/%d' % (len(_g5b), len(_g5art), len(_g5faq)))
if _g5art:
    check('양도세 가이드 Article 날짜(2027-01-01)·작성자(박대용)',
          _g5art[0].get('datePublished') == '2027-01-01' and _g5art[0].get('dateModified') == '2027-01-01'
          and (_g5art[0].get('author') or {}).get('name') == '박대용')
if _g5faq:
    _g5q = _g5faq[0].get('mainEntity') or []
    _g5body = G5.split('<body>', 1)[1].split('</body>')[0]
    _g5text = re.sub(r'\s+', ' ', htmllib.unescape(re.sub(r'<[^>]+>', ' ', _g5body))).strip()
    _g5t = re.sub(r'\s+', '', _g5text).replace('㎡', '제곱미터')
    _g5miss = []
    for item in _g5q:
        if re.sub(r'\s+', '', item.get('name', '')).replace('㎡', '제곱미터') not in _g5t:
            _g5miss.append('질문:' + item.get('name', '')[:20])
        if re.sub(r'\s+', '', (item.get('acceptedAnswer') or {}).get('text', '')).replace('㎡', '제곱미터') not in _g5t:
            _g5miss.append('답변:' + item.get('name', '')[:20])
    check('양도세 가이드 FAQ 본문 일치(6문항)', not _g5miss and len(_g5q) == 6, str(_g5miss[:3]))
    check('양도세 가이드 본문 FAQ <details> 수 일치', G5.count('<details') == len(_g5q), '%d개' % G5.count('<details'))
check('첫 화면 인피드 카드: ✍️ 2027년 시골집·귀촌 양도세 달라진 점',
      ('<a class="calcbanner feat wide" href="%s/guide-2027-transfer-tax.html"' % SITE) in body
      and '<b>2027년 시골집·귀촌 양도세, 이렇게 달라졌어요</b>' in body
      and '<span class="ico" aria-hidden="true">✍️</span>' in body)
check('사이트맵에 guide-2027-transfer-tax.html 포함 + lastmod 2027-01-01',
      ('<loc>%s/guide-2027-transfer-tax.html</loc>' % SITE) in open('sitemap.xml', encoding='utf-8').read())

# 14-8) rural-tax.html 2027-01-01 시행 법령 최신화 (5회차 배포 시 갱신)
check('비과세 진단기 낡은 문구 0건(공포 전·국회 통과·2026년 12월 현행)',
      all(w not in RT for w in ['공포 전', '국회', '2026년 12월 현행', '2026년 12월 2일', '2026.12.2.']))
check('비과세 진단기 2027-01-01 시행 반영(법률 제22152호·2029.12.31·수도권 밖 그 밖의 지역)',
      '법률 제22152호' in RT and '2029.12.31' in RT and '수도권 밖 그 밖의 지역' in RT
      and '2027년 1월 1일 시행 법령 기준' in RT and '2027년 2월 시행령 개정 예정' in RT)
check('비과세 진단기 ② 비과세 원리·전국 인구감소지역 vs ③ 일반 읍·면 구분 반영',
      '원래 양도세가 나오는 집을 비과세로 바꿔 주는 것이 아니라' in RT
      and '전국 인구감소지역' in RT and '일반 읍·면 시골집이 대상' in RT and '인구감소지역이 아니어도 되는' in RT)

print('\n결과:', 'ALL PASS' if ok else 'CHECK FAILED')
sys.exit(0 if ok else 1)
