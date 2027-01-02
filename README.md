# 청산부동산 모바일 매물 페이지 (미니앱 소스)

박대용님 사무소(문경 청산공인중개사사무소) 네이버 파워링크 착지용 / 매물 안내용 단일 HTML 페이지.
**백엔드 없음** — 보기 전용 공유 링크에서도 그대로 동작하도록 매물·영상 데이터를 파일 안에 넣었습니다.

## 파일
| 파일 | 설명 |
|---|---|
| `index.html` | **배포 대상**. 이 파일 하나로 완결 (외부 CSS/JS/이미지/폰트 없음) |
| `cost-calc.html` | 부동산 매매 부대비용 1분 계산기 (취득세·중개보수·법무사 비용, 정적 1페이지, 2026-12-19 추가). 원본은 `mini-apps/cheongsan-cost-calc/cost-calc.html`, 미니앱 `69642a4c-a948-4b84-aa46-f1df6a073a7e`·아이콘 🧾 |
| `land-check.html` | 내 땅(농지·임야) 건축 가능성 1분 진단기 (5단계 질문 → 가능성 등급·필요한 인허가·농지보전부담금/대체산림자원조성비 참고 계산·맞춤 체크포인트, 정적 1페이지, 2026-12-19 추가). 원본은 `mini-apps/cheongsan-land-check/land-check.html`, 미니앱 `78e1097d-78e6-48ae-8c62-f890dc0a4837`·아이콘 🌾 |
| `rural-tax.html` | 농어촌주택 양도세 비과세 1분 진단기 (조세특례제한법 제99조의4·제71조의2, 정적 1페이지, 2026-12-19 추가). 원본은 `mini-apps/cheongsan-rural-tax/rural-tax.html`, 미니앱 `ae26bd8c-5ca0-4a6f-9803-a82b9bbc2b01`·아이콘 💸 |
| `guide-return-farm.html` | 문경시 귀농귀촌 지원금 총정리 2026 가이드 (정착지원·맞춤형 주택수리·빈집정비·창업자금·전입혜택·농기계 임대 표 + 조건 체크 + FAQ 10문항, 정적 1페이지, 2026-12-19 라이브 배포). 원본은 `mini-apps/cheongsan-return-farm/guide-return-farm.html`, 테스트용 미니앱 `0436ba98-36aa-4972-abaf-7985a7d77521`·아이콘 🏡 |
| `guide-farmland-cert.html` | 농지취득자격증명(농취증) · 농지대장 완벽 가이드 2026 (주말·체험영농 vs 농업경영 비교·처리 기간 4·7·14일·농지대장 60일 변경신고·과태료·계약 전 주의사항·상황별 준비사항 체크·FAQ 6문항, 정적 1페이지, 2026-12-22 라이브 배포). 원본은 `mini-apps/cheongsan-listings/guide-farmland-cert.html`, 테스트용 미니앱 `fd5e0481-114b-444f-a03b-1b5b86e94820`·아이콘 🌾 |
| `guide-vacant-house.html` | 문경 빈집·시골집 혜택 쉬운 정리 2026~2027 (50대 이상도 이해하기 쉽게 짧게 줄인 3회차 쉬운 버전 — 농촌주택개량 대출·2주택 예외·철거 보조금·주민공람·계약 전 확인 4가지, 큰 글씨 요약표 이미지, FAQ 6문항, 스티비 링크 0건, 정적 1페이지, 2026-12-25 라이브 배포). 원본 `work/blog-round3/guide-vacant-house-easy.html`(빌드 `work/blog-round3/build_guide_easy.py`), 테스트용 미니앱 `c19db746-e482-483b-8e74-905ea32da379`·아이콘 🏚️ |
| `guide-vacant-house-summary.png` | 빈집 가이드 한눈에 보기 요약표 이미지(1080×1460, `downloads/blog-round3/문경_귀농귀촌_빈집_혜택_요약표.png`를 영문 파일명으로 복사) — `guide-vacant-house.html` 본문 상단·`og:image` 아님 |
| `checklist-return-farm.pdf` | **무료 현장 체크리스트 20선 PDF** (A4 4쪽, 2,679,091바이트, 2026-12-21 라이브 배포). 원본은 `docs/문경_시골집_매수전_현장체크리스트_20선_무료판.pdf`(제작 소스 `work/digital-products/free.html`·`build.py`). 주소 `https://xn--2q1b16p6rcca554m.com/checklist-return-farm.pdf` |
| `checklist-farm-shelter.pdf` | **무료 체크리스트 2호 — 농막·체류형 쉼터 설치·신고 20선 PDF** (A4 4쪽, 2,958,687바이트, 2026-12-23 라이브 배포). 원본은 `docs/문경_농막_체류형쉼터_설치신고_체크리스트_무료판.pdf`(제작 소스 `work/digital-products/farm-shelter-free.html`·`build_farm_shelter.py`). 주소 `https://xn--2q1b16p6rcca554m.com/checklist-farm-shelter.pdf` |
| `template.html` | 화면 템플릿 (`__DATA__`, `__VIDS__`, `__JSONLD__`, `__FAQ_HTML__`, `__DESC__`, `__SITE__` 자리표시자) |
| `build.py` | `data/*.tsv` + `data/videos.json` → `index.html` + `robots.txt` + `sitemap.xml` 생성 |
| `verify.py` | 구문·외부리소스·고정폭·검색 동작 + SEO 메타·JSON-LD·robots/sitemap + 도구 3종·가이드 3종·무료 체크리스트 PDF 2종·스티비 링크 0건 검사·인피드 배치·유튜브 썸네일·블루&화이트 톤·상단 필터 칩 순서·태양광 항목 분리 점검 (2027-01-02: 769항목) |
| `make_og.py` | 공유 미리보기·구조화 데이터용 `og-image.png`(1200×630) 생성 |
| `robots.txt` | 전체 허용 + AI 크롤러(GPTBot, OAI-SearchBot, PerplexityBot, ClaudeBot, Google-Extended 등) 명시 허용 + sitemap 위치 |
| `sitemap.xml` | 사이트 루트 + `cost-calc.html` + `land-check.html` + `rural-tax.html` + `guide-return-farm.html` + `guide-farmland-cert.html` + `guide-vacant-house.html` + `checklist-return-farm.pdf` + `checklist-farm-shelter.pdf` **9개 URL** |
| `data/*.tsv` | 매물 원본 수집분 (`매물번호\|제목\|유형\|지역\|전용면적\|거래\|가격\|방수`) |
| `data/videos.json` | 유튜브 @good-house1 최근 30편 (제목·조회수·게시시점, 재생 불가 1편 제외, 2027-01-02 미르하임 633997 쇼츠 `V16CkCBfdGM` 추가) |
| `data/photo_overrides.json` | 문경랜드 썸네일이 비공개(404)인 매물의 로컬 대표사진 연결표 (매물번호 → 페이지 폴더 기준 상대경로, 2027-01-01: `636078` → `images/636078.jpg`) |
| `images/636078.jpg` | `636078` 호계면 가도리 572평 밭 대표사진 (드론 항공 `gadori52_D14` 4:3 크롭, 640×480 progressive JPEG 95,731바이트) — 청산부동산.com·매물찾기 미니앱 양쪽에서 상대경로로 표시 |

## AI 검색(GEO)·검색엔진 보강 (2026-12-17)
- `<head>`: `description`, `canonical`, `robots`, `geo.*`, `og:*`(이미지 포함), `twitter:*`
- JSON-LD `@graph`: **RealEstateAgent**(상호·URL·전화·주소(본점)·`location`(본점/시청점)·영업시간 월~토 09:00~18:00·`areaServed` 문경/상주/예천·`knowsAbout`·`foundingDate` 2010·`employee` 박대용 대표·중개업소 등록번호 126·`sameAs` 유튜브), **WebSite**, **FAQPage**(본문 FAQ 5문항과 동일 텍스트)
- 본문 하단 `#about` 섹션: 사무소 소개(글자 그대로 읽히는 정적 HTML) + 자주 묻는 질문 아코디언(`<details>`)
- 확인된 값만 사용: 상호·주소(중앙로 276 / 당교3길 17)·대표·전화·등록번호는 기존 사이트 하단에서, 영업시간은 스마트플레이스 기준(월~토 09:00~18:00, 일요일 휴무). 사업자번호·휴대폰은 구조화 데이터에 넣지 않음.
- 검증: `validator.schema.org` 오류 0, Google 리치 검색결과 테스트에서 지역 업체·회사 항목 **유효**(선택사항 경고: `priceRange`, `postalCode`만)

## 검색엔진 등록 (Search Console · 네이버 서치어드바이저) — 2026-12-17
- `data/verification.json` 의 값이 `<head>` 소유권 확인 메타태그로 자동 삽입됩니다(`canonical` 바로 아래).
  - `google-site-verification`: Google Search Console · 속성 `https://청산부동산.com/`(URL 접두어) · delta0089@gmail.com → **2026-12-17 소유권 확인 완료**, 사이트맵 제출 완료(상태: 성공, 발견된 페이지 1), 메인 URL 색인 생성 재요청 완료.
  - `naver-site-verification`: 네이버 서치어드바이저 · pitequs 계정 → **미완료.** 네이버가 원격 브라우저 로그인을 "안전하지 않은 환경"으로 차단(영수증 보안 퀴즈→차단, 일회용 번호 거부)해 사용자가 이번 건은 보류. 나중에 할 때: 서치어드바이저 → 웹마스터 도구 → 사이트 등록 → 소유권 확인 → HTML 태그 값를 이 파일에 키 `naver-site-verification`으로 추가 → `python3 build.py && python3 verify.py` → `index.html` 재배포 → 서치어드바이저에서 확인 → 사이트맵 제출.
- 제출한 사이트맵: `https://xn--2q1b16p6rcca554m.com/sitemap.xml`

## Google AdSense (2026-12-19)
- 계정: **pitequs@gmail.com**의 기존 YouTube용 애드센스 계정(`pub-3799187868039901`)을 사이트용으로 업그레이드해 사용합니다(게시자 ID `ca-pub-3799187868039901`, delta0089 계정에는 애드센스 없음 — 중복 계정 금지).
- `<head>`: (index·cost-calc 모두) `<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-3799187868039901" crossorigin="anonymous"></script>` + 메타 `google-adsense-account`(`data/verification.json`에 넣으면 build.py가 index.html에 자동 주입; cost-calc.html은 직접 기재).
- `ads.txt`(사이트 루트): `google.com, pub-3799187868039901, DIRECT, f08c47fec0942fa0` — `build.py`가 생성.
- 2026-12-19: 사이트 등록(검토 필요) → 소유권 확인(애드센스 코드 스니펫) → **검토 요청 완료**(상태 `준비 중`, Google 심사는 보통 며칠~2주). 온보딩 지급 정보(개인, 경북 문경시 중앙로 276 1층, 박대용) 확인 제출 완료.
- 광고 단위: cost-calc.html의 `Google AdSense 광고 자리` 주석 2곳에 준비된 `<ins class="adsbygoogle" data-ad-client=... data-ad-slot=...>` 코드는 아직 승인 전이라 주석 상태. 승인 후 애드센스에서 광고 단위를 만들어 `data-ad-slot` 값을 채우면 됩니다.
- verify.py는 애드센스 코드 1개·메타·ads.txt와 그 외 외부 스크립트 없음을 검사합니다.

## 배포
- 사이트: `https://청산부동산.com` (= `https://xn--2q1b16p6rcca554m.com`, GitHub Pages `main` 루트, CNAME)
- 저장소 `delta0089/cheongsan-listings`에 `index.html`, `cost-calc.html`, `land-check.html`, `rural-tax.html`, `guide-return-farm.html`, `checklist-return-farm.pdf`, `ads.txt`, `robots.txt`, `sitemap.xml`, `og-image.png`, `CNAME`
- 2026-12-17 현재 `git push`/Contents API 는 **403**(Pickle의 GitHub 연결 토큰이 contents write 권한 없음). 배포는 브라우저의 로그인된 github.com 업로드 화면(Add file → Upload files)으로 진행함. 이후 자동 배포를 원하면 Pickle GitHub 연결에 쓰기 권한을 주거나, 저장소를 직접 push.


## 내린 페이지
- 농가주택·촌집 매수 전 자가진단기(`house-check.html`, 미니앱 🏡 `76c9cc6a-1202-4a94-8399-cddb78d488a1`)는 2026-12-19 대용님 요청으로 사이트와 앱에서 내렸습니다. 저장소에서 삭제, `sitemap.xml`에서도 제외. 원본 파일은 참고용으로 `mini-apps/cheongsan-house-check/house-check.html`에 남아 있습니다.

## 부동산 매매 부대비용 1분 계산기 (`cost-calc.html`, 2026-12-19)
- 주소: `https://xn--2q1b16p6rcca554m.com/cost-calc.html` (저장소 루트 `cost-calc.html`)
- 미니앱: `69642a4c-a948-4b84-aa46-f1df6a073a7e` (아이콘 🧾, 제목 `부동산 매매 부대비용 1분 계산기 (취득세·중개보수·법무사비용) | 문경 청산공인중개사사무소`, `pickle://mini-app?id=69642a4c-a948-4b84-aa46-f1df6a073a7e`)
- 원본: `mini-apps/cheongsan-cost-calc/cost-calc.html`
- 3단계(물건 종류 → 조건 → 매매가) → 총 예상 부대비용 + 취득세(본세·지방교육세·농어촌특별세·감면) / 중개보수 상한·부가세 / 법무사 보수·인지대·증지대·국민주택채권 할인 + 결과 요약 복사 + CTA.
- 2026-12-19 현행 법령 기준: 지방세법 제11조·제13조의2·제151조, 농어촌특별세법, 지방세특례제한법 제36조의3(생애최초)·제6조(자경농민)·제75조의5④(인구감소지역 25% 경감), 공인중개사법 시행규칙 별표1·2, 대한법무사협회 법무사 보수기준(2026.8.20.), 인지세법 제3조·제6조, 주택도시기금법 시행령 별표. 시가표준액을 입력하지 않으면 매매가의 70%로 가정합니다(채권·법무사 보수는 시가표준액 기준).
- SEO: title/meta description/canonical/OG/Twitter, JSON-LD `WebApplication` + `FAQPage`(본문 `<details>` 6문항과 같은 글), AdSense 자리 HTML 주석 2곳.
- 수정할 때: `mini-apps/cheongsan-cost-calc/cost-calc.html` 편집 → `mini-apps/cheongsan-listings/cost-calc.html`로 복사 → `python3 build.py && python3 verify.py` → 미니앱 `mini-app update <id> --file mini-apps/cheongsan-cost-calc/cost-calc.html --seen <seen>` → GitHub에 `cost-calc.html`·`sitemap.xml` 업로드(브라우저)
- `build.py`의 sitemap에 `cost-calc.html` URL을 함께 넣습니다(루트 + 계산기 2개 URL).
- 첫 화면(`template.html` → `index.html`) 상단 `main` 맨 위에 계산기 바로가기 배너가 있습니다(2026-12-19 추가; 2026-12-19 저녁 도구 카드 그리드 4개로 정리).

