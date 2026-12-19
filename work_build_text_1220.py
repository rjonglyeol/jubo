# -*- coding: utf-8 -*-
"""2026-12-20 텍스트 웹 주보 — draft-1220 → 메인(index.html, text/index.html)"""
import re, os, shutil, datetime

BASE = os.path.dirname(os.path.abspath(__file__))
d = open(os.path.join(BASE, "draft-1220/index.html"), encoding="utf-8").read()

# 0) 아카이브(12-13) 먼저 저장
os.makedirs(os.path.join(BASE, "assets/archives/2026-12-13"), exist_ok=True)
if os.path.exists(os.path.join(BASE, "index.html")):
    shutil.copy2(os.path.join(BASE, "index.html"), os.path.join(BASE, "assets/archives/2026-12-13/index.html"))

def rep(old, new, label):
    global d
    if old not in d:
        raise SystemExit("NOT FOUND: " + label)
    d = d.replace(old, new, 1)

# 1) 제목/링크
d = d.replace("<title>광양사랑의교회 주보 · 2026년 12월 20일 (시안)</title>",
              "<title>광양사랑의교회 주보 · 2026년 12월 20일</title>")
d = d.replace('<a class="mode-link" href="../">지난 주보 보기</a>',
              '<a class="mode-link" href="cards/">카드 이미지 보기</a>')

# 2) 찬송 20장 → 예배합니다 스타일 악보 + 256장 2절 · 104장 새 섹션
old_h20 = '''  <!-- 4. 찬송 20장 악보 -->
  <section class="img-card score-wide has-wmk" id="hymn20" data-page="4">
    <div class="img-cap">
      <div class="card-ey">HYMN 20 · 대림절 넷째 주일</div>
      <h2>찬송 · 큰 영광 중에 계신 주</h2>
      <p>새찬송가 20장 · 다함께</p>
    </div>
    <div class="score-body">
      <img class="score-sheet" src="assets/scores/score_hymn20.png" alt="새찬송가 20장 큰 영광 중에 계신 주 악보" loading="lazy">
      <div class="score-meta"><span>찬송</span><span>새찬송가 20장</span></div>
    </div>
  </section>'''
new_h20 = '''  <!-- 4. 찬송 20장 악보 -->
  <section class="img-card score-wide" id="hymn20" data-page="4">
    <div class="img-cap">
      <div class="card-ey">HYMN 20 · 대림절 넷째 주일</div>
      <h2>찬송 · 큰 영광 중에 계신 주</h2>
      <p>새찬송가 20장 · 다함께</p>
    </div>
    <img class="full" src="assets/scores/score_hymn20.png" alt="새찬송가 20장 큰 영광 중에 계신 주 악보" loading="lazy">
  </section>

  <!-- 5. 영광의 찬송 256장 2절 악보 -->
  <section class="img-card score-wide" id="hymn256" data-page="5">
    <div class="img-cap">
      <div class="card-ey">GLORY HYMN · 새찬송가 256장 2절</div>
      <h2>영광의 찬송 · 나의 죄 모두 지신 주님</h2>
      <p>새찬송가 256장 2절 · 다함께</p>
    </div>
    <img class="full" src="assets/scores/score_hymn256_2jeol.png" alt="새찬송가 256장 나의 죄 모두 지신 주님 2절 악보" loading="lazy">
  </section>

  <!-- 6. 찬송 104장 악보 -->
  <section class="img-card score-wide" id="hymn104" data-page="6">
    <div class="img-cap">
      <div class="card-ey">HYMN 104 · 대림절 넷째 주일</div>
      <h2>찬송 · 곧 오소서, 임마누엘</h2>
      <p>새찬송가 104장 · 다함께</p>
    </div>
    <img class="full" src="assets/scores/score_hymn104.png" alt="새찬송가 104장 곧 오소서 임마누엘 악보" loading="lazy">
  </section>'''
rep(old_h20, new_h20, "hymn20 section")

