from ptt_cfp_scraper.parser import parse_index_page, parse_article_page, parse_prev_page_url


class TestParseIndexPage:
    def test_extracts_article_entries(self, index_html):
        entries = parse_index_page(index_html)
        assert len(entries) == 2
        assert entries[0]["href"] == "/bbs/CFP/M.1775719092.A.BF5.html"
        assert entries[1]["href"] == "/bbs/CFP/M.1774999980.A.C74.html"

    def test_extracts_previous_page_url(self, index_html):
        url = parse_prev_page_url(index_html)
        assert url == "/bbs/CFP/index946.html"

    def test_prev_page_url_none_on_first_page(self):
        html = """
        <div class="btn-group btn-group-paging">
          <a class="btn wide disabled">最舊</a>
          <a class="btn wide disabled">&lsaquo; 上頁</a>
        </div>
        """
        assert parse_prev_page_url(html) is None


class TestParseArticlePage:
    def test_extracts_metadata(self, article_html):
        article = parse_article_page(article_html, "M.1775719092.A.BF5")
        assert article.author == "fawangching"
        assert article.title == "[討論] 真的只留6個月緊急預備金就去投資嗎？"
        assert article.date == "Thu Apr  9 15:18:10 2026"
        assert article.board == "CFP"

    def test_extracts_category(self, article_html):
        article = parse_article_page(article_html, "M.1775719092.A.BF5")
        assert article.category == "討論"

    def test_extracts_content(self, article_html):
        article = parse_article_page(article_html, "M.1775719092.A.BF5")
        assert "好奇問一下" in article.content
        assert "剩的錢就拿去投資嗎" in article.content
        assert "跟年紀有關" not in article.content

    def test_extracts_comments(self, article_html):
        article = parse_article_page(article_html, "M.1775719092.A.BF5")
        assert len(article.comments) == 3
        assert article.comments[0].tag == "→"
        assert article.comments[0].author == "ShinHsin"
        assert article.comments[0].content == "跟年紀有關"
        assert article.comments[0].date_str == "04/09 15:38"

    def test_comment_tags(self, article_html):
        article = parse_article_page(article_html, "M.1775719092.A.BF5")
        tags = [c.tag for c in article.comments]
        assert tags == ["→", "推", "噓"]

    def test_no_category_in_title(self):
        html = """
        <div id="main-content" class="bbs-screen bbs-content">
          <div class="article-metaline">
            <span class="article-meta-tag">作者</span>
            <span class="article-meta-value">user1 (nick)</span>
          </div>
          <div class="article-metaline-right">
            <span class="article-meta-tag">看板</span>
            <span class="article-meta-value">CFP</span>
          </div>
          <div class="article-metaline">
            <span class="article-meta-tag">標題</span>
            <span class="article-meta-value">無分類標題</span>
          </div>
          <div class="article-metaline">
            <span class="article-meta-tag">時間</span>
            <span class="article-meta-value">Mon Jan  1 00:00:00 2026</span>
          </div>
        內容
        </div>
        """
        article = parse_article_page(html, "M.1234.A.001")
        assert article.category is None