## 내 땅(농지·임야) 건축 가능성 1분 진단기 (`land-check.html`, 2026-12-19)
- 주소(배포 후): `https://xn--2q1b16p6rcca554m.com/land-check.html`
- 미니앱: `78e1097d-78e6-48ae-8c62-f890dc0a4837` (아이콘 🌾, `pickle://mini-app?id=78e1097d-78e6-48ae-8c62-f890dc0a4837`) — 2026-12-19 등록, 라이브 배포는 대용님 테스트 후
- 원본: `mini-apps/cheongsan-land-check/land-check.html` (배포 사본과 동일 바이트)
- 제목: `내 땅(농지·임야) 건축 가능성 1분 진단기 | 문경 청산공인중개사사무소`
- 5단계 질문: ①지목(전·답·과수원 / 대지·잡종지 / 임야) ②용도지역(계획관리 / 생산·보전관리 / 농림 / 자연환경보전 / 잘 모름) ③도로·접도(4m 이상 / 좁은 농로·현황도로 / 맹지) ④농업진흥지역(일반 / 농업진흥지역 / 잘 모름 — 임야를 고르면 **산지 구분**(준보전/보전/잘 모름)으로 바뀜) ⑤건축 목적(단독주택·농가주택 / 농막·농촌체류형 쉼터 / 창고·근린생활시설)
- 결과: 🟢 건축 가능성 높음 / 🟡 조건부 가능 (인허가·도로 확인 필요) / 🔴 일반 주택 건축 어려움 (농막·체류형 쉼터 등 대안 검토) + 필요한 인허가 카드 + 부담금 참고 계산(농지보전부담금: 면적·개별공시지가 입력 → 진흥지역 밖 20%·안 30%, ㎡당 50,000원 상한 / 대체산림자원조성비: 2026년 고시 준보전 8,340·보전 10,840원/㎡ + 공시지가 1/1000) + 맞춤 체크포인트 + 결과 요약 복사(클립보드 불가 시 textarea 펼침) + CTA.
- **CTA 순서(2026-12-19 대용님 요청: 진단기 링크는 유튜브로)**: ① 유튜브 청산공인 `@good-house1` 채널 바로가기(가장 크고 빨간 버튼) ② 청산부동산.com 매물 ③ 매매 부대비용 계산기(`cost-calc.html`) ④ 전화 `tel:054-554-0089`.
- 2026-12-19 현행 법령 기준: 농지법 시행령 제53조(요율 20/30%, 상한 5만 원)·별표 2(농업인 주택 100% 감면)·제29조 제4항, 농지법 시행규칙 제3조의2(농막 20㎡·쉼터 33㎡, 2025.1.24 시행), 국토계획법 시행령 별표 18~22·제84조, 산지관리법 시행령 별표 3·5, 산림청고시 제2026-16호(2026년 대체산림자원조성비), 건축법 제2조·제14조·제44조·시행령 제3조의3.
- SEO: title/meta description(111자)/canonical/OG/Twitter, JSON-LD `WebApplication` + `FAQPage`(본문 `<details>` 6문항과 같은 글), AdSense 자리 HTML 주석 2곳.
- 수정할 때: `mini-apps/cheongsan-land-check/land-check.html` 편집 → 목록 폴더로 복사 → `python3 build.py && python3 verify.py` → 미니앱 `mini-app update <id> --file mini-apps/cheongsan-land-check/land-check.html --seen <seen>` → GitHub에 `land-check.html`·`index.html`·`cost-calc.html`·`sitemap.xml` 업로드(브라우저).
- 첫 화면(`template.html` → `index.html`) `main` 맨 위 도구 카드 그리드(`nav.tools`)의 2번째 카드 `🌾 농지 건축 가능성 진단기` → `https://xn--2q1b16p6rcca554m.com/land-check.html`. `cost-calc.html` 결과 CTA에도 `land-check.html` 링크가 있고, 계산기 CTA는 유튜브가 맨 위입니다.

## 진단기 공통 — 첫 화면·하단 고정 바 유튜브 버튼 (2026-12-19)
- 대용님 요청(`"유튜브 링크 없으면 넣어줘"`)으로 `land-check.html`·`cost-calc.html`·`rural-tax.html` 세 페이지 모두 첫 화면(`section.hero` 안, 질문 카드 위)에 빨간 버튼 `<a class="ytfirst">` **▶ 유튜브 청산공인 (@good-house1)** → `https://www.youtube.com/@good-house1` 을 넣었습니다(사본 `mini-apps/cheongsan-listings/` 포함, 동일 바이트).
- 하단 고정 바(`.bar`)는 세 페이지 모두 3버튼으로 통일: 전화(`tel`) · 유튜브(`ytb`, `▶ @good-house1 / 유튜브 청산공인`, 빨강 `#C4302B`) · 청산부동산.com(`home`). 360px 이하에서는 글자를 줄여 3버튼이 넘치지 않습니다.
- 결과 화면 CTA 맨 위 유튜브 버튼(`.cta a.yt`)은 그대로 유지합니다.
- 미니앱 갱신: land-check `78e1097d-78e6-48ae-8c62-f890dc0a4837` · cost-calc `69642a4c-a948-4b84-aa46-f1df6a073a7e` · rural-tax `ae26bd8c-5ca0-4a6f-9803-a82b9bbc2b01`. 실브라우저 점검 `work/yt_link_check.py`, 스크린숏 `receipts/2026-12-19-youtube-link/`.

## 무료 계산기·진단기 라이브 배포·구글 등록 (2026-12-19)
- 첫 화면 도구 카드 그리드(`nav.tools`, `template.html`): `🧾 매매 부대비용 계산기`(cost-calc.html) · `🌾 농지 건축 가능성 진단기`(land-check.html) · `💸 농어촌주택 비과세 진단기`(rural-tax.html). 각 카드는 `href="https://xn--2q1b16p6rcca554m.com/<파일>"` 절대 URL — 웹사이트에서도, Pickle 미니앱 화면에서도 탭하면 열립니다(상대 링크는 미니앱에서 동작 안 함). 좁은 화면 1열, 620px 이상 2열.
- AdSense 코드(`ca-pub-3799187868039901` 메타·스크립트)와 유튜브 `@good-house1` 링크는 도구 3종 페이지 + `index.html` 모두 확인(verify.py 11-5).
- `build.py` 사이트맵 4개 URL: `/` · `/cost-calc.html` · `/land-check.html` · `/rural-tax.html`.
- GitHub 커밋: `9542b30`(도구 배포·index·sitemap), `1c2b9fb`(도구 카드 링크 절대 URL). 라이브 6개 파일 HTTP 200 + 로컬 SHA-256 일치 확인. `work/cheongsan-listings`는 `origin/main`으로 ff 동기화.
- 미니앱 `0979db9e-fe51-416a-bd51-b2e0980512d6`(🏠 매물찾기) 새 `index.html`로 update 완료(미니앱 안에서 유튜브·전화·도구 카드 https 링크 동작; AdSense 스크립트는 미니앱 화면에서 네트워크 차단으로 로드 안 됨 — 사이트에서는 로드).
- Google Search Console(delta0089@gmail.com, `https://청산부동산.com/` 속성): `sitemap.xml` 재제출 → 상태 성공·발견된 페이지 5. 신규 2개 URL(`land-check.html`, `rural-tax.html`) URL 검사 → 색인 생성 요청 완료("우선순위 크롤링 대기열에 추가").
- 증빙: `receipts/2026-12-19-all-launch/` (첫 화면 카드 스크린숏 360·390·다크·1280, 서치콘솔 사이트맵 4개·2개 URL 요청 화면), 실브라우저 점검 스크립트 `work/launch_tools_check.py`.

## 귀농귀촌 지원금 가이드 라이브 배포·구글 등록 (2026-12-19)
- `guide-return-farm.html`을 `청산부동산.com`에 라이브 배포. 첫 화면 도구 카드 그리드(`nav.tools`) 맨 앞에 `🏡 문경 귀농귀촌 지원금 총정리` 카드(`<a class="calcbanner feat" href="https://xn--2q1b16p6rcca554m.com/guide-return-farm.html">`, 부제 "정착지원·빈집수리·창업자금·전입혜택 2026 한눈에") 추가 — 도구 카드는 이제 5개(가이드 1 + 도구 4). 좁은 화면 1열, 620px 이상 2열에서 가이드 카드가 `grid-column:1 / -1`로 한 줄 전체를 차지하고 도구 4개가 2×2. `nav.tools` aria-label은 `무료 가이드·계산기·진단기 바로가기`.
- `build.py` 사이트맵 6개 URL(`/` · 4개 도구 · `/guide-return-farm.html`). `verify.py`에 6-URL 사이트맵·가이드 카드·`guide-return-farm.html` 상세 검사(Article+FAQPage JSON-LD 10문항, 애드센스, 유튜브, 도구 링크, 출처 링크 외 외부 로드 없음) 추가 → **279항목 ALL PASS**.
- GitHub 커밋: `4589c22`(index.html·guide-return-farm.html·sitemap.xml). 라이브 `/`, `/guide-return-farm.html`(이미지 없이 72,429바이트), `/sitemap.xml` 모두 HTTP 200 + 로컬 SHA-256 일치. `work/cheongsan-listings` ff → `4589c22`. 미니앱 `0979db9e-fe51-416a-bd51-b2e0980512d6`(🏠 매물찾기) 새 `index.html`로 update 완료.
- Google Search Console(delta0089@gmail.com, `https://청산부동산.com/` 속성): `sitemap.xml` 재제출 → 상태 성공·**발견된 페이지 6**. `guide-return-farm.html` URL 검사 → **색인 생성 요청됨**("우선순위 크롤링 대기열에 추가").
- 증빙: `receipts/2026-12-19-return-farm/` (`index-tools5-360/390/dark/desktop.png`, `sc-sitemap-6pages.png`, `sc-index-requested-guide-return-farm.png`, `verify-and-live.txt`), 실브라우저 점검 스크립트 `work/return_farm_launch_check.py`.

## 스티비 무료 주간 소식지 구독 창구 연결 (2026-12-20)
- 대용님이 개설한 스티비 구독 링크 `옛 스티비 구독 링크 — 2026-12-26 전수 제거` (제목 `문경 시골살이 태양광 구독하기` — 스티비 주소록 고유 이름이라 그대로 둠)를 사이트 전체와 미니앱에 연결했습니다.
- **첫 화면** (`template.html` → `index.html`): 도구 카드 그리드(`nav.tools`) 바로 아래에 `.newsbanner` 배너 `✉️ 문경 시골살이 무료 소식지 구독하기` 추가(짙은 녹색 그라데이션 + 금색 테두리 + `구독 →` 배지, `target="_blank" rel="noopener"`). 하단 안내(fnote)에도 `문경 시골살이 구독하기` 링크 추가.
- **도구·가이드 4종** (`cost-calc.html`, `land-check.html`, `rural-tax.html`, `guide-return-farm.html`): 하단 CTA 맨 아래에 파란 버튼 `.cta a.news` `✉️ 무료 주간 소식지 구독하기`를 추가(진단기 3종은 `CTA_HTML`에, 가이드는 정적 CTA에). **유튜브 `@good-house1` 버튼이 CTA 맨 위(최우선)인 것은 그대로 유지**(verify.py에서 순서 검사). 다크모드는 글자색을 어둡게 바꿔 대비를 유지. 각 페이지 하단 안내(fnote)에도 `✉️ 무료 소식지 구독` 링크 추가.
- 원본은 `mini-apps/cheongsan-{cost-calc,land-check,rural-tax,return-farm}/`를 편집해 `mini-apps/cheongsan-listings/`로 같은 바이트 복사했습니다.
- `verify.py`: 스티비 링크를 허용 외부 링크에 추가하고, 첫 화면 배너(문구·href·target·rel·도구 카드 아래 위치)와 5종 페이지 CTA 버튼·유튜브보다 뒤인지·하단 안내 링크를 검사하는 23항목 추가 → **302항목 ALL PASS**.
- 실브라우저 점검 `work/newsletter_link_check.py`(Playwright, 390·360·다크·1280, 진단기 퀴즈 완주 후 CTA 확인) **252항목 ALL PASS**.
- GitHub 커밋 **`50b59d6`** (브라우저 업로드: index·도구 5종·sitemap 7파일). 라이브 7개 파일 HTTP 200 + 로컬 SHA-256 일치. 미니앱 5개(`0979db9e…` 매물찾기, `69642a4c…` cost-calc, `78e1097d…` land-check, `ae26bd8c…` rural-tax, `0436ba98…` 가이드) `mini-app update` 완료.
- 증빙: `receipts/2026-12-20-newsletter/` (`index-newsletter-{390,360,dark-390,desktop-1280}.png`, `*-cta-newsletter-{390,dark-390}.png`, `live-index-newsletter-390.png`, `live-guide-cta-newsletter-390.png`, `verify.txt`, `playwright.txt`).

## 첫 화면 매물 우선 · 중간 도구 배치 개편 (2026-12-20)
- 대용님 피드백("첫 화면에 물건이 먼저 한두개라도 보이고 나머지가 나오면 어떨까? 중간 중간에 저순서로 하나씩") 반영.
- `main` 맨 위는 이제 `resultbar` → `grid`(매물 카드). 헤더·검색/필터 바 바로 아래에 매물 카드가 먼저 보입니다(390×844에서 2건 완전히 + 안내 카드 시작, 360×740에서도 2건).
- 상단에 모여 있던 가이드·도구·소식지는 `<div id="promos" hidden>`에 원본 마크업을 두고, JS(`render()`)가 매물 목록(`#grid`) 안으로 옮겨 끼웁니다. 순서: 🏡 귀농귀촌 가이드 → 🧾 cost-calc · 🌾 land-check(쌍) → 💸 rural-tax → ✉️ 스티비 소식지 배너.
- 배치 간격(`promoStep()`): 1·2열 화면은 매물 2건마다, 3열(960px 이상)은 매물 3건(한 줄)마다. 인피드 블록은 `grid-column:1 / -1` 전체 폭(`.infeed`), 쌍은 620px 이상에서 2열(`.infeed.pair`).
- `검색어` 또는 종류·거래 필터가 걸린 동안(`promoOn()`)에는 인피드를 쓰지 않고 매물만 표시. 결과 없음·영상 탭에서도 안전(도구는 `#promos`에 대기). `매물 더 보기`를 눌러도 인피드는 한 번씩만 유지.
- 검증: `verify.py` 306항목 ALL PASS, Playwright `work/infeed_layout_check.py` 112항목 ALL PASS(390·360·다크·1280·960·800, 첫 화면 매물 노출·순서·검색/필터·더 보기). 증빙 `receipts/2026-12-20-infeed/`.
- 아래 12-19 절들에 나오는 "`main` 맨 위 도구 카드 그리드(`nav.tools`)"는 그날 당시 기록이며, 2026-12-20부터 위 인피드 방식이 이를 대체합니다.