# 3) 설교 후 찬송
old_as = '''  <!-- 7. 설교 후 찬송 악보 (주 품에 품으소서 · 지난주 악보 그대로) -->
  <section class="img-card score-wide has-wmk" id="after-sermon" data-page="7">
    <div class="img-cap">
      <div class="card-ey">CLOSING HYMN · 설교 후 찬송</div>
      <h2>설교 후 찬송 · 주 품에 품으소서</h2>
      <p>주 품에 품으소서 · 다함께</p>
    </div>
    <div class="score-body">
      <img class="score-sheet" src="assets/scores/score_01_still.png" alt="주 품에 품으소서 악보" loading="lazy">
      <div class="score-meta"><span>설교 후 찬송</span><span>C Key · Reuben Morgan</span></div>
      <div class="score-med">지치고 낙심한 자에게 새 힘을 주시는 하나님을 신뢰하며, 그분의 품에서 안식을 누리는 자녀가 되어 주님을 찬양하겠습니다.</div>
    </div>
  </section>'''
new_as = '''  <!-- 9. 설교 후 찬송 악보 (주 품에 품으소서) -->
  <section class="img-card score-wide" id="after-sermon" data-page="9">
    <div class="img-cap">
      <div class="card-ey">CLOSING HYMN · 설교 후 찬송</div>
      <h2>설교 후 찬송 · 주 품에 품으소서</h2>
      <p>주 품에 품으소서 · 다함께</p>
    </div>
    <img class="full" src="assets/scores/score_still.png" alt="주 품에 품으소서 악보" loading="lazy">
  </section>'''
rep(old_as, new_as, "after-sermon section")

