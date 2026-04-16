import pytest

INDEX_HTML = """\
<div id="action-bar-container">
  <div class="action-bar">
    <div class="btn-group btn-group-paging">
      <a class="btn wide" href="/bbs/CFP/index1.html">最舊</a>
      <a class="btn wide" href="/bbs/CFP/index946.html">&lsaquo; 上頁</a>
      <a class="btn wide disabled">下頁 &rsaquo;</a>
      <a class="btn wide" href="/bbs/CFP/index.html">最新</a>
    </div>
  </div>
</div>
<div class="r-list-container action-bar-margin bbs-screen">
  <div class="r-ent">
    <div class="nrec"><span class="hl f3">28</span></div>
    <div class="title">
      <a href="/bbs/CFP/M.1775719092.A.BF5.html">[討論] 真的只留6個月緊急預備金就去投資嗎？</a>
    </div>
    <div class="meta">
      <div class="author">fawangching</div>
      <div class="date"> 4/09</div>
    </div>
  </div>
  <div class="r-ent">
    <div class="nrec"></div>
    <div class="title">
      <a href="/bbs/CFP/M.1774999980.A.C74.html">[公告] 水桶公告</a>
    </div>
    <div class="meta">
      <div class="author">kirbycopy</div>
      <div class="date"> 4/01</div>
    </div>
  </div>
  <div class="r-ent">
    <div class="nrec"></div>
    <div class="title">
      (本文已被刪除) [author]
    </div>
    <div class="meta">
      <div class="author">-</div>
      <div class="date"> 3/28</div>
    </div>
  </div>
</div>
"""

ARTICLE_HTML = """\
<div id="main-content" class="bbs-screen bbs-content">
  <div class="article-metaline">
    <span class="article-meta-tag">作者</span>
    <span class="article-meta-value">fawangching (公園哲學家)</span>
  </div>
  <div class="article-metaline-right">
    <span class="article-meta-tag">看板</span>
    <span class="article-meta-value">CFP</span>
  </div>
  <div class="article-metaline">
    <span class="article-meta-tag">標題</span>
    <span class="article-meta-value">[討論] 真的只留6個月緊急預備金就去投資嗎？</span>
  </div>
  <div class="article-metaline">
    <span class="article-meta-tag">時間</span>
    <span class="article-meta-value">Thu Apr  9 15:18:10 2026</span>
  </div>
好奇問一下
你們真的只有6個月到2年的留緊急預備金
剩的錢就拿去投資嗎？
<span class="f2">※ 發信站: 批踢踢實業坊(ptt.cc), 來自: 223.138.123.29 (臺灣)
</span><span class="f2">※ 文章網址: <a href="https://www.ptt.cc/bbs/CFP/M.1775719092.A.BF5.html">https://www.ptt.cc/bbs/CFP/M.1775719092.A.BF5.html</a>
</span>
  <div class="push">
    <span class="f1 hl push-tag">→ </span>
    <span class="f3 hl push-userid">ShinHsin</span>
    <span class="f3 push-content">: 跟年紀有關</span>
    <span class="push-ipdatetime">04/09 15:38</span>
  </div>
  <div class="push">
    <span class="hl push-tag">推 </span>
    <span class="f3 hl push-userid">hamigwa</span>
    <span class="f3 push-content">: 累積期真正的風險是若初期投入太少</span>
    <span class="push-ipdatetime">04/09 15:45</span>
  </div>
  <div class="push">
    <span class="f1 hl push-tag">噓 </span>
    <span class="f3 hl push-userid">dogalan</span>
    <span class="f3 push-content">: ...緊急預備金之外的金融資產你可以做好資產配置</span>
    <span class="push-ipdatetime">04/09 17:22</span>
  </div>
</div>
"""

@pytest.fixture
def index_html():
    return INDEX_HTML

@pytest.fixture
def article_html():
    return ARTICLE_HTML