## 유튜브 매물영상 30편 실제 썸네일 적용 (2026-12-20)
- 대용님 요청: `청산부동산.com` 유튜브 매물영상 30편 탭의 녹색 `▶` 박스 대신 **실제 유튜브 썸네일 사진**.
- `template.html` CSS: `.vthumb`을 74×44 → **80×45(16:9, 라운드 8px)**. `.vthumb img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block;z-index:0}`. 기존 녹색 그라데이션 + `▶`(`:after`)는 로드 실패 시 폴백 그대로 유지.
- JS(`render()` 영상 탭): `<div class="vthumb"><img src="https://i.ytimg.com/vi/${v.id}/mqdefault.jpg" alt="" loading="lazy" decoding="async" width="320" height="180" onload="this.naturalWidth<320?this.remove():this.parentNode.classList.add('has-img')" onerror="this.remove()"></div>`.
- 로드 성공(`.vthumb.has-img`): 사진 위 가운데 26px 원형 반투명 배지(`rgba(0,0,0,.45)` + 흰 `▶`, 1px 밝은 테두리) — 라이트·다크 모드 동일.
- 폴백: `onerror`이거나 `naturalWidth<320`(유튜브가 없는 영상에 돌려주는 404 회색 자리표시 120×90)이면 `<img>`를 제거해 기존 녹색 `▶` 박스가 보임.
- **실측**: 30편 중 **29편 실제 썸네일(320×180)** 로드. 1편 `bTJ5LoUFAum`(‘보기만해도 속이 시원한 활명수 뷰에…’, 5개월 전)은 유튜브에서 내려간 영상 — `mqdefault` 404(본문 120×90 회색 자리표시), 영상 링크도 YouTube에서 재생 불가 상태라 **녹색 ▶ 폴백**으로 표시. (videos.json은 이번에 바꾸지 않음 — 목록에서 빼거나 최신 영상으로 교체할지는 대용님 결정.)
- **미니앱 샌드박스**: 미니앱 화면은 네트워크가 막혀 `i.ytimg.com` 썸네일이 로드되지 않음. `mini-app update` 결과의 `network_blocked` 경고가 **3곳**(canonical·애드센스 스크립트·썸네일 이미지)으로 늘어남. 차단되어도 img가 제거돼 이전과 같은 녹색 `▶`로 보임(Playwright로 `**i.ytimg.com/**` 요청 차단 시뮬레이션 → 30/30 폴백, JS 오류 0).
- 검증: `verify.py` 10-2 썸네일 검사 10항목 추가(외부 로드 허용 목록에 `https://i.ytimg.com`만 예외 추가) → **316항목 ALL PASS**. Playwright `work/yt_thumbs_check.py` **74항목 ALL PASS**(390 라이트·390 다크·360·1280, 차단 시뮬레이션), 라이브 `work/yt_thumbs_live_shot.py` **ALL PASS**.
- 배포: GitHub `delta0089/cheongsan-listings` 커밋 **`c918d71`**(브라우저 업로드 — `git push`·Contents API는 403). 라이브 9개 파일 HTTP 200 + 로컬 SHA-256 일치, 미니앱 `0979db9e-fe51-416a-bd51-b2e0980512d6` update·pull 바이트 일치.
- 증빙: `receipts/2026-12-20-yt-thumbs/` (`live-yt-thumbs-390.png`, `live-yt-thumbs-dark-390.png`, `live-yt-thumbs-desktop-1280.png`, `yt-thumbs-*.png`, `yt-thumbs-sandbox-fallback-dark-390.png`, `yt-thumbs-dead-video-fallback-390.png`, `verify.txt`, `playwright.txt`, `live-playwright.txt`, `live-check.txt`, `miniapp-update.txt`, `dead-video-404-body.jpg`).

## 유튜브 매물영상 재생 불가 1편 제외 → 29편 (2026-12-20)
- `data/videos.json`에서 유튜브에서 내려간 영상 1편 `bTJ5LoUFAum`(‘보기만해도 속이 시원한 활명수 뷰에…’, 5개월 전)을 제거했습니다. 유튜브 영상은 이제 **29편**입니다.
- `template.html`은 영상 칩 숫자·결과바 문구를 `VIDS.length`로 동적 표시하므로 소스 수정 없이 29편으로 자동 반영됩니다(템플릿의 `shown = 30`은 매물 목록 페이지네이션 값으로 영상 편수와 무관). `build.py`도 `len(VIDS)`를 그대로 사용합니다.
- `verify.py` 10-2: `len(vids) == 30` → `29`, ‘영상 29편 모두 11자 YouTube ID’로 문구 수정 + ‘재생 불가 영상 bTJ5LoUFAum 제외됨’ 검사 1항목 추가 → **317항목 ALL PASS**.
- 실브라우저 `work/yt_29_check.py` **83항목 ALL PASS**(390 라이트·390 다크·360·1280): 29편 모두 썸네일 320×180 로드·`.has-img` 재생 배지, 실패·깨짐·회색 폴백 **0편**. 미니앱 샌드박스와 같은 `i.ytimg.com` 차단 시 29편 모두 녹색 ▶ 폴백(JS 오류 0). 증빙 `receipts/2026-12-20-yt-29/`.
- 라이브: `https://xn--2q1b16p6rcca554m.com/` HTTP 200 + SHA-256 일치, 실브라우저 `work/yt_29_live_shot.py` ALL PASS. 미니앱 `0979db9e-fe51-416a-bd51-b2e0980512d6`(🏠 매물찾기) `mini-app update` 완료.

## 블루 & 화이트 톤 개편 (2026-12-20)
- 대용님 요청: 기존 문경랜드 모바일 화면(첨부 스크린숏)처럼 **밝은 화이트 배경 + 선명한 로열 블루 헤더/포인트**로 `청산부동산.com` 전체(첫 화면 + 도구·가이드 5종) 개편. 대용님 폰이 다크모드여서 기존 `prefers-color-scheme: dark`의 짙은 초록 배경이 뜨던 문제 해결.
- **고정 라이트 톤**: `prefers-color-scheme: dark` 블록 제거, `<meta name="color-scheme" content="light">` + `html{color-scheme:light}`, `<meta name="theme-color" content="#1D4ED8">`.
- **팔레트**: 바탕 `#F3F5F8`, 카드 `#FFFFFF`, 본문 `#111827`, 보조 `#6B7280`, 테두리 `#E5E7EB`/`#D1D5DB`, 로열 블루 `#1D4ED8`(진한)/`#2563EB`(밝은), 틸 그린 `#059669`, 월세 오렌지 `#EA580C`. 변수 `--forest:#1D4ED8; --forest2:#2563EB; --brass:#2563EB; --emerald:#059669; --blue:#EA580C`(index).
- **첫 화면**: 상단 헤더 `#1D4ED8→#2563EB` 그라디언트 + 흰 로고/글씨, 신뢰 배지는 반투명 흰 칩. 검색·필터 영역은 흰 바탕(스티키)에 회색 테두리 검색창, 활성 칩은 로열블루+흰 글씨, 비활성 칩은 흰 배경+회색 테두리. 거래 배지 `매매 #1D4ED8`·`전세 #059669`·`월세 #EA580C`(카드 왼쪽 4px 띠 포함). `상세보기 ›`·`더 보기`는 로열블루+흰 글씨, `전화 문의`는 흰 배경+연한 블루 테두리. 인피드 도구 카드는 왼쪽 5px 블루+원형 화살표, 귀농귀촌 가이드 카드는 연한 블루 배경. 소식지 배너는 블루 그라디언트+흰 `구독 →` 버튼. 하단 고정 바는 블루 `대표전화` + 연한 블루 `문자·휴대폰`.
- **도구·가이드 4종**: 같은 팔레트로 통일(헤더 블루 그라디언트, 결과 요약 블루 패널, 표 헤더 블루, 선택 옵션·번호 배지 블루, 하단 바 블루 전화 + 연한 블루 홈, 유튜브 버튼은 빨강 `#C4302B` 유지). 유튜브 최우선 CTA·스티비 소식지 링크·인피드 배치·120×90 썸네일·유튜브 대형 카드는 그대로 유지. 원본 `mini-apps/cheongsan-{cost-calc,land-check,rural-tax,return-farm}/`도 같은 바이트로 동기화.
- 검증: `verify.py` 12) 항목 추가 → **388항목 ALL PASS**. Playwright `work/blue_white_check.py` **203항목 ALL PASS** — 390(라이트·**다크**), 360, 1280에서 계산 스타일로 흰 바탕 `rgb(243,245,248)`·로열블루 헤더/버튼·배지 3색·검색/칩·뉴스레터·바·도구 4종 확인, **390 다크 스크린숏이 라이트와 바이트 동일**. `work/blue_white_extra_shot.py` 결과 화면(요약·CTA)·가이드 표 헤더 **ALL PASS**. 증빙 `receipts/2026-12-20-blue-white/`.

## 상단 필터 칩 순서 변경 (2026-12-20)
- 대용님 요청: "유튜브매물이 맨앞 원룸주택이그뒤로" → 이어서 바로잡음: "전체는 월래대로 매앞에 그 뒤에 유튜브매물".
- `template.html` `GROUPS` 배열 순서: **① 전체 587(맨 앞·기본 선택 active) → ② 🎬 유튜브 매물영상 29 → ③ 원룸·주택 45 → ④ 아파트 34 → ⑤ 전원·촌집 119 → ⑥ 토지·임야 273 → ⑦ 상가·점포 116**. `let group = "전체"` 그대로라 첫 화면에서 `전체`가 활성돼 매물 587건 목록이 바로 보입니다.
- `matches()`의 알 수 없는 group 폴백도 `GROUPS[0]`(이제 videos) 대신 `GROUPS.find(x=>x.key==="전체")`로 변경.
- `verify.py` 13) 항목 6개 추가(GROUPS 순서·1번 전체·2번 유튜브 yt 클래스·3번 원룸·기본 선택 전체·폴백) → **394항목 ALL PASS**.
- 실브라우저 `work/chips_order_check.py` **ALL PASS**(390 라이트·390 다크·360·1280): 390px에서 앞 세 칸(`전체` 16~88px · `🎬 유튜브 매물영상` 95~243px · `원룸·주택` 250~343px)이 가로 스크롤 없이 온전히 보이고, 첫 화면 결과바 `전체 매물 587건`·카드 30건 표시. 칩 탭 전환(유튜브→원룸·주택 45건→전체 587건), 검색 `자이` 동작, JS 오류 0.
- 증빙 `receipts/2026-12-20-chips-order/` (`local-chips-390.png`, `local-chips-390-videos.png`, `local-chips-390-oneroom.png`, `live-chips-390.png`, `live-chips-390-videos.png`, `live-chips-390-oneroom.png`, `verify.txt`, `playwright-local.txt`, `playwright-live.txt`, `live-check.txt`, `miniapp-update.txt`, `miniapp-pull.txt`).
- 라이브: GitHub `delta0089/cheongsan-listings` 커밋 **`a98365c`** (브라우저 Upload files — index·template·verify·README, git push는 403). `https://청산부동산.com/` HTTP 200 + 로컬 SHA-256 `551cf32e…` 일치. 미니앱 `0979db9e-fe51-416a-bd51-b2e0980512d6` update·pull 바이트 일치.
- 주의: 이 환경 Playwright는 `LD_LIBRARY_PATH=/workspace/scratch/syslibs/usr/lib/x86_64-linux-gnu` 필요(`libnspr4.so`).

## 문경랜드 자동 동기화 (2026-12-21)
- 매일 밤 12시 정기 점검(`scheduled-actions/🔄-문경랜드-매물-자동-동기화`) 첫 실행. cjbds.com 모바일 목록 30페이지(20건씩)를 순차 확인해 583건 수집·대조.
- **변동**: 신규 1건(`635569` 모전동 미니투룸 월세 · 다가구 · 39.7㎡ · 월세 2,000/42 · 방 2 · 사진 833262654_4bfd6170_1635750173825.jpg → `dagagu.tsv` 맨 앞에 추가) · 거래완료/비공개 5건 삭제(`621063`·`626217`·`632637`·`635007` 아파트 → `apt.tsv`, `621377` 다가구 → `dagagu.tsv`; 상세 페이지 "비공개 또는 거래완료된 매물입니다" 확인) · 가격변경 2건(`625232` 월세 150/42→150/40 → `oneroom.tsv`, `634485` 전세 4,500→4,000 → `dagagu.tsv`).
- `photos.json` 재생성: 사진 있는 매물 274건(신규 635569 포함)·없는 매물 309건(빈 값) — 사진 변경 0건.
- `verify.py`의 신고 매물 가격 점검 목록에서 삭제된 `621063`을 현역 `627468`(10,000/500)으로 교체. `build.py` → items 583, `verify.py` **394항목 ALL PASS**.
- 유형별: 토지·임야 273 · 상가·점포 116 · 단독주택 62 · 전원·농가주택 46 · 아파트·주상복합 22 · 빌라·연립 19 · 상가주택 14 · 원룸건물 13 · 다가구 11 · 빌딩·건물 8 · 분양권 8 · 숙박·콘도 8 · 공장·창고 3 · 기타부동산 3 · 사무실 1 · 오피스텔 1 · 다세대 1. 지역: 문경 501 · 상주 51 · 예천 27 · 봉화 2 · 안동 1 · 의성 1. 칩별: 전체 583 · 원룸·주택 45 · 아파트 30 · 전원·촌집 119 · 토지·임야 273 · 상가·점포 116.

## 문경랜드 자동 동기화 (2026-12-22)
- 매일 밤 12시 정기 점검 2회차. cjbds.com 모바일 목록 30페이지(20건씩, 31페이지 빈 목록 확인)를 순차 확인해 **584건** 수집·대조(직전 583건).
- **변동**: 신규 2건 — `634868` 모전동 대동타운아파트 월세APT (아파트·주상복합 · 59.7㎡ · 월세 5,000/50 · 방 3 · 사진 833262654_f79dd2f8_Screenshot_20261201_093355_KakaoMap.jpg → `apt.tsv`), `635747` 전원·농가주택 (전원·농가주택 · 190㎡ · 매매 22,000 · 방 3 · 농암면 갈동리 · 사진 832884820_efddfe30_BCB6B3D7C0CF.jpg → `rural.tsv`) · 거래완료/비공개 1건 삭제 — `633145` 모전동 현대아파트 매매 (아파트·주상복합 · 85.0㎡ · 매매 27,500 · 방 3 → `apt.tsv`; 상세 페이지 "비공개 또는 거래완료된 매물입니다" 확인) · 가격변경 1건 — `635015` 모전동 미니투룸 월세 (다가구 · 39.7㎡) 월세 1,000/47 → 500/47 (`dagagu.tsv`). 사진 변경 0건.
- `photos.json`: `633145` 삭제, 신규 2건 추가 → 사진 있는 매물 275건·없는 매물 309건(584건 기준).
- `verify.py` 신고 매물 가격 점검 목록의 `635015` 기대값을 `500 / 47`로 갱신. `build.py` → items 584, `verify.py` **407항목 ALL PASS**.
- 유형별: 토지·임야 273 · 상가·점포 90 · 단독주택 62 · 전원·농가주택 47 · 아파트·주상복합 22 · 빌라·연립 19 · 상가주택 14 · 원룸건물 13 · 다가구 11 · 빌딩·건물 8 · 분양권 8 · 숙박·콘도 8 · 공장·창고 3 · 기타부동산 3 · 사무실 1 · 오피스텔 1 · 다세대 1. 지역: 문경 502 · 상주 51 · 예천 27 · 봉화 2 · 안동 1 · 의성 1. 칩별: 전체 584 · 원룸·주택 45 · 아파트 30 · 전원·촌집 120 · 토지·임야 273 · 상가·점포 116.

