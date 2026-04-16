from ptt_cfp_scraper.scraper import PttScraper


class TestPttScraper:
    def test_extract_article_id_from_url(self):
        scraper = PttScraper()
        url = "/bbs/CFP/M.1775719092.A.BF5.html"
        assert scraper._extract_article_id(url) == "M.1775719092.A.BF5"
        scraper.close()

    def test_build_full_url(self):
        scraper = PttScraper()
        assert scraper._full_url("/bbs/CFP/index.html") == "https://www.ptt.cc/bbs/CFP/index.html"
        scraper.close()