# 4) 재정 페이지 — 최신 조회값 (jubo_week.php, 2026-12-19 재조회: 이월 1,560,230 / 수입 1,600,000 / 지출 1,140,000 / 잔액 2,020,230)
old_fin = re.search(r'  <section class="card" id="finance-week"[^>]*>.*?</section>\n', d, re.S)
assert old_fin, "finance section not found"
new_fin = '''  <section class="card" id="finance-week" data-page="17"><div class="card-head"><div class="card-ey">WEEKLY FINANCE</div><h2>이번 주 헌금 · 지출</h2><p class="sub">12월 셋째 주 · 12.13(주일) 13:00 ~ 12.20(주일) 13:00 기준</p></div><div style="position:relative;z-index:3"><div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:0 0 14px"><div style="background:#fbf9fd;border:1px solid var(--line,#e6ddf2);border-radius:12px;padding:9px 11px"><div style="font-size:.78em;color:var(--muted,#685d77)">지난 이월</div><b style="font-size:1.12em">1,560,230원</b></div><div style="background:#fbf9fd;border:1px solid var(--line,#e6ddf2);border-radius:12px;padding:9px 11px"><div style="font-size:.78em;color:var(--muted,#685d77)">이번 주 수입</div><b style="font-size:1.12em;color:#2e7d4f">1,600,000원</b></div><div style="background:#fbf9fd;border:1px solid var(--line,#e6ddf2);border-radius:12px;padding:9px 11px"><div style="font-size:.78em;color:var(--muted,#685d77)">이번 주 지출</div><b style="font-size:1.12em;color:#b4553c">1,140,000원</b></div><div style="background:#fbf9fd;border:1px solid var(--line,#e6ddf2);border-radius:12px;padding:9px 11px;background:var(--gold-soft,#f7eed9)"><div style="font-size:.78em;color:var(--muted,#685d77)">잔액</div><b style="font-size:1.12em">2,020,230원</b></div></div><div style="font-weight:800;color:var(--deep,#3b2160);margin:0 0 4px;font-size:.95em">수입</div><table style="width:100%;border-collapse:collapse;font-size:.92em;margin:0 0 12px"><tr><td style="padding:6px 0;border-bottom:1px dashed var(--line,#e6ddf2)">십일조</td><td style="padding:6px 0;border-bottom:1px dashed var(--line,#e6ddf2);text-align:right;white-space:nowrap;vertical-align:top;font-weight:700;color:#2e7d4f">700,000원</td></tr><tr><td style="padding:6px 0;border-bottom:1px dashed var(--line,#e6ddf2)">주일헌금</td><td style="padding:6px 0;border-bottom:1px dashed var(--line,#e6ddf2);text-align:right;white-space:nowrap;vertical-align:top;font-weight:700;color:#2e7d4f">350,000원</td></tr><tr><td style="padding:6px 0;border-bottom:1px dashed var(--line,#e6ddf2)">선교헌금</td><td style="padding:6px 0;border-bottom:1px dashed var(--line,#e6ddf2);text-align:right;white-space:nowrap;vertical-align:top;font-weight:700;color:#2e7d4f">550,000원</td></tr></table><div style="font-weight:800;color:var(--deep,#3b2160);margin:0 0 4px;font-size:.95em">지출</div><table style="width:100%;border-collapse:collapse;font-size:.92em;margin:0 0 12px"><tr><td style="padding:6px 0;border-bottom:1px dashed var(--line,#e6ddf2)">선교비</td><td style="padding:6px 0;border-bottom:1px dashed var(--line,#e6ddf2);text-align:right;white-space:nowrap;vertical-align:top;font-weight:700;color:#b4553c">650,000원</td></tr><tr><td style="padding:6px 0;border-bottom:1px dashed var(--line,#e6ddf2)">사역비</td><td style="padding:6px 0;border-bottom:1px dashed var(--line,#e6ddf2);text-align:right;white-space:nowrap;vertical-align:top;font-weight:700;color:#b4553c">166,000원</td></tr><tr><td style="padding:6px 0;border-bottom:1px dashed var(--line,#e6ddf2)">부식비</td><td style="padding:6px 0;border-bottom:1px dashed var(--line,#e6ddf2);text-align:right;white-space:nowrap;vertical-align:top;font-weight:700;color:#b4553c">324,000원</td></tr></table><div style="font-size:.84em;color:var(--muted,#685d77);border-top:1px solid var(--line,#e6ddf2);padding-top:9px;line-height:1.7"><b style="color:var(--ink,#241c30)">2027회기 누계</b> · 수입 3,040,000원 (예산의 5%) · 지출 1,570,000원 (예산의 2%)<br>자세한 내용은 아래 버튼으로 확인하실 수 있습니다.</div><a class="fin-btn" href="https://smileman.info/xe/finance/index.php?p=login" target="_blank" rel="noopener">상세내역 보기 (로그인)<span class="fin-ar">→</span></a><p class="fin-note">성도 로그인 후 열람 · 교회 홈페이지 「교회 재정」</p></div></section>
'''
d = d[:old_fin.start()] + new_fin + d[old_fin.end():]

# 5) data-page 번호 순서대로 다시 매기기
cnt = 0
def renum(m):
    global cnt
    cnt += 1
    return m.group(0).replace(m.group(1), f'data-page="{cnt}"', 1)
d = re.sub(r'data-page="(\d+)"', lambda m: (lambda c: f'data-page="{c}"')(None) if False else m.group(0), d, count=0)
# proper renumber:
cnt = 0
def renum2(m):
    global cnt
    cnt += 1
    return f'data-page="{cnt}"'
d = re.sub(r'data-page="\d+"', renum2, d)
print("total sections:", cnt)

# 6) 주석의 옛 번호 정리 (선택) — 남은 '시안' 문자열 확인
print("남은 '시안' 횟수:", d.count("시안"))
open(os.path.join(BASE, "index.html"), "w", encoding="utf-8").write(d)
os.makedirs(os.path.join(BASE, "text"), exist_ok=True)
open(os.path.join(BASE, "text/index.html"), "w", encoding="utf-8").write(d)
print("written index.html", len(d))