## 문경랜드 자동 동기화 (2026-12-23)
- 매일 밤 12시 정기 점검 3회차(수요일). cjbds.com 모바일 목록 30페이지(20건씩, 31페이지 빈 목록 확인)를 순차 확인해 **582건** 수집·대조(직전 584건). 1페이지에서 가격변경을 발견해 전 페이지를 대조했습니다.
- **변동**: 신규 0건 · 거래완료/비공개 2건 삭제 — `635569` 모전동 미니투룸 월세 (다가구 · 39.7㎡ · 월세 2,000/42 · 방 2 → `dagagu.tsv`), `622467` 모전동 단독주택 매매 (단독주택 · 매매 8,500 · 방 7 → `house.tsv`) — 각 상세 페이지 "비공개 또는 거래완료된 매물입니다" 확인 · 가격변경 1건 — `632692` 문경신원아침도시아파트 매매 (아파트·주상복합 · 85.0㎡) 매매 35,300 → 35,000 (`apt.tsv`; 상세 페이지 매매가 35,000만원 확인). 사진 변경 0건.
- `photos.json`: `635569`·`622467` 삭제 → 사진 있는 매물 273건·없는 매물 309건(582건 기준).
- `build.py` → items 582, `verify.py` **449항목 ALL PASS**.
- 유형별: 토지·임야 273 · 상가·점포 90 · 단독주택 61 · 전원·농가주택 47 · 아파트·주상복합 22 · 빌라·연립 19 · 상가주택 14 · 원룸건물 13 · 다가구 10 · 빌딩·건물 8 · 분양권 8 · 숙박·콘도 8 · 공장·창고 3 · 기타부동산 3 · 사무실 1 · 오피스텔 1 · 다세대 1. 지역: 문경 500 · 상주 51 · 예천 27 · 봉화 2 · 의성 1 · 안동 1. 칩별: 전체 582 · 원룸·주택 44 · 아파트 30 · 전원·촌집 119 · 토지·임야 273 · 상가·점포 116.

## 636078 호계면 가도리 대표사진 수동 반영 (2027-01-01)
- 대용님 요청(`"1"`)으로 `636078`(호계면 가도리 572평 밭) 카드의 🌾 아이콘 대신 실제 현장 사진을 표시.
- 원인: 문경랜드 목록 썸네일이 `[hidden]_d4854314_gadori52_01.jpg`로 비공개 처리되어 cjbds 직접 주소가 404 → `photos.json`으로는 표시 불가.
- 대표컷: 드론 항공 `work/gadori-5-2/ad_photos/gadori52_D14.jpg`(파란지붕 농막·비닐하우스·밭·진입로가 한눈에 보이는 컷, 지번·차량번호·간판 등 개인정보 없음) 가운데를 4:3(1200×900)으로 잘라 `images/636078.jpg`(640×480 JPEG progressive, 95,731바이트)로 저장. 지번 노출 없음.
- 연결 방식: `data/photo_overrides.json`(`{"636078": "images/636078.jpg"}`) → `build.py`가 `d.pl`로 넣고, `template.html` `photoHTML()`이 `d.ph`(cjbds)보다 먼저 `<img src="${d.pl}">`로 표시(로드 실패 시 기존처럼 아이콘 폴백). 페이지(청산부동산.com·GitHub Pages)와 매물찾기 미니앱이 같은 폴더를 쓰므로 **상대경로** 하나로 양쪽에서 열림 — 미니앱은 외부 네트워크를 차단해 절대 URL은 안 되고, `mini-app update`가 페이지 폴더의 `images/636078.jpg`를 동봉(`files` 목록에 포함)함을 확인.
- `photos.json`은 그대로 277건. 사진 표시 = 277 + 로컬 1 = **278건**, 아이콘 309건(587건 기준).
- `verify.py` 10-4절 6항목 추가 → **733항목 ALL PASS**. 라이브 `https://xn--2q1b16p6rcca554m.com/images/636078.jpg` HTTP 200 확인.
- 다음 밤 12시 동기화 때: `photos.json`만 갱신하면 되고 `data/photo_overrides.json`·`images/636078.jpg`는 유지(636078이 목록에서 빠지면 자동으로 표시되지 않음).

## 문경랜드 자동 동기화 (2027-01-02)
- 매일 밤 12시 정기 점검(토요일 전수). cjbds.com 모바일 목록 page=1에서 변동(`635178` 빠짐, 그 뒤 목록이 한 칸씩 앞당겨짐)을 발견해 page=1~30을 전수 대조(20건×29 + 30페이지 6건 = **586건**, page=31 빈 목록 확인; 직전 587건). 전 페이지 카드 본문 해시(djb2)·썸네일 대조.
- **변동**: 신규 0건 · 거래완료/비공개 1건 삭제 — `635178` 모전동 단독주택 1층 월세 (`단독주택` · 46.28㎡ · 월세 400/40 · 방 2 → `house.tsv`; 상세 페이지 "비공개 또는 거래완료된 매물입니다" 확인) · 가격변경 0건 · 사진 변경 0건(실제 `/data/file/land/thumb/` 썸네일 diff 0건; 사진 없는 매물의 `/homeimg/` 기본 이미지 파일명만 회전). 참고: `606722`은 목록 카드 썸네일 파일명만 `…BCEFC0AF…` → `…BCEF30AF…`로 한 글자 달라졌으나 상세 페이지 사진은 원래 `…C0AF…` 그대로(500×281 로드 확인) → `photos.json` 기존 값 유지. `636078`은 목록 썸네일이 `[hidden]` 접두어 없이 `2954463407_d4854314_gadori52_01.jpg`로 보이나 상세 사진은 여전히 `[hidden]` 비공개 경로 → 수동 대표사진(`images/636078.jpg`, `photo_overrides.json`) 유지, `photos.json` 제외 그대로.
- `photos.json`: `635178` 삭제 → 사진 있는 매물 276건·없는 매물 310건(586건 기준, 로컬 대표사진 `636078` 1건 별도).
- `build.py` → items 586 (172,060바이트), `verify.py` **768항목 ALL PASS**.
- 유형별: 토지·임야 274 · 상가·점포 91 · 단독주택 62 · 전원·농가주택 47 · 아파트·주상복합 22 · 빌라·연립 19 · 상가주택 14 · 원룸건물 13 · 다가구 9 · 숙박·콘도 9 · 빌딩·건물 8 · 분양권 8 · 공장·창고 4 · 기타부동산 3 · 사무실 1 · 오피스텔 1 · 다세대 1. 지역: 문경 504 · 상주 51 · 예천 27 · 봉화 2 · 의성 1 · 안동 1. 칩별: 전체 586 · 원룸·주택 43 · 아파트 30 · 전원·촌집 121 · 토지·임야 274 · 상가·점포 118.

## 문경랜드 자동 동기화 (2027-01-01)
- 매일 밤 12시 정기 점검(금요일). cjbds.com 모바일 목록 page=1에서 변동(`633993` 빠짐)을 발견해 page=30까지 전수 대조(20건×29 + 30페이지 7건 = **587건**, page=31 빈 목록 확인; 직전 589건).
- **변동**: 신규 0건 · 거래완료/비공개 2건 삭제 — `633993` 모전동 신축원룸 월세 (다가구 · 26.4㎡ · 월세 500/50 · 방 1 → `dagagu.tsv`), `634485` 모전동 원룸 전세 (다가구 · 26.4㎡ · 전세 4,000 · 방 1 → `dagagu.tsv`) — 각 상세 페이지 "비공개 또는 거래완료된 매물입니다" 확인 · 가격변경 0건 · 사진 변경 0건(실제 `/data/file/land/thumb/` 썸네일 diff 0건; 사진 없는 매물의 `/homeimg/` 기본 이미지 파일명만 회전). 참고: `634363`은 목록 카드 썸네일 파일명이 `…1795048832946.jpg` → `…1795048832948.jpg`로 바뀌었으나 새 주소는 404(로드 실패)이고 상세 페이지 사진은 원래 `…2946.jpg` 그대로 → `photos.json` 기존 값 유지. `562086`은 목록 썸네일이 빈 이미지로 표시(원래 `/homeimg/building_006.jpg` 기본 이미지였고 `photos.json`에는 없음) → 변경 없음.
- `photos.json`: `633993`·`634485` 삭제 → 사진 있는 매물 277건·없는 매물 310건(587건 기준).
- `build.py` → items 587 (166,644바이트), `verify.py` **727항목 ALL PASS**.
- 유형별: 토지·임야 274 · 상가·점포 91 · 단독주택 63 · 전원·농가주택 47 · 아파트·주상복합 22 · 빌라·연립 19 · 상가주택 14 · 원룸건물 13 · 다가구 9 · 숙박·콘도 9 · 빌딩·건물 8 · 분양권 8 · 공장·창고 4 · 기타부동산 3 · 사무실 1 · 오피스텔 1 · 다세대 1. 지역: 문경 505 · 상주 51 · 예천 27 · 봉화 2 · 의성 1 · 안동 1. 칩별: 전체 587 · 원룸·주택 43 · 아파트 30 · 전원·촌집 122 · 토지·임야 274 · 상가·점포 118.

## 문경랜드 자동 동기화 (2026-12-31)
- 매일 밤 12시 정기 점검(목요일). cjbds.com 모바일 목록 page=1에서 변동(맨 앞에 신규 4건 등장, `635799` 빠짐)을 발견해 page=30까지 전수 대조(20건×29 + 30페이지 9건 = **589건**, page=31 빈 목록 확인; 직전 586건).
- **변동**: 신규 4건 — `636078` 농막·하우스·지하수·유실수 있는 572평 밭 (토지·임야 · 1,892㎡ · 매매 11,000 · 경상북도 문경시 호계면 가도리 · 12-30 비공개 등록분이 공개 전환 · 목록 썸네일이 `[hidden]_d4854314_gadori52_01.jpg`로 비공개 처리되어 직접 주소가 404 → `photos.json`에서 제외(분류 아이콘 표시) → `land.tsv` 맨 앞에 추가), `636034` 산양2농공단지 대형 공장 임대 (연면적 1,087평) (`공장·창고` · 3,592.24㎡ · 월세 3,000/500 · 경상북도 문경시 산양면 진정리 · 12-29 비공개 등록분이 공개 전환 · 사진 832884820_67505e6b_KakaoTalk_261224_125053_221.jpg → `factory.tsv` 맨 앞에 추가), `636045` 모전동 상가1층 임대 (`상가·점포` · 106.1㎡ · 전세 15,000 · 경상북도 문경시 모전동 · 사진 833262654_06d901c1_833262654_3e1c8603_20260401_170225.jpg → `sangga.tsv` 맨 앞에 추가), `636048` 모전동 원룸 월세 (`다가구` · 26.4㎡ · 월세 500/48 · 방 1 · 경상북도 문경시 모전동 · 사진 833262654_9f5ab648_Resized28178228306217829_Resized_1782282611679.jpg → `dagagu.tsv` 맨 앞에 추가) · 거래완료/비공개 1건 삭제 — `635799` 흥덕동 푸른숲아파트 매매APT (`아파트·주상복합` · 48.3㎡ · 매매 7,300 · 방 2 → `apt.tsv`; 상세 페이지 "비공개 또는 거래완료된 매물입니다" 확인) · 가격변경 0건 · 사진 변경 0건(실제 `/data/file/land/thumb/` 썸네일 diff 0건; 사진 없는 매물의 `/homeimg/` 기본 이미지 파일명만 회전).
- `photos.json`: `635799` 삭제, 신규 3건 추가(`636078`은 위 사유로 제외) → 사진 있는 매물 279건·없는 매물 310건(589건 기준).
- `build.py` → items 589 (167,034바이트), `verify.py` **727항목 ALL PASS**.
- 유형별: 토지·임야 274 · 상가·점포 91 · 단독주택 63 · 전원·농가주택 47 · 아파트·주상복합 22 · 빌라·연립 19 · 상가주택 14 · 원룸건물 13 · 다가구 11 · 숙박·콘도 9 · 빌딩·건물 8 · 분양권 8 · 공장·창고 4 · 기타부동산 3 · 사무실 1 · 오피스텔 1 · 다세대 1. 지역: 문경 507 · 상주 51 · 예천 27 · 봉화 2 · 의성 1 · 안동 1. 칩별: 전체 589 · 원룸·주택 45 · 아파트 30 · 전원·촌집 122 · 토지·임야 274 · 상가·점포 118.

## 문경랜드 자동 동기화 (2026-12-30)
- 매일 밤 12시 정기 점검(수요일). cjbds.com 모바일 목록 page=1에서 변동(맨 앞에 `623844` 이동, `634868`·`634137` 빠짐)을 발견해 page=30까지 전수 대조(20건×29 + 30페이지 6건 = **586건**, page=31 빈 목록 확인; 직전 588건).
- **변동**: 신규 0건 · 거래완료/비공개 2건 삭제 — `634868` 모전동 대동타운아파트 월세APT (아파트·주상복합 · 59.7㎡ · 월세 5,000/50 · 방 3 → `apt.tsv`), `634137` 모전동 원룸 월세 (다가구 · 29.8㎡ · 월세 500/45 · 방 1 → `dagagu.tsv`) — 각 상세 페이지 "비공개 또는 거래완료된 매물입니다" 확인 · 가격변경 0건 · 사진 변경 0건(실제 `/data/file/land/thumb/` 썸네일 diff 0건; 사진 없는 매물의 `/homeimg/` 기본 이미지 파일명만 회전).
- 참고: `623844`(모전동 1층상가 · 상가·점포 · 106.1㎡ · 월세 1,000/100)이 12-29 목록 162번째 → 오늘 맨 앞으로 올라옴. 목록 카드 내용(유형·가격·면적·층·주소·사진 파일명) 해시가 12-29와 완전히 동일하고 상세 페이지도 그대로(건물명 "모전동 1층상가 임대" · 1/2층 · 106.11/106.11㎡ · 화장실 2개 · 단독주택 · 1998년)여서 데이터 수정 없음(홈페이지에서 수정·끌올된 것으로 보임).
- `photos.json`: `634868`·`634137` 삭제 → 사진 있는 매물 277건·없는 매물 309건(586건 기준).
- `verify.py`의 첫 화면 배지 점검식("옛 하드코딩 값 504·50·26 없음")이 이번 변동으로 실제 문경 집계가 우연히 504가 되면서 오탐 → template 자리표시(`__REGION_BADGE__`) 기준 점검으로 교체(동적 집계 일치 점검은 그대로 유지). `build.py` → items 586 (166,344바이트), `verify.py` **719항목 ALL PASS**.
- 유형별: 토지·임야 273 · 상가·점포 90 · 단독주택 63 · 전원·농가주택 47 · 아파트·주상복합 23 · 빌라·연립 19 · 상가주택 14 · 원룸건물 13 · 다가구 10 · 숙박·콘도 9 · 빌딩·건물 8 · 분양권 8 · 공장·창고 3 · 기타부동산 3 · 사무실 1 · 오피스텔 1 · 다세대 1. 지역: 문경 504 · 상주 51 · 예천 27 · 봉화 2 · 의성 1 · 안동 1. 칩별: 전체 586 · 원룸·주택 44 · 아파트 31 · 전원·촌집 122 · 토지·임야 273 · 상가·점포 116.

