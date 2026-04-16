from ptt_cfp_scraper.models import Article, Comment


def test_comment_creation():
    c = Comment(tag="推", author="user1", content="good post", date_str="04/09 15:38")
    assert c.tag == "推"
    assert c.author == "user1"
    assert c.content == "good post"
    assert c.date_str == "04/09 15:38"


def test_article_creation():
    comments = [Comment(tag="推", author="u", content="hi", date_str="04/09 15:38")]
    a = Article(
        id="M.1775719092.A.BF5",
        board="CFP",
        title="[討論] 測試標題",
        category="討論",
        author="testuser",
        date="Thu Apr  9 15:18:10 2026",
        content="文章內容",
        url="https://www.ptt.cc/bbs/CFP/M.1775719092.A.BF5.html",
        comments=comments,
    )
    assert a.id == "M.1775719092.A.BF5"
    assert a.category == "討論"
    assert len(a.comments) == 1
