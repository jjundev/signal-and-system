#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
render_html.py — 신호및시스템 lecture-note 정리노트 HTML 읽기 뷰 변환기

.md(정본) → .html(파생 읽기 뷰) 기계 변환. 같은 폴더·같은 basename으로 출력.
- 헤더 ID = GitHub-slug (소문자·구두점 제거·공백→하이픈·한글 보존, 수식은 ID에서 제외, 중복 -1/-2)
- intra-doc 앵커 재연결: [§N.M …](#…) 링크를 라벨의 §N.M 번호로 해당 헤더 ID에 다시 연결
- 노트→노트 링크: …정리노트.md(#앵커)? → .html(#앵커)?  (.pdf · interactive/*.html 미변경)
- 수식 보호: 코드펜스·인라인코드 바깥의 $$…$$ / $…$ 를 placeholder로 추출 후 변환, 원문 그대로 복원
  (복원 시 < > & 는 엔티티로 escape → KaTeX auto-render가 textContent 디코딩으로 렌더)
- 태스크리스트: 라인 시작 - [ ] / - [x] → disabled checkbox
- 수식: 벤더링 KaTeX (./assets/katex/) — CDN 없음, offline

사용:
    python render_html.py <파일.md> [<파일2.md> ...]
    python render_html.py --all [lecture_notes_dir]    # 기본 ./lecture_notes

종료코드: 0 정상 / 1 파일별 렌더 예외(나머지 계속, .md 미수정) / 2 인자·의존성 오류 / 3 KaTeX 자산 부재
"""
import sys
import os
import re
import glob
import shutil

try:
    import markdown
except ImportError:
    sys.stderr.write("[render_html] ERROR: python 'markdown' 패키지가 필요합니다 (pip install markdown).\n")
    sys.exit(2)

SKILL_DIR = os.path.dirname(os.path.abspath(__file__))

# ----- HTML 골격 (§15.5 / §16.3 베이스라인) -----
CSS = """:root{
  --bg:#f7f7f8; --panel:#ffffff; --text:#1a1a1a; --muted:#5f6368;
  --border:#e3e3e6; --accent:#0b66c3; --quote-bar:#c9ccd1;
  --code-bg:#f0f1f3; --table-head:#f0f2f5;
}
@media (prefers-color-scheme: dark){
  :root{
    --bg:#0f1115; --panel:#161922; --text:#e6e6e6; --muted:#9aa0a6;
    --border:#2a2e38; --accent:#4cc2ff; --quote-bar:#3a3f4b;
    --code-bg:#1c2029; --table-head:#1b1f29;
  }
}
*{box-sizing:border-box}
html{font-size:16px}
body{
  margin:0; background:var(--bg); color:var(--text);
  font-family:"Pretendard",-apple-system,BlinkMacSystemFont,"Segoe UI","Apple SD Gothic Neo","Malgun Gothic",sans-serif;
  line-height:1.7; -webkit-text-size-adjust:100%;
}
.note{max-width:820px; margin:0 auto; padding:40px 24px 120px; scroll-padding-top:1em;}
.note h1{font-size:1.9rem; line-height:1.3; margin:.2em 0 .6em; border-bottom:2px solid var(--border); padding-bottom:.3em;}
.note h2{font-size:1.4rem; margin:1.8em 0 .6em; border-bottom:1px solid var(--border); padding-bottom:.25em;}
.note h3{font-size:1.15rem; margin:1.4em 0 .5em;}
.note h4{font-size:1.02rem; margin:1.1em 0 .4em; color:var(--muted);}
.note h2,.note h3,.note h4{scroll-margin-top:1em;}
.note a{color:var(--accent); text-decoration:none;}
.note a:hover{text-decoration:underline;}
.note p{margin:.7em 0;}
.note ul,.note ol{margin:.5em 0; padding-left:1.5em;}
.note li{margin:.25em 0;}
.note li input[type=checkbox]{margin-right:.5em; transform:translateY(1px);}
.note blockquote{
  margin:1em 0; padding:.5em 1em; border-left:4px solid var(--quote-bar);
  background:var(--panel); border-radius:0 6px 6px 0;
}
.note blockquote p{margin:.3em 0;}
.note code{background:var(--code-bg); padding:.12em .4em; border-radius:4px; font-size:.92em;
  font-family:"Cascadia Code","Consolas","D2Coding",ui-monospace,monospace;}
.note pre{background:var(--code-bg); padding:14px 16px; border-radius:8px; overflow-x:auto;
  border:1px solid var(--border); line-height:1.5;}
.note pre code{background:none; padding:0; font-size:.88rem;}
.note table{border-collapse:collapse; margin:1.1em 0; font-size:.95rem; display:block; overflow-x:auto;}
.note th,.note td{border:1px solid var(--border); padding:.5em .7em; text-align:left; vertical-align:top;}
.note th{background:var(--table-head); font-weight:600;}
.note tr:nth-child(even) td{background:var(--panel);}
.note hr{border:none; border-top:1px solid var(--border); margin:2em 0;}
.note img{max-width:100%;}
.katex-display{overflow-x:auto; overflow-y:hidden; padding:.3em 0;}
.note .rh-footer{margin-top:60px; padding-top:16px; border-top:1px solid var(--border);
  color:var(--muted); font-size:.82rem;}"""

HEAD_TMPL = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="./assets/katex/katex.min.css">
<style>
{css}
</style>
</head>
<body>
<main class="note">
"""

TAIL_TMPL = """<div class="rh-footer">자동 생성 읽기 뷰 — 정본: <code>{mdname}</code> · KaTeX 수식 렌더 · 다크/라이트 자동</div>
</main>
<script defer src="./assets/katex/katex.min.js"></script>
<script defer src="./assets/katex/contrib/auto-render.min.js"
  onload="renderMathInElement(document.body,{delimiters:[{left:'$$',right:'$$',display:true},{left:'$',right:'$',display:false}],throwOnError:false,strict:false});"></script>
</body>
</html>
"""

# ----- 텍스트 유틸 -----
DISPLAY_RE = re.compile(r'\$\$.*?\$\$', re.DOTALL)
INLINE_RE = re.compile(r'(?<!\\)\$(?:\\.|[^$\\\n])+?\$')
CODE_SPLIT_RE = re.compile(r'(```.*?```|`[^`\n]*`)', re.DOTALL)


def html_escape(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def github_slug(text):
    """GitHub 스타일 헤더 slug. 수식은 제외, 한글 보존."""
    text = DISPLAY_RE.sub('', text)
    text = INLINE_RE.sub('', text)
    text = text.replace('`', '')
    text = text.strip().lower()
    out = []
    for ch in text:
        if ch in (' ', '-'):
            out.append(ch)
        elif ch.isalnum():   # 유니코드 문자/숫자(한글 포함)
            out.append(ch)
        # 그 외 구두점은 제거
    return ''.join(out).replace(' ', '-')


SECNUM_RE = re.compile(r'^\s*([0-9]+(?:\.[0-9]+)*)')


def section_number(header_text):
    m = SECNUM_RE.match(header_text)
    return m.group(1) if m else None


def protect_math(text):
    """코드 영역 바깥의 $$…$$ / $…$ 를 placeholder로 추출. (text_with_tokens, store) 반환."""
    store = []

    def make_token(i):
        return "MATHJAXPLACE{0}ENDPLACE".format(i)

    segments = CODE_SPLIT_RE.split(text)
    out = []
    for idx, seg in enumerate(segments):
        if idx % 2 == 1:
            out.append(seg)  # 코드 영역 — 그대로
            continue

        def repl(m):
            store.append(m.group(0))
            return make_token(len(store) - 1)

        seg = DISPLAY_RE.sub(repl, seg)
        seg = INLINE_RE.sub(repl, seg)
        out.append(seg)
    return ''.join(out), store, make_token


def collect_headers(text):
    """코드펜스 바깥의 마크다운 헤더 raw 텍스트를 순서대로 수집."""
    headers = []
    in_fence = False
    for line in text.splitlines():
        if re.match(r'^\s*```', line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = re.match(r'^(#{1,6})\s+(.*?)\s*#*\s*$', line)
        if m:
            headers.append(m.group(2))
    return headers


def build_slugs(header_texts):
    counts = {}
    slugs = []
    for h in header_texts:
        base = github_slug(h)
        if base not in counts:
            counts[base] = 0
            slugs.append(base)
        else:
            counts[base] += 1
            slugs.append("{0}-{1}".format(base, counts[base]))
    return slugs


def convert_one(md_path):
    """단일 .md → .html. 성공 시 출력 경로 반환, 실패 시 예외."""
    with open(md_path, 'r', encoding='utf-8') as f:
        src = f.read()

    header_texts = collect_headers(src)
    slugs = build_slugs(header_texts)

    # 번호 → id 매핑 (첫 등장 우선)
    num2id = {}
    for h, slug in zip(header_texts, slugs):
        num = section_number(h)
        if num and num not in num2id:
            num2id[num] = slug

    # 제목 = 첫 H1
    title = "정리노트"
    for h in header_texts:
        title = h
        break

    # 1) 수식 보호
    protected, math_store, make_token = protect_math(src)

    # 2) markdown 변환
    body = markdown.markdown(protected, extensions=['extra'], output_format='html5')

    # 3) 헤더 ID 주입 (출력 <hN> 순서 = 소스 헤더 순서)
    slug_iter = iter(slugs)

    def add_id(m):
        try:
            slug = next(slug_iter)
        except StopIteration:
            return m.group(0)
        return '<h{0} id="{1}">{2}</h{0}>'.format(m.group(1), slug, m.group(2))

    body = re.sub(r'<h([1-6])>(.*?)</h\1>', add_id, body, flags=re.DOTALL)

    # 4) 노트→노트 링크 .md → .html
    body = re.sub(
        r'(href=")([^"]*정리노트)\.md(#[^"]*)?(")',
        lambda m: m.group(1) + m.group(2) + '.html' + (m.group(3) or '') + m.group(4),
        body)

    # 5) intra-doc 앵커 재연결 ([§N.M …](#…))
    def reconnect(m):
        href, label = m.group(1), m.group(2)
        plain = re.sub(r'<[^>]+>', '', label)
        mm = re.search(r'§\s*([0-9]+(?:\.[0-9]+)*)', plain)
        if mm and mm.group(1) in num2id:
            return '<a href="#{0}">{1}</a>'.format(num2id[mm.group(1)], label)
        return m.group(0)

    body = re.sub(r'<a href="(#[^"]*)">(.*?)</a>', reconnect, body, flags=re.DOTALL)

    # 6) 태스크리스트 → checkbox (라인 시작 리스트 항목만 → <li>[ ] / <li>[x])
    def checkbox(m):
        checked = ' checked' if m.group(1).lower() == 'x' else ''
        return '<li><input type="checkbox"{0} disabled> '.format(checked)

    body = re.sub(r'<li>\s*\[([ xX])\]\s*', checkbox, body)

    # 7) 수식 복원 (< > & escape)
    for i, expr in enumerate(math_store):
        body = body.replace(make_token(i), html_escape(expr))

    mdname = os.path.basename(md_path)
    head = HEAD_TMPL.replace('{title}', html_escape(title)).replace('{css}', CSS)
    tail = TAIL_TMPL.replace('{mdname}', html_escape(mdname))
    out_html = head + body + "\n" + tail

    out_path = os.path.splitext(md_path)[0] + ".html"
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(out_html)
    return out_path


def ensure_katex(target_dir):
    """런타임 assets/katex 확보. 부재 시 스킬 번들에서 복사. 둘 다 없으면 False."""
    runtime = os.path.join(target_dir, 'assets', 'katex')
    if os.path.isfile(os.path.join(runtime, 'katex.min.css')):
        return True
    bundle = os.path.join(SKILL_DIR, 'assets', 'katex')
    if os.path.isfile(os.path.join(bundle, 'katex.min.css')):
        shutil.copytree(bundle, runtime, dirs_exist_ok=True)
        sys.stderr.write("[render_html] KaTeX 자산을 번들에서 {0} 로 복사했습니다.\n".format(runtime))
        return True
    return False


def main(argv):
    if not argv:
        sys.stderr.write(__doc__)
        return 2

    if argv[0] == '--all':
        base = argv[1] if len(argv) > 1 else os.path.join('.', 'lecture_notes')
        files = sorted(glob.glob(os.path.join(base, '*.md')))
        files = [f for f in files if os.path.basename(f).upper() != 'MEMORY.MD']
        if not files:
            sys.stderr.write("[render_html] {0} 에서 .md 파일을 찾지 못했습니다.\n".format(base))
            return 2
    else:
        files = argv

    for f in files:
        if not os.path.isfile(f):
            sys.stderr.write("[render_html] ERROR: 파일 없음 — {0}\n".format(f))
            return 2

    # KaTeX 자산 (출력 폴더 기준)
    katex_ok = True
    out_dirs = set(os.path.dirname(os.path.abspath(f)) for f in files)
    for d in out_dirs:
        if not ensure_katex(d):
            katex_ok = False
            sys.stderr.write(
                "[render_html] WARNING: KaTeX 자산({0}/assets/katex/) 부재 — 수식이 raw $…$ 로 노출됩니다. "
                "스킬 번들에 KaTeX dist를 벤더링하세요.\n".format(d))

    exit_code = 0
    for f in files:
        try:
            out = convert_one(f)
            print("[render_html] OK: {0}".format(out))
        except Exception as e:  # noqa
            exit_code = 1
            sys.stderr.write("[render_html] RENDER FAILED ({0}): {1} — .md 는 정본으로 보존됩니다.\n".format(f, e))

    if exit_code == 0 and not katex_ok:
        return 3
    return exit_code


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