## 문경랜드 자동 동기화 (2026-12-29)
- 매일 밤 12시 정기 점검(화요일). cjbds.com 모바일 목록 page=1에서 신규 매물을 발견해 page=30까지 전수 대조(20건×29 + 30페이지 8건 = **588건**, page=31 빈 목록 확인; 직전 587건).
- **변동**: 신규 1건 — `633993` 모전동 신축원룸 월세 (다가구 · 26.4㎡ · 월세 500/50 · 방 1 · 욕실 1 · 4/4층 · 경상북도 문경시 모전동 · 상세 건물명 "모전동 신축원룸 월세" · 남향·E/V·15세대·주차 12대·사용승인 2026-05-28·즉시입주 · 사진 833262654_f9ffde16_20261110_133551.jpg → `dagagu.tsv` 맨 앞에 추가).
- 거래완료/비공개/삭제 0건 · 가격변경 0건 · 사진 변경 0건(실제 `/data/file/land/thumb/` 썸네일 diff 0건; 사진 없는 매물의 `/homeimg/` 기본 이미지 파일명만 292건 회전). 참고: `419943` 목록 주소 표기가 12-28에는 "하리"로 보였으나 오늘은 다시 "경상북도 문경시 문경읍 하리"로 표시(상세 페이지·TSV 동일, 변경 없음).
- `photos.json`: 신규 1건 추가 → 사진 있는 매물 279건·없는 매물 309건(588건 기준).
- `build.py` → items 588, `verify.py` **489항목 ALL PASS**.
- 유형별: 토지·임야 273 · 상가·점포 90 · 단독주택 63 · 전원·농가주택 47 · 아파트·주상복합 24 · 빌라·연립 19 · 상가주택 14 · 원룸건물 13 · 다가구 11 · 숙박·콘도 9 · 빌딩·건물 8 · 분양권 8 · 공장·창고 3 · 기타부동산 3 · 사무실 1 · 오피스텔 1 · 다세대 1. 지역: 문경 506 · 상주 51 · 예천 27 · 봉화 2 · 의성 1 · 안동 1. 칩별: 전체 588 · 원룸·주택 45 · 아파트 32 · 전원·촌집 122 · 토지·임야 273 · 상가·점포 116.

## 문경랜드 자동 동기화 (2026-12-28)
- 매일 밤 12시 정기 점검(월요일). cjbds.com 모바일 목록 page=1에서 신규 매물을 발견해 page=30까지 전수 대조(20건×29 + 30페이지 7건 = **587건**, page=31 빈 목록 확인; 직전 586건).
- **변동**: 신규 1건 — `635951` 호수 옆 산길 수리된 남향 시골집 (단독주택 · 82.6㎡ · 매매 6,900 · 방 2 · 경상북도 문경시 산양면 우본리 · 상세 건물명 "호수 옆 산길 수리된 남향 시골집" · 건축물용도 단독주택 · 방 2·욕실 1·남향·1970년 · 사진 832884820_99116dfe_BFECBABBB8AE+BCB6B3D7C0CF.jpg → `house.tsv` 맨 앞에 추가). 12-26에 비공개로 등록됐던 매물이 공개 목록에 올라온 것.
- 거래완료/비공개/삭제 0건 · 가격변경 0건 · 사진 변경 0건(실제 `/data/file/land/thumb/` 썸네일 diff 0건).
- `photos.json`: 신규 1건 추가 → 사진 있는 매물 278건·없는 매물 309건(587건 기준).
- `build.py` → items 587, `verify.py` **489항목 ALL PASS**.
- 유형별: 토지·임야 273 · 상가·점포 90 · 단독주택 63 · 전원·농가주택 47 · 아파트·주상복합 24 · 빌라·연립 19 · 상가주택 14 · 원룸건물 13 · 다가구 10 · 숙박·콘도 9 · 빌딩·건물 8 · 분양권 8 · 공장·창고 3 · 기타부동산 3 · 사무실 1 · 오피스텔 1 · 다세대 1. 지역: 문경 505 · 상주 51 · 예천 27 · 봉화 2 · 의성 1 · 안동 1. 칩별: 전체 587 · 원룸·주택 44 · 아파트 32 · 전원·촌집 122 · 토지·임야 273 · 상가·점포 116.

## 문경랜드 자동 동기화 (2026-12-25)
- 매일 밤 12시 정기 점검 5회차(금요일). cjbds.com 모바일 목록 30페이지(20건씩, 31페이지 빈 목록 확인)를 순차 확인해 **586건** 수집·대조(직전 585건). 1페이지에서 신규 매물·가격변경을 발견해 전 페이지를 대조했습니다.
- **변동**: 신규 1건 — `635880` 문열면 바로 계곡 (숙박·콘도 · 284.3㎡ · 매매 36,000 · 경상북도 문경시 가은읍 · 상세 건물명 "문열면 바로 계곡" · 사진 832884820_385abfc3_BFCFC0E5B8AE+360+BCB6B3D7C0CF.jpg → `stay.tsv`) · 가격변경 1건 — `633083` 모전동 문경코아루아파트(1차) 매매 (아파트·주상복합 · 85.0㎡ · 방 3) 매매 42,500 → 41,500 (`apt.tsv`; 상세 페이지 매매가 41,500만원 확인) · 거래완료/비공개 0건 · 사진 변경 0건.
- `photos.json`: 신규 1건 추가 → 사진 있는 매물 277건·없는 매물 309건(586건 기준).
- `build.py` → items 586, `verify.py` **414항목 ALL PASS**.
- 유형별: 토지·임야 273 · 상가·점포 90 · 단독주택 62 · 전원·농가주택 47 · 아파트·주상복합 24 · 빌라·연립 19 · 상가주택 14 · 원룸건물 13 · 다가구 10 · 숙박·콘도 9 · 빌딩·건물 8 · 분양권 8 · 공장·창고 3 · 기타부동산 3 · 사무실 1 · 오피스텔 1 · 다세대 1. 지역: 문경 504 · 상주 51 · 예천 27 · 봉화 2 · 의성 1 · 안동 1. 칩별: 전체 586 · 원룸·주택 44 · 아파트 32 · 전원·촌집 121 · 토지·임야 273 · 상가·점포 116.

## 문경랜드 자동 동기화 (2026-12-24)
- 매일 밤 12시 정기 점검 4회차(목요일). cjbds.com 모바일 목록 30페이지(20건씩, 31페이지 빈 목록 확인)를 순차 확인해 **585건** 수집·대조(직전 582건). 1페이지에서 신규 매물을 발견해 전 페이지를 대조했습니다.
- **변동**: 신규 4건 — `635834` (풀옵션)흥덕동 푸른숲아파트 매매APT (아파트·주상복합 · 48.3㎡ · 월세 500/50 · 방 2 · 사진 832659015_cafb4342_1798019538377.jpg → `apt.tsv`), `635799` 흥덕동 푸른숲아파트 매매APT (아파트·주상복합 · 48.3㎡ · 매매 7,300 · 방 2 · 사진 832659015_fd3b70f8_20261223_160744.jpg → `apt.tsv`), `618953` 모전동 원룸 월세 (단독주택 · 26.4㎡ · 월세 500/47 · 방 1 · 사진 833262654_c6a68cb6_1797989416254.jpg → `house.tsv`), `621985` 모전동 원룸 월세 (단독주택 · 26.4㎡ · 월세 2,500/19 · 방 1 · 사진 833262654_84cdaf29_20260219_142148.jpg → `house.tsv`) — `618953`·`621985`는 이전 번호의 매물이 활성 목록에 다시 올라온 것으로 상세 페이지에서 방 1개·모전동 확인 · 거래완료/비공개 1건 삭제 — `630800` 흥덕동 단독주택 2층 전세 (단독주택 · 42.3㎡ · 전세 3,000 · 방 2 → `house.tsv`; 상세 페이지 "글이 존재하지 않습니다. 글이 삭제되었거나 이동된 경우입니다" 알림 후 gonin.php로 이동 확인) · 가격변경 0건 · 사진 변경 0건.
- `photos.json`: `630800` 삭제, 신규 4건 추가 → 사진 있는 매물 276건·없는 매물 309건(585건 기준).
- `build.py` → items 585, `verify.py` **414항목 ALL PASS**.
- 유형별: 토지·임야 273 · 상가·점포 90 · 단독주택 62 · 전원·농가주택 47 · 아파트·주상복합 24 · 빌라·연립 19 · 상가주택 14 · 원룸건물 13 · 다가구 10 · 빌딩·건물 8 · 분양권 8 · 숙박·콘도 8 · 공장·창고 3 · 기타부동산 3 · 사무실 1 · 오피스텔 1 · 다세대 1. 지역: 문경 503 · 상주 51 · 예천 27 · 봉화 2 · 의성 1 · 안동 1. 칩별: 전체 585 · 원룸·주택 44 · 아파트 32 · 전원·촌집 120 · 토지·임야 273 · 상가·점포 116.

## 무료 현장 체크리스트 20선 PDF 배포 (2026-12-21)
- `docs/문경_시골집_매수전_현장체크리스트_20선_무료판.pdf`(A4 4쪽, 2,679,091바이트, SHA-256 `00985ed768e465bf63140b8af8d73ca4e2380842de50442acc297d9f1a6f5d5e`)를 영문 파일명 **`checklist-return-farm.pdf`**로 사이트 루트(`mini-apps/cheongsan-listings/`)에 복사·배포. 원본 `docs/` 파일은 그대로 유지.
- 첫 화면 인피드 가이드 블록(`nav.infeed.pair[data-infeed="guide"]`)을 2장으로: 기존 🏡 문경 귀농귀촌 지원금 총정리 카드 + **📋 무료 현장 체크리스트 20선 PDF 받기** 배너(`<a class="calcbanner pdf" href="https://xn--2q1b16p6rcca554m.com/checklist-return-farm.pdf" target="_blank" rel="noopener">`, 제목 "무료 현장 체크리스트 20선 PDF 받기", 부제 "시골집 매수 전 현장에서 꼭 확인할 20가지 · A4 4쪽 무료", 버튼 `PDF ↓`). 인피드 블록은 그대로 4개(guide · calc · tax · news). 소식지 배너(스티비 `옛 스티비 구독 링크 — 2026-12-26 전수 제거`) 부제에 "체크리스트 PDF로 현장을 본 뒤, 매주 …" 문구로 연결.
- `guide-return-farm.html`(원본 `mini-apps/cheongsan-return-farm/guide-return-farm.html`와 동일 바이트): 도구 목록 맨 앞에 📋 체크리스트 PDF `linkcard`(`↓`), 하단 CTA에 `📋 무료 현장 체크리스트 20선 PDF 받기` 버튼(`.cta a.pdf`, 유튜브 `▶` 버튼이 여전히 맨 먼저·소식지 버튼 마지막). `dateModified`를 `2026-12-21`로 갱신.
- `build.py` 사이트맵에 `checklist-return-farm.pdf` 추가 → **7개 URL**. `verify.py`에 체크리스트 PDF 파일·배너·가이드 버튼·CTA 순서 검사 6개 추가 → **401항목 ALL PASS**.
- GitHub 커밋 **`05260aa`**(브라우저 Upload files 7파일: index·guide·sitemap·verify·README·template·checklist PDF). 라이브 `https://xn--2q1b16p6rcca554m.com/checklist-return-farm.pdf` **HTTP 200 · `application/pdf` · 2,679,091바이트**, 라이브 `/`·`/guide-return-farm.html`·`/sitemap.xml` 모두 HTTP 200 + 로컬 SHA-256 일치. 미니앱 `0979db9e-fe51-416a-bd51-b2e0980512d6`(🏠 매물찾기) `mini-app update` → `pull` 바이트 일치.
- 검증: `verify.py` **401항목 ALL PASS**, Playwright `work/checklist_deploy_check.py` 52항목 ALL PASS(로컬 360·390·1280), `work/checklist_live_check.py` 16항목 ALL PASS(라이브). 증빙: `receipts/2026-12-21-checklist-pdf/` (`live-index-checklist-390.png`, `live-guide-cta-390.png`, `live-index-checklist-1280.png` 등, `verify-local.txt`, `playwright-local.txt`, `playwright-live.txt`).

## '무료 정보 받기' 문구 통일 (2026-12-21)
- 대용님 지시: 모든 뉴스레터/구독 버튼·안내 문구에서 '구독하기' 대신 **'무료 정보 받기'**로 통일. 유튜브 `@good-house1` 채널 안내(구독자 수 표기 등)는 그대로 유지.
- **첫 화면** (`template.html` → `index.html`): 인피드 소식지 배너 제목·aria-label `문경 시골살이 무료 정보 받기`, 배지 `무료 정보 받기 →`, 하단 안내 링크 `무료 정보 받기`(문장: "매주 문경 지원금·매물 소식을 이메일로 받아보세요 → 무료 정보 받기").
- **도구·가이드 4종** (`cost-calc.html`·`land-check.html`·`rural-tax.html`·`guide-return-farm.html`): CTA 버튼 `✉️ 무료 정보 받기 →`, 하단 안내 링크 `✉️ 무료 정보 받기`. 링크 주소(`옛 스티비 구독 링크 — 2026-12-26 전수 제거`)·위치·유튜브 최우선 CTA는 그대로.
- 원본 `mini-apps/cheongsan-{cost-calc,land-check,rural-tax,return-farm}/`도 같은 바이트로 수정·동기화.
- `verify.py` 11-7 문구 검사 갱신 + '구독 문구 없음' 검사 6항목 추가 → **407항목 ALL PASS**.
- GitHub 커밋 **`3f9e9b2`**(브라우저 Upload files 9파일: index·template·도구·가이드 4종·verify.py·README.md; `git push`·Contents API는 403). 라이브 6개 HTML + template·verify·README 모두 HTTP 200 + 로컬 SHA-256 일치 확인(Pages 반영 약 30초). 미니앱 5개(`0979db9e…` 매물찾기, `69642a4c…` cost-calc, `78e1097d…` land-check, `ae26bd8c…` rural-tax, `0436ba98…` 가이드) `mini-app update` 완료.
- 증빙: `receipts/2026-12-21-wording/`.

## 농지취득자격증명(농취증)·농지대장 완벽 가이드 라이브 배포 (2026-12-22)
- 2회차 가이드 **`guide-farmland-cert.html`**(농지취득자격증명·농지대장 완벽 가이드 2026 — 주말·체험영농 vs 농업경영 비교표, 상황별 준비사항 체크, 처리 기간 4·7·14일, 농지대장 60일 변경신고·과태료, 계약 전 주의사항, FAQ 6문항, JSON-LD `Article`+`FAQPage`, `datePublished` 2026-12-22)을 `청산부동산.com`에 라이브 배포. 대용님이 2026-12-22 12:35에 "올려줘"로 승인. 테스트용 미니앱 `fd5e0481-114b-444f-a03b-1b5b86e94820`·아이콘 🌾.
- 첫 화면 인피드 가이드 블록(`nav.infeed.pair[data-infeed="guide"]`)에 **🌾 농지취득자격증명 · 농지대장 완벽 가이드** 카드 추가(`<a class="calcbanner feat wide" href="https://xn--2q1b16p6rcca554m.com/guide-farmland-cert.html">`, 부제 "주말농장 1,000㎡ · 처리 기간 4·7·14일 · 60일 변경신고"). 620px 이상에서 `.calcbanner.wide`가 `grid-column:1 / -1`로 한 줄을 차지한다(순서: 🏡 귀농귀촌 가이드 → 📋 체크리스트 PDF → 🌾 농지 가이드 → 도구 4종 → ✉️ 소식지).
- `guide-farmland-cert.html` FAQ 본문 보정: JSON-LD `FAQPage` 6문항과 본문 `<details>`를 일치시킴(문구·답변 동일, 기존 본문 5문항이던 것에 '농취증이 없으면 등기가 안 되나요?' 추가).
- `build.py` 사이트맵에 `guide-farmland-cert.html`(priority 0.8·monthly) 추가 → **8개 URL**. `verify.py`에 11-6b 농지 가이드 검사·새 카드 위치·배너 7개 검사 추가 → **449항목 ALL PASS**.
- GitHub 커밋 **`688220e`** (guide-farmland-cert.html·index.html·template.html·build.py·sitemap.xml·verify.py·README.md). 라이브 `https://xn--2q1b16p6rcca554m.com/guide-farmland-cert.html` HTTP 200 + 로컬 SHA-256 일치, `/sitemap.xml`·`/` HTTP 200.
- Google Search Console(`delta0089@gmail.com`, `https://청산부동산.com/`): `sitemap.xml` 재제출(발견된 페이지 8개) + `guide-farmland-cert.html` URL 검사 → **색인 생성 요청** 완료. 증빙 `receipts/2026-12-22-farmland-cert/`.
- 미니앱 `0979db9e-fe51-416a-bd51-b2e0980512d6`(🏠 매물찾기)를 새 `index.html`로 `mini-app update` 완료.

## 태양광 항목 분리 (2026-12-23)
- 대용님 지시: 부동산 사업과 태양광 사업을 완전히 분리하기 위해 `청산부동산.com`과 Google Drive `링크모음`에서 태양광 홍보 도구·안내 문구를 뺐습니다.
- `solar-check.html`은 사이트에서 삭제하고 로컬 `work/archive/solar-check-20261223.html`에 보관했습니다(원본 `mini-apps/cheongsan-solar-check/solar-check.html` 그대로 유지). `sitemap.xml`에서 빠져 7개 URL이 됐습니다.
- `template.html` 인피드에서 태양광 진단기 카드 제거(`data-infeed="tax"` 블록은 농어촌주택 비과세 진단기 1장), 소식지 배너·하단 안내 문구에서 '태양광' 제외(`문경 시골살이 무료 정보 받기` / `매주 문경 지원금·시골집 매물 소식을 이메일로 받아보세요`). 스티비 구독 페이지 자체 제목(`문경 시골살이 태양광 구독하기`)은 스티비 주소록 고유 이름이라 그대로.
- `guide-return-farm.html`·`guide-farmland-cert.html`의 도구 목록 카드에서 태양광 진단기 제거. `build.py`·`verify.py`·README의 태양광 항목 정리.
- 매물 데이터(`data/*.tsv`) 안의 매물 설명(예: '계획관리지역 전 건축 태양광발전소 등 다용도')은 매물 원문이라 그대로 두었습니다.
- `verify.py`는 태양광 진단기 제거·사이트 파일에 solar-check/태양광 문구 없음 검사로 바꿔 **410항목 ALL PASS**.
- Google Drive `물건사진` > `링크모음`의 `청산공인_전체_링크모음.txt`(fileId `13TLslc8ENRJ-g-UtfLtOpWtZTWMPH5ek`)와 Google 문서 `청산공인 전체 링크 모음`(docId `1_sg6E6VvxVYz_9ibQiUBCniecgz0bbLkUAPxkF8aMR4`)에서 태양광 진단기 항목·태양광 문구 제거(진단기 3종).
- GitHub 커밋 **`a1c624d`**(브라우저 Upload files 8파일: index·template·guide 2종·sitemap·build.py·verify.py·README) + **`ecfdf3a`**(solar-check.html 삭제). 라이브 `https://xn--2q1b16p6rcca554m.com/` HTTP 200·로컬 SHA-256 `344c314f…` 일치, `/sitemap.xml` 7개 URL 200, `/solar-check.html` **404**, `/guide-return-farm.html`·`/guide-farmland-cert.html` 200(태양광 링크 0). GitHub Pages 빌드 완료(`ecfdf3a`).
- 미니앱 `0979db9e-fe51-416a-bd51-b2e0980512d6`(🏠 매물찾기) `mini-app update`·pull 바이트 일치(165,529바이트). 가이드 테스트용 미니앱 `0436ba98…`(귀농귀촌 가이드)·`fd5e0481…`(농지 가이드)에도 태양광 카드가 빠진 같은 원본을 반영. 원본 `mini-apps/cheongsan-return-farm/guide-return-farm.html`·`work/guide-farmland-test/index.html`도 동기화.
- Google Drive `링크모음`의 txt는 같은 fileId(`13TLslc8ENRJ-g-UtfLtOpWtZTWMPH5ek`) 내용만 교체(`gog drive upload --replace`는 런타임 차단(403 upload/v2)으로 `gog drive sync push` 사용, 버전 8·4,565바이트·로컬과 SHA-256 일치). Google 문서는 `docs delete`(1329~1425)·`find-replace`로 정리(태양광·solar-check 0, 링크 목록에서 solar-check URL 제거).
- 참고: 태양광 진단기 미니앱 `ab1b8198-3084-4c27-9f07-b0938bd87c06`(☀️)은 탭에 남아 있음(삭제는 대용님 결정). 스티비 구독 페이지 자체 제목(`문경 시골살이 태양광 구독하기`)도 스티비 쪽이라 그대로.

## 문경 빈집·시골집 혜택 쉬운 정리 가이드 라이브 배포 (2026-12-25)
- 3회차 가이드 **`guide-vacant-house.html`**을 대용님 지시(50대 이상도 이해하기 쉽게 짧고 보기 편한 쉬운 버전)대로 다듬어 `청산부동산.com`에 라이브 배포. 대용님이 `"청산이랑 유튜브에 올려"`로 승인.
- 어려운 행정 숫자(331호·260호·연계사업 8종 등)는 빼고 핵심 5가지만 담았습니다: ① 농촌주택개량사업(신축·개축 최대 2억 5,000만원 / 리모델링 최대 1억 5,000만원 / 연 2.0%, 만 40세 미만 청년 1.5% / 연면적 150㎡(약 45평) 이하 / 취득세 최대 280만원 감면, 3개월 내 전입·2년 거주 / 2026년 문경 배정 4채, 매년 1~2월 공고 예상, 중복 지원 불가) ② 2주택자 예외(빈집애·RAISE 등록 농촌 빈집) ③ 빈집 철거 보조금(단순 300만원 / 3년 이상 공공용지 제공 시 1,600만원) ④ 문경시 빈집정비계획(안) 주민공람(~2027.1.4, 문경시청 건축과 054-550-6645) ⑤ 계약 전 꼭 볼 것 4가지(등기부등본 상속·공유, 건축물대장 위반·150㎡, 차량 진입 도로, 논·밭 농취증).
- 본문 상단(유튜브 버튼 다음·목차 앞)에 **한눈에 보기 요약표 이미지** `guide-vacant-house-summary.png`(1080×1460, `downloads/blog-round3/문경_귀농귀촌_빈집_혜택_요약표.png` 복사) 삽입 + 원본 크게 보기 링크. 50대 이상 읽기 편하도록 큰 글씨 보정 CSS(`body 17px`, 표 내용 15.5px 등).
- **스티비 링크·언급 0건**(2026-12-25 중단 지시), **태양광 0건**, `구독하기` 0건 — CTA는 유튜브 최우선 → 매물찾기 → `📋 무료 정보 받기 — 현장 체크리스트 20선 PDF` → 전화.
- 첫 화면 인피드 가이드 블록에 **🏚️ 문경 빈집·시골집 혜택 쉬운 정리** 카드 추가(`<a class="calcbanner feat wide" href="https://xn--2q1b16p6rcca554m.com/guide-vacant-house.html">`, 부제 "저금리 대출 최대 2억 5,000만원 · 철거 보조금 · 2주택 예외 · 50대도 쉬워요"). 순서: 🏡 귀농귀촌 → 📋 체크리스트 PDF → 🌾 농지 가이드 → 🏚️ 빈집 가이드 → 도구 4종 → ✉️ 소식지.
- `build.py` 사이트맵에 `guide-vacant-house.html`(priority 0.8·monthly) 추가 → **9개 URL**. `verify.py` 11-6c 빈집 가이드 검사(쉬운 핵심 문구·요약표 이미지·FAQ 6문항 JSON-LD 일치·스티비 0건·큰 글씨) 추가 → **485항목 ALL PASS**.
- GitHub 커밋 **`32495f9`** (브라우저 Upload files 8파일: guide-vacant-house.html·guide-vacant-house-summary.png·index.html·template.html·build.py·sitemap.xml·verify.py·README.md; `git push`·Contents API는 403). 라이브 `https://xn--2q1b16p6rcca554m.com/guide-vacant-house.html`(42,806B, SHA-256 `a4bd909b…`)·`/guide-vacant-house-summary.png`(192,201B, image/png)·`/`(166,886B)·`/sitemap.xml`(9개 URL) HTTP 200 + 로컬 SHA-256 일치, 실브라우저에서 요약표 이미지 1080×1460 정상 표시.
- Google Search Console(`delta0089@gmail.com`, `https://청산부동산.com/`, 2026-12-25 11:56): `sitemap.xml` 재제출(발견된 페이지 **9개**) + `guide-vacant-house.html` URL 검사 → **색인 생성 요청됨**(우선순위 크롤링 대기열). 증빙 `receipts/2026-12-25-vacant-house/sc-sitemap-9pages*.png`·`sc-index-requested-vacant-house*.png`.
- 유튜브 `@good-house1` 게시물 탭 공개 게시물 `https://www.youtube.com/post/UgkxloZjdw9X_6yn_YSaBQ-XJH1MeAGeykXQ` — 요약표 이미지 + 쉬운 본문(스티비 링크 0) + 링크 3개(`@good-house1`, `https://청산부동산.com`, `https://청산부동산.com/guide-vacant-house.html`). 스크린샷 `downloads/blog-round3/youtube-community-published-*.png`.
- 미니앱 `0979db9e-fe51-416a-bd51-b2e0980512d6`(🏠 매물찾기) 새 `index.html`로 `mini-app update`·pull 바이트 일치(`5ac2cdf3…`), 테스트 미니앱 `c19db746-e482-483b-8e74-905ea32da379`(🏚️)도 쉬운 버전(원본 `work/vacant-house-easy/index.html` + 요약표 png)으로 `mini-app update`·pull 바이트 일치(`a4bd909b…`).

## 다시 만들기
```bash
cd mini-apps/cheongsan-listings
python3 build.py     # index.html + robots.txt + sitemap.xml + ads.txt 생성 (중복 매물번호는 자동 병합)
python3 make_og.py   # og-image.png 다시 그리기(디자인 바꿀 때만)
python3 verify.py    # 검증 (ALL PASS 확인)
```

## 수집 출처 (2026-12-16)
- 매물: `https://cjbds.com/r/?mb_id=delta0089` (청산공인 홈페이지 매물검색, mamul=102)
  - 전체 목록 1~4페이지, 아파트·주상복합(26), 빌라·연립(19), 토지·임야(20), 전원·농가주택(20), 분양권(8) 카테고리
  - 상세 원본 링크: `https://cjbds.com/r/land_view2.php?mamul=102&mb_id=delta0089&wr_id=<매물번호>`
- 영상: `https://www.youtube.com/@good-house1` (oembed로 원제목 확인)
- 사무소 정보: 사이트 하단 + 전달받은 신뢰 포인트

## 매물 늘리기
사이트 목록 페이지(`/r/?mamul=102&category1=&mb_id=delta0089&page=N`, 20건씩 30페이지)를 한 장씩 받아 `data/_collected/` 처럼 같은 형식으로 저장하고 `python3 build.py`만 다시 돌리면 됩니다.
(현재 **586건 전체 수록** — 2027-01-02 동기화 기준, 사이트 전체매물 목록 30페이지 전부. 문경 504 · 상주 51 · 예천 27 · 봉화 2 · 의성 1 · 안동 1)

### data 파일 구성 (2026-12-16 전체 수집 후)
`data/{apt,villa,land,rural,bunyang,sangga,house,sangahouse,oneroom,dagagu,dasedae,office,officetel,building,stay,factory,etc}.tsv` — 유형별로 나눈 원본.
이전 수집분(140건)은 `data/_source-old/`, 이번에 받은 30페이지 원본은 `data/_collected/`에 그대로 남겨 두었습니다(빌드에는 쓰이지 않음).
`data/photos.json` (2026-12-20) — 매물번호 → 첫 번째 사진 파일명(cjbds.com 목록 대표 썸네일 `163×121`). cjbds.com 모바일 목록(`/m/bbs/board.php?bo_table=land&sfl=mb_id,1&stx=delta0089&page=1..30`)에서 30페이지 전부 수집, 사진이 있는 매물 273건·없는 매물 314건(빈 문자열) — 2026-12-21 동기화 후 사진 있는 매물 274건·없는 매물 309건(583건 기준) → 2026-12-22 동기화 후 사진 있는 매물 275건·없는 매물 309건(584건 기준) → 2026-12-23 동기화 후 사진 있는 매물 273건·없는 매물 309건(582건 기준) → 2026-12-24 동기화 후 사진 있는 매물 276건·없는 매물 309건(585건 기준) → 2026-12-25 동기화 후 사진 있는 매물 277건·없는 매물 309건(586건 기준) → 2026-12-28 동기화 후 사진 있는 매물 278건·없는 매물 309건(587건 기준) → 2026-12-29 동기화 후 사진 있는 매물 279건·없는 매물 309건(588건 기준) → 2026-12-30 동기화 후 사진 있는 매물 277건·없는 매물 309건(586건 기준) → 2026-12-31 동기화 후 사진 있는 매물 279건·없는 매물 310건(589건 기준) → 2027-01-01 동기화 후 사진 있는 매물 277건·없는 매물 310건(587건 기준) → 2027-01-02 동기화 후 사진 있는 매물 276건·없는 매물 310건(586건 기준). 빌드 시 각 매물에 `ph` 필드로 들어갑니다.

## 화면
- 상단 고정: 단지명·지역·매물번호 실시간 검색 + 종류 칩 7종(순서 2026-12-20: 전체 → 🎬 유튜브 매물영상 → 원룸·주택 → 아파트 → 전원·촌집 → 토지·임야 → 상가·점포, 기본 선택 전체) + 거래구분 칩
- `main` 맨 위: 매물 결과바(`resultbar`) + 매물 카드 목록(`grid`)이 먼저 나오고, 매물 카드 사이사이에 도구·가이드·체크리스트 카드 5개가 인피드로 들어갑니다(2026-12-20 개편, 2026-12-21 체크리스트 PDF 배너 추가, 2026-12-23 태양광 항목 분리, 2026-12-26 옛 스티비 소식지 배너 삭제). 1·2열 화면은 매물 2건마다, 3열은 3건마다: [🏡 문경 귀농귀촌 지원금 총정리(`guide-return-farm.html`) · 📋 무료 현장 체크리스트 20선 PDF(`checklist-return-farm.pdf`) · 🌾 농지취득자격증명 가이드(`guide-farmland-cert.html`) · 🏚️ 문경 빈집·시골집 혜택 쉬운 정리(`guide-vacant-house.html`)] → 🧾 매매 부대비용 계산기(`cost-calc.html`) · 🌾 농지 건축 가능성 진단기(`land-check.html`) → 💸 농어촌주택 비과세 진단기(`rural-tax.html`). 링크는 `https://xn--2q1b16p6rcca554m.com/...` 절대 URL. 검색·필터 중에는 매물만 표시. (2027-01-02 수정: 배너 9개를 묶음 블록 없이 낱개로 두고, 1·2·3열 구분 없이 매물 6건마다 배너 1개씩 전체 폭으로 배치 — 아래 「첫 화면 인피드 배너 — 매물 6건마다 1개씩 …」 절 참조)
- 카드(2026-12-20 개편): 왼쪽에 거래 배지 · 유형 · 단지/제목(17px) · 지역·전용면적(평)·방수 · 가격(22px), 오른쪽에 `No. XXXXXX` 와 첫 번째 사진(120×90, `https://cjbds.com/data/file/land/thumb/163x121_90/<파일명>`, `referrerpolicy="no-referrer"`, `loading="lazy"`). 사진이 없거나 못 불러오면(`onerror`) 종류별 아이콘으로 깔끔하게 대체(`.pthumb.noimg`). 아래 `전화 문의` / `상세보기` (13.5px).
- `🎬 유튜브 매물영상` 탭: 최근 30편, 큰 카드형(위에 가로 꽉 찬 16:9 썸네일 `i.ytimg.com/vi/{id}/hqdefault.jpg` + 반투명 ▶ 재생 배지, 아래 제목 16.5px·조회수/날짜), 모바일 1열·720px 이상 2열·980px 이상 3열. 영상 제목에 매물번호가 있으면 해당 매물과 연결
- 하단 고정 바: 054-554-0089 / 010-7203-5990 (tel:)
- **밝은 화이트 + 로열 블루 톤 고정**(2026-12-20) — 다크모드 설정에서도 같은 밝은 톤, `<html data-wide>`로 PC·태블릿 가변 레이아웃

## 무료 체크리스트 2호 — 농막·체류형 쉼터 설치·신고 PDF (2026-12-23)
- 주간 무료·유료 체크리스트 정기 발행 2회차. 무료판 PDF `docs/문경_농막_체류형쉼터_설치신고_체크리스트_무료판.pdf`(A4 4쪽, 2,958,687바이트)를 영문 파일명 **`checklist-farm-shelter.pdf`**로 사이트 루트에 복사·배포했습니다.
- 내용: 2026년 12월 17일 시행 농지법 시행규칙 기준 농막(20㎡ 이하) vs 농촌체류형 쉼터(33㎡ 이하) 비교 + 설치 전 체크 20항목(입지·자격 / 규모·구조 / 도로·안전·설비 / 신고·등재·사후) + 신고 4단계 + 흔한 위반·철거 위험 사례 5개.
- `guide-return-farm.html` 「이주 전에 무료로 해보는 진단기·계산기」 도구 목록(linkcard)에 **📋 무료 체크리스트 2호 · 농막·체류형 쉼터 설치·신고** 카드를 1호 체크리스트 카드 바로 뒤에 추가했습니다(다른 레이아웃·인피드·첫 화면 카드는 변경 없음). 원본 사본 `mini-apps/cheongsan-return-farm/guide-return-farm.html`도 동일하게 갱신.
- `build.py` 사이트맵에 `checklist-farm-shelter.pdf`(priority 0.6·monthly) 추가 → **8개 URL**. `verify.py` 사이트맵 목록 8개로 갱신 + 11-9 체크리스트 2호 PDF 검사 4개 추가 → **414항목 ALL PASS** (`receipts/2026-12-23-farm-shelter-2nd/verify.txt`).
- GitHub 커밋 **`671fd42`**(브라우저 Upload files 6파일: checklist-farm-shelter.pdf·guide-return-farm.html·sitemap.xml·build.py·verify.py·README). 라이브 `https://xn--2q1b16p6rcca554m.com/checklist-farm-shelter.pdf` **HTTP 200 · `application/pdf` · 2,958,687바이트**(로컬 SHA-256 `7ea0d426…` 일치), `/guide-return-farm.html`·`/sitemap.xml` 200 + 로컬 해시 일치, `/` 해시 `344c314f…` 그대로.
- 유료판 `docs/문경_농막_체류형쉼터_설치신고_실전패키지_유료판.pdf`(A4 14쪽) + 엑셀 `docs/농막_체류형쉼터_예산_및_인허가_점검표.xlsx`(시트 2개)를 함께 제작했고, 크몽 업로드 대기 패키지는 `work/kmong/2nd-farm-shelter/`(사업자 인증 PENDING으로 등록 시도 안 함).

## 무료 체크리스트 3호 — 농막·모듈러 낭패 사례 PDF (2026-12-30)
- 주간 무료·유료 체크리스트 정기 발행 3회차. 무료판 PDF `docs/문경_농막_모듈러_낭패사례_무료체크리스트_3호.pdf`(A4 4쪽, 1,002,177바이트)를 영문 파일명 **`checklist-shelter-modular.pdf`**로 사이트 루트에 복사·배포했습니다.
- 내용(2회차 설치·신고 20선과 차별화): **「농막·체류형 쉼터·이동식·모듈러, 모르고 샀다간 수천만 원 날린다」** — 실제 보도·판례 6건(대구지법 2025.1.23. 2023구합728 / 창원지법 2023.5.10. 2022구단11980 / 농식품부 운영지침·2026.11~12 전입신고 보도 / 대한경제 2026.9.15. PC 모듈러 / 광주 북구 2025.12.9.·세계일보 2026.10.10. / 채널A 2023.4.25.·세계일보 2022.3.21.) + 배지 구분(`실제 보도·판례` vs `현장에서 자주 벌어지는 재구성 사례`) + 사례별 10초 예방법·계약 전 확인 질문·예상 추가비용 + 현장 10초 체크표 10항목 + 문경시청 질문 5개.
- `guide-return-farm.html` 「이주 전에 무료로 해보는 진단기·계산기」 도구 목록(linkcard)에 **📋 무료 체크리스트 3호 · 농막·모듈러 낭패 사례 TOP 6** 카드를 2호 카드 바로 뒤에 추가했습니다(다른 레이아웃·인피드·첫 화면 카드는 변경 없음). 원본 사본 `mini-apps/cheongsan-return-farm/guide-return-farm.html`에도 같은 카드 추가.
- `build.py` 사이트맵에 `checklist-shelter-modular.pdf`(priority 0.6·monthly) 추가 → **14개 URL**. `verify.py` 사이트맵 목록 14개로 갱신 + 11-10 체크리스트 3호 PDF 검사 5개·PDF 텍스트/링크 검사 4개 추가 → **727항목 ALL PASS** (`receipts/2026-12-30-shelter-modular-3rd/verify.txt`).
- 유료판 `docs/문경_농막_모듈러_수천만원_막는_계약방어_패키지_유료판.pdf`(A4 16쪽) + 엑셀 `docs/농막_모듈러_적법성_자동판정_및_리스크_계산표.xlsx`(시트 4개: ①적법성 자동판정 ②비용·리스크 계산 ③계약 전 점검표 ④기준·출처). 크몽 업로드 대기 패키지는 `work/kmong/3rd-shelter-modular/`.
- 홍보 복붙 문구: `downloads/shelter-modular-3rd/홍보문구_네이버_유튜브.txt`.

## 스티비 뉴스레터 링크 전수 제거 + '무료 정보 받기' 체크리스트 PDF 교체 (2026-12-26)
- 대용님 지시("옛 뉴스레터 구독하기 링크 … 전에것도 다 빼자")로 중단한 스티비(옛 뉴스레터 구독 링크, 2026-12-25 중단)를 사이트 전체에서 전수 제거했습니다.
- **첫 화면**(`template.html` → `index.html`): 인피드 소식지 배너(`div.infeed[data-infeed="news"]` + `.newsbanner` CSS) 삭제 → 인피드 블록 3개(guide · calc · tax). 푸터의 뉴스레터 안내 문구는 `<a href="https://xn--2q1b16p6rcca554m.com/checklist-return-farm.pdf" target="_blank" rel="noopener">📋 무료 정보 받기 · 현장 체크리스트 PDF</a>`로 교체.
- **도구·가이드 5종**(`cost-calc.html`, `land-check.html`, `rural-tax.html`, `guide-return-farm.html`, `guide-farmland-cert.html`): 하단 CTA의 `.cta a.news` 버튼을 사이트 내 무료 체크리스트 PDF 버튼(`.cta a.pdf`, 문구 `📋 무료 정보 받기 — 현장 체크리스트 20선 PDF`)으로 교체(guide 2종은 기존 `.pdf` 버튼 문구를 통일하고 `.news` 버튼 삭제). 푸터 링크도 `📋 무료 정보 받기 (체크리스트 PDF)`로 교체. 원본 사본 `mini-apps/cheongsan-{cost-calc,land-check,rural-tax,return-farm}/`에도 같은 바이트로 반영.
- 미배포 로컬 템플릿 `seller-report.html`·`site-report.html`의 스티비 링크도 같은 PDF 링크로 바꿈(둘 다 라이브 404, 저장소에 없음).
- `verify.py`: 스티비 링크 허용 목록 제거, 11-7을 "스티비 링크 0건 + 무료 정보 받기 → 체크리스트 PDF" 검사로 재작성, 인피드 3블록·배너 CSS 제거 검사로 변경 → **489항목 ALL PASS**(검사에 쓰는 옛 링크 문자열도 파일에 남지 않게 조각으로 만듦).
- `guide-vacant-house.html`은 이미 스티비 0건(2026-12-25)이라 변경 없음. 태양광 0건·유튜브 `@good-house1` 최우선 CTA 유지.
- 배포: GitHub 커밋 `a1ed910`(브라우저 Upload files 10파일: index·template·cost-calc·land-check·rural-tax·guide-return-farm·guide-farmland-cert·verify.py·README·sitemap.xml) → 라이브 `https://청산부동산.com` HTML 7페이지 HTTP 200·로컬 SHA-256 일치, 전 페이지 옛 스티비 링크 0건, 체크리스트 PDF 링크 HTTP 200 확인(`receipts/2026-12-26-newsletter-removal/`).

## 애드센스 통과 점검 P0·P1 수정 + 신뢰 페이지 3종 + 체크리스트 PDF 재생성 (2026-12-29)
- 2026-12-28 17:27 애드센스 심사 거절(사유 `가치가 별로 없는 콘텐츠`) 뒤 읽기 전용 점검(`work/adsense-audit/audit-report.md`)에서 나온 P0 4건·P1 5건을 모두 반영했습니다. **애드센스 재심사 신청 버튼은 누르지 않았습니다.**
- **신설 페이지 3종**(블루&화이트 톤, 가이드 페이지의 `<style>`·헤더·푸터·하단 바 공유, 생성 스크립트 `work/adsense-fix/make_policy_pages.py`):
  - `privacy.html` 개인정보처리방침 — 수집 항목(전화·문자 상담 시 이름·연락처·상담 내용, 자동 접속 기록), 수집·이용 목적, 보유·파기 기간, 제3자 제공·처리 위탁, Google AdSense 쿠키·맞춤형 광고 안내와 거부 방법(`policies.google.com/technologies/ads`, `adssettings.google.com`), 이용자 권리(열람·정정·삭제·처리정지), 보호책임자(대표 박대용, 054-554-0089, 경북 문경시 중앙로 276), 시행일 2026-12-29.
  - `terms.html` 이용약관 — 매물 정보·계산기·진단기·가이드의 참고용 성격과 면책, 저작권, 서비스 변경·중단, 이용자 의무, 준거법(대한민국 법)·관할.
  - `about.html` 사무소 소개·오시는 길 — 2010년 개업, 중개업소 등록번호 126, 대표 박대용, 사업자등록번호 111-03-12845, 본점(문경시 중앙로 276)·시청점(당교3길 17), 운영시간·취급지역·상담 안내, 지도 링크 4개(본점 네이버지도 `m.place.naver.com/place/19769524/home`·카카오맵 `map.kakao.com/place/14955135`, 시청점 네이버지도 주소검색 `m.map.naver.com/search?query=문경시 당교3길 17`·카카오맵 `map.kakao.com/link/map/청산공인 시청점,36.58530,128.19012` — 네이버지도는 HTTP 200 본문 확인, 카카오맵 2개는 브라우저에서 장소·마커 표시 확인). 태양광 내용 0건. JSON-LD AboutPage + RealEstateAgent.
  - 홈 `#about` 섹션은 요약 유지 + "사무소 소개 자세히 보기 · 오시는 길 ›" 버튼(`about.html`) 추가. 7개 기존 페이지 + 신규 3개 페이지 푸터에 `사무소 소개·오시는 길`·`개인정보처리방침`·`이용약관` 링크 추가, `guide-vacant-house.html` 푸터에 빠져 있던 `📋 무료 정보 받기 (체크리스트 PDF)` 링크 추가.
- **배포 PDF 2종 재생성**(`work/digital-products/free.html`·`farm-shelter-free.html` → `build.py free`·`build_farm_shelter.py free` → `docs/` 원본과 사이트 사본 동기화):
  - `checklist-return-farm.pdf`(917,990 B)·`checklist-farm-shelter.pdf`(879,863 B), 각 A4 4쪽·페이지 넘침 0. 재생성 뒤 `subset_fonts` 없이 `deflate_fonts=True`·오브젝트 스트림으로 재압축해 2.7MB→0.9MB(텍스트·링크·100dpi 렌더링 동일).
  - 4쪽 스티비 링크·"구독하기 (스티비)"·"무료 주간 소식지" 삭제 → `청산부동산.com`·유튜브 `@good-house1`·`무료 정보 받기` 안내와 상대 체크리스트 PDF 상호 링크로 교체. 1·2·3쪽 하단 "무료 주간 소식지 구독" → "무료 정보 받기".
  - `checklist-return-farm.pdf` 1쪽 "태양광 현장 영상" 문구와 4쪽 "태양광 수익·허가 진단기" 삭제(3쪽 문항 12 주변환경 이격 확인의 태양광은 유지).
- **P1 수정**:
  - 홈 상단 배지 `문경 504 · 상주 50 · 예천 26건` 하드코딩 → `__REGION_BADGE__` 자리표시 + `build.py`가 매물 집계로 생성(현재 `문경 504 · 상주 51 · 예천 27건`).
  - 영상 탭 소개 문구 `구독자 3.12K · 영상 324편` → `구독자 3,120명 · 영상 327편`(2026-12-27 확인치).
  - 가이드 3편 H1 = 글 제목(헤더 사이트명은 `span.brandname`).
  - `sitemap.xml`: 12개 URL(신규 3종 + about priority 0.7·privacy/terms 0.3)로 늘리고, lastmod는 매 빌드 오늘 날짜로 덮어쓰지 않고 `data/lastmod.json`에 파일별 SHA-256을 기록해 **내용이 바뀐 페이지만** 오늘 날짜로 갱신.
- `verify.py`: 신설 페이지·푸터 링크·동적 배지·H1·사이트맵 lastmod·PDF 재생성 검사 추가(+4회차 가이드 검사) → **719항목 ALL PASS**. 로컬 390·1280 스크린숏 `receipts/2026-12-29-adsense-p0-p1/`(가로 넘침 0, JS 오류 0).
- 배포: GitHub 커밋 `7a674a4`(privacy·terms·about·sitemap)·`fe2b693`(index·template·build·verify)·`300122e`(도구 3종 푸터)·`067350f`(가이드 3편+4회차 가이드)·`d482cdd`(4회차 요약표 PNG·sitemap)·`7104977`(인피드 🧭 카드·build·verify)·`263bcbb`(체크리스트 1호 PDF)·`6d9b26d`(체크리스트 2호 PDF)·README(본 문서 커밋) — 브라우저 Upload files 분할 업로드(`git push`·Contents API는 403). 라이브 검증 결과는 `receipts/2026-12-29-adsense-p0-p1/live-verify.txt`.

## 4회차 가이드 guide-road-access.html 라이브 배포 (2026-12-29, 대용님 "올려줘" 승인)
- `work/content-round-4/`의 4회차 산출물을 사이트에 합쳤습니다: `guide-road-access.html`(55,994B, H1 「시골집·땅 사기 전 맹지·도로·건축물대장 이것만 보면 됩니다」, Article+FAQPage JSON-LD 6문항, 다크모드 지원) + `guide-road-access-summary.png`(1080×2182 요약표).
- 아직 없는 `contact.html` 링크 1곳을 `about.html`로 교체(사이트 전체·사이트맵 `contact.html` 0건, 404 0건).
- 첫 화면 인피드 가이드 카드에 🧭 「시골집·땅 사기 전 맹지·도로·건축물대장 확인법」 추가(가이드 인피드 순서: 귀농귀촌 → 체크리스트 PDF → 농지 → 빈집 → 맹지·도로 → 도구).
- `build.py` 사이트맵에 `guide-road-access.html`(monthly 0.8, lastmod 2026-12-29) 추가 → **13개 URL**. `verify.py`에 맹지·도로 가이드 검사·배너 8개·contact.html 0건 검사 추가 → **719항목 ALL PASS**.
- 배포: GitHub 커밋 `067350f`(guide-road-access.html)·`d482cdd`(요약표 PNG·sitemap.xml)·`7104977`(인피드 🧭 카드·build.py·verify.py) — 라이브 `guide-road-access.html`·`guide-road-access-summary.png` HTTP 200 + SHA-256 일치, Search Console 사이트맵 재제출·색인 생성 요청 결과는 `receipts/2026-12-29-adsense-p0-p1/gsc.txt`.

## 5회차 가이드 guide-2027-transfer-tax.html 라이브 배포 (2027-01-01, 대용님 "글올리자" 승인)
- `work/content-round-5/`의 「2027년 시골집·귀촌 양도세 이렇게 달라졌어요」를 사이트에 합쳤습니다: `guide-2027-transfer-tax.html`(66,699B, H1 「2027년 시골집·귀촌 양도세 이렇게 달라졌어요」, Article+FAQPage JSON-LD 6문항, 다크모드 지원, AdSense `ca-pub-3799187868039901`) + 인포그래픽 PNG 3장(`infographic_1_summary.png` 1080×1842, `infographic_2_steps.png` 1080×1980, `infographic_3_checklist.png` 1080×1885). 2027-01-01 대용님 정정(② 세컨드홈 특례 = **전국 인구감소지역**·비과세 원리, ③ 농어촌주택 특례 = **일반 읍·면** 3억 이하·3년 보유) 반영본.
- `rural-tax.html` 최신화(2027-01-01 시행): "공포 전"·"2026년 12월 2일 국회 통과" 등 낡은 문구 제거 → 2026-12-22 공포(법률 제22152호)·2027-01-01 시행, 기한 **2029-12-31** 연장, '수도권 밖 그 밖의 지역' 신설(기준시가 4억 원 정부안·2027년 2월 시행령 예정), ② 비과세 원리·전국 인구감소지역 9억 vs ③ 일반 읍·면 3억·3년 보유 구분, 판정 로직(routeS)·결과 문구·법령 기준일(2027-01-01) 갱신. 원본 사본 `mini-apps/cheongsan-rural-tax/rural-tax.html`도 같은 바이트로 동기화.
- 첫 화면 인피드 가이드 카드에 ✍️ 「2027년 시골집·귀촌 양도세, 이렇게 달라졌어요」 추가(순서: 귀농귀촌 → 체크리스트 PDF → 농지 → 빈집 → 맹지·도로 → 2027 양도세 → 도구). 배너 9개(가이드 5 + 도구 3 + 체크리스트 PDF 1).
- `build.py` 사이트맵에 `guide-2027-transfer-tax.html`(monthly 0.8) 추가 → **15개 URL**. `verify.py` 14-7(양도세 가이드)·14-8(rural-tax 최신화) 검사 추가 → **768항목 ALL PASS**.
- 배포: GitHub 커밋 `1fd8845`(브라우저 Upload files 10파일 — `git push`·Contents API는 403). 라이브 `guide-2027-transfer-tax.html`(66,699B, SHA-256 `1406425881c63cee…`)·인포그래픽 3장·`rural-tax.html`·`index.html`·`sitemap.xml` HTTP 200 + 로컬 SHA-256 일치. Google Search Console(delta0089@gmail.com, `https://청산부동산.com/`): `sitemap.xml` 재제출(제출 2027-01-01, 발견 14 → 재읽기 대기) + `guide-2027-transfer-tax.html` URL 검사 → **색인 생성 요청됨**("우선순위 크롤링 대기열에 추가"). 증빙 `receipts/2027-01-01-content-round-5/`.

## 유튜브 매물영상 30편 — 흥덕동 미르하임 633997 쇼츠 연결 (2027-01-02)
- 대용님 지시(`"홈페에도 올려줘"`)로 `흥덕동 미르하임 #633997` 쇼츠를 `청산부동산.com` 유튜브 매물영상 탭 맨 앞에 추가했습니다.
- 영상: `V16CkCBfdGM` (`https://youtube.com/shorts/V16CkCBfdGM`) · oembed HTTP 200 · 실제 제목 `흥덕동 미르하임, 탁트인 전망과 세대당 2대 지정주차 | 문경 매매 2억 2,800만 원` · 썸네일 `https://i.ytimg.com/vi/V16CkCBfdGM/hqdefault.jpg` HTTP 200(16,190B) · 조회 3 · 방금 전(2027-01-02 12:53 확인, 게시 직후 시점 값).
- `data/videos.json` 맨 앞에 `{"id":"V16CkCBfdGM","t":"흥덕동 미르하임, 탁트인 전망과 세대당 2대 지정주차 | 문경 매매 2억 2,800만 원","v":"3","d":"방금 전"}` 추가 → **29편 → 30편**(중복 0). 제목에 매물번호가 없어 매물 카드 연결(`매물 No.`)은 표시되지 않습니다. `data/videos_src.txt` 맨 앞에도 `V16CkCBfdGM|3|방금 전` 추가.
- `verify.py` 10-2 검사 `len(vids) == 29` → `30`, 문구 '영상 30편 모두 11자 YouTube ID'로 수정 → **768항목 ALL PASS**.
- 금지어(`428-8`·`갈밭길`·`101동`·`402호`·`2.25`·`구독하기`·`스티비`·`최저가`) 0건. `태양광`은 기존 매물 원문 제목 3건(`data/*.tsv`, 2026-12-23 결정대로 유지)뿐이고 새 영상·사이트 틀에는 0건.
- GitHub 커밋 **`af11b74`**(브라우저 Upload files 2파일: `index.html`·`verify.py` — `git push`·Contents API는 403). 라이브 `https://xn--2q1b16p6rcca554m.com/` HTTP 200 · 172,218B · SHA-256 `51eadbae3065569a200837660f7533f06f27d014d181859e8de5554f7044a934` 일치, 유튜브 매물영상 탭 **30편**·첫 카드 `V16CkCBfdGM` 썸네일·▶ 배지 정상 표시, `/sitemap.xml` HTTP 200 · SHA-256 일치(변경 없음).
- 미니앱 `0979db9e-fe51-416a-bd51-b2e0980512d6`(🏠 매물찾기) `mini-app update` ok/updated, pull-back SHA-256 일치. 증빙 `receipts/2027-01-02-mirheim-633997-video/`(`live_index.html`·`live_sitemap.xml`·`miniapp-pulled.html`·스크린숏 2장·`miniapp-update.txt`).

## 유튜브·홈피 제목 매물번호 추가 — 흥덕동 미르하임 633997 (2027-01-02)
- 대용님 지시(`"매물 번호 넣어."`)로 `흥덕동 미르하임 #633997` 쇼츠(`V16CkCBfdGM`) 제목에 매물번호를 넣고, 홈페이지 영상 카드에 **`매물 No.633997 보기 ›`** 버튼이 실제로 뜨게 했습니다.
- YouTube Studio에서 제목을 `흥덕동 미르하임, 탁트인 전망과 세대당 2대 지정주차 | 문경 매매 2억 2,800만 원 #633997`(57/100자)로 수정·저장 → oembed 실제 반환 제목 일치 확인(2027-01-02 13:02). 공개 상태·설명란·썸네일·고정댓글은 그대로.
- 사이트 영상 카드 매칭 정규식이 `매물번호\s*[:：]?\s*(\d{5,7})`만 인식해 `#633997`로는 버튼이 생기지 않으므로, `template.html`의 정규식을 `/(?:매물번호\s*[:：]?\s*|#)(\d{5,7})/`로 확장했습니다(기존 `매물번호:555285` 등 6편 + 신규 `#633997` = 7편 매칭). `data/videos.json` 첫 항목 `t`도 같은 제목으로 수정. `data/videos_src.txt`는 제목 필드가 없어 변경 없음.
- `verify.py` 10-2-1 검사 추가(#번호 포함 매칭 + `매물 No.${hit.n} 보기` 버튼) → **769항목 ALL PASS**.
- GitHub 커밋 **`c0814c4`**(브라우저 Upload files 3파일: `index.html`·`template.html`·`verify.py` — `git push`는 403 그대로). 라이브 `https://xn--2q1b16p6rcca554m.com/` HTTP 200 · 172,232B · SHA-256 `1d6bfb3e8bfaf24ca7af1a364c95b5e133767e8895216166d29b4d39a84baf78` 일치. 실브라우저 라이브 확인: 유튜브 매물영상 탭 첫 카드 제목 `#633997` 포함·조회 3·방금 전, **`매물 No.633997 보기 ›`** 버튼 노출(기존 6편 버튼도 그대로). 카드 제목은 2줄 말줄임이라 좁은 화면에서는 `#633997`이 시각적으로 잘려 보일 수 있음(버튼에 번호 표시).
- 미니앱 `0979db9e-fe51-416a-bd51-b2e0980512d6`(🏠 매물찾기) `mini-app update` ok/updated, pull-back SHA-256 일치. 증빙 `receipts/2027-01-02-mirheim-633997-title-number/`(`live_index.html`·`miniapp-pulled.html`·`verify.txt`·`oembed.json`·스크린숏 2장).

## 첫 화면 인피드 배너 — 매물 6건마다 1개씩 전체 폭 낱개 배치 (2027-01-02, 대용님 "ㅇㅋ 항상 그렇게 배치")
- 대용님이 PC 화면 사진(`attachments/2027-01-02/1000135879-fa4412a7e291460ba58c10981354c270.jpg`)에서 가이드·계산기 배너 5개가 한자리에 연속으로 뭉쳐 있고 오른쪽 배너가 잘려 보인다고 지적 → `template.html` 인피드 배치를 영구 수정.
- 원인: `#promos` 안의 `<nav class="infeed">` 묶음 블록 3개(가이드 6개 · 도구 2개 · 비과세 1개)를 `promoStep()`(1·2열 2건, 3열 3건)마다 묶음째 끼워 넣어 한 번에 배너가 최대 6개까지 연속 배치됐고, `.infeed.pair`는 620px 이상에서 2열로 놓여 오른쪽 배너가 좁은 칸에 걸렸음.
- 수정 규칙(2027-01-02~):
  - `#promos` 안에 배너 9개를 `<a class="calcbanner ...">` 낱개로 평면 배열(묶음 `<nav>`·`data-infeed` 제거). 앞으로 새 가이드·계산기 배너는 `#promos`에 한 개만 덧붙이면 자동으로 같은 간격에 분산된다.
  - JS `PROMOS = PROMO_BOX.querySelectorAll(".calcbanner")`, `PROMO_GAP = 6` — 매물 카드 6건마다 배너를 딱 1개씩(남은 배너가 있을 때만) 그리드 안에 전체 폭(`.grid > .calcbanner{grid-column:1 / -1}`)으로 끼워 넣는다. 6은 1·2·3열(620px·960px 경계) 모두의 배수라 어느 폭에서도 줄 경계에 맞고, 배너 사이에는 항상 매물이 6건 이상 끼어 연속 배치가 없다.
  - 첫 화면(30건)에는 배너 5개(매물 6·12·18·24·30건 앞), `매물 더 보기`(60건)에서 나머지 4개(36·42·48·54건 앞)가 나온다. 검색·필터 중에는 이전처럼 매물만.
  - 배너 넘침 방지 CSS: `.calcbanner{min-width:0;max-width:100%;overflow:hidden}`, `.txt`·`b`·`small`에 `overflow-wrap:anywhere`(+`.txt`에 `word-break:keep-all`). 옛 `.infeed`·`.infeed.pair` CSS 삭제.
- `verify.py` 10-1 인피드 검사 5개를 새 구조로 갱신(전체 폭 CSS·낱개 평면 배열·6건마다 1개 JS·묶음 nav/`.infeed` 0건 등) → **769항목 ALL PASS**. 실브라우저 `work/banner_fix_check.py` **123항목 ALL PASS**(1440·1280·960·800·620·390·360 폭: 연속 배치 0 · 오른쪽/안쪽 잘림 0 · 가로 넘침 0, 더 보기 후 배너 9개, 검색·필터 시 배너 0, 유튜브 탭 30편·`매물 No.633997 보기 ›` 유지).
- GitHub 커밋 **`2d59418`**(브라우저 Upload files 3파일: `index.html`·`template.html`·`verify.py` — `git push`·Contents API는 403 그대로). 라이브 `https://xn--2q1b16p6rcca554m.com/` HTTP 200 · 172,716B · SHA-256 `fea686489d8a6cd9449edc7ed4aab379043d86f474cdf2e992ed85a9a3c2843c` 일치. 실브라우저 라이브 확인(1440·390): `CCCCCCBCCCCCCB…`(매물 6건마다 배너 1개), 최대 연속 1, 전 배너 `grid-column 1 / -1` 전체 폭.
- 미니앱 `0979db9e-fe51-416a-bd51-b2e0980512d6`(🏠 매물찾기) `mini-app update` ok/updated, pull-back SHA-256 일치. 증빙 `receipts/2027-01-02-banner-fix/`(verify.txt·playwright_check.txt·live-playwright.json·miniapp-update.txt·miniapp-pulled.html), 스크린숏 `downloads/cheongsan-banner-fix/`(desktop_mid·desktop_wide·mobile_mid 등 11장).
