'''
                                        ╔════════════════════════════════════════════╗
                                        ║  AUDIBLE : MULTIPLE PAGES DATA EXTRACTION  ║
                                        ║        Python 🐍 | Scrapy 🕷️              ║
                                        ╚════════════════════════════════════════════╝

'''
import scrapy
class AudiableSpider(scrapy.Spider):
    name = "audiable"
    allowed_domains = ["www.audible.in"]
    start_urls = ['''https://www.audible.in/search?node=21881931031&ref=a_cat_Scien_c1_searchCat
                  &ref_pageloadid=PqSxalDzx3PyqnGQ&pf_rd_p=548d5de2-cafa-49cf-99a3-de37f89d955d&
                  pf_rd_r=QZPE4WG5AMVY86GASXTE&plink=qeMw69atwA9QyZ3i&pageLoadId=vWNOPk3kreAQ052d
                  &creativeId=89c16a62-4cd5-487a-bc38-68e0434b056b''']

    def parse(self, response):
       page=response.meta.get("pg",1)
       items=response.xpath('//li[contains(@class,"productListItem")]')
       for item in items:
           title=item.xpath('.//li[@class="bc-list-item"]/h3/a/text()').get()
           writer=item.xpath('.//li[contains(@class,"authorLabel")]/span/a/text()').getall()
           length=item.xpath('.//li[contains(@class,"runtimeLabel")]/span/text()').get()
           raw_date=item.xpath('.//li[contains(@class,"releaseDateLabel")]/span/text()').get()
           if raw_date:
              release_date = raw_date.replace("Release Date:", "").strip()
           else:
               release_date = None

           raw_price=item.xpath('.//p[contains(@class,"buybox-regular-price")]/span[1]/text()').get()
           if raw_price:
               price=raw_price.replace(",","").replace("₹", "").strip()
           else:
               price=None
          
           yield{
               "TITLE":title,
               "WRITER":writer,
               "LENGTH":length,
               "RELEASE DATE":release_date,
               "PRICE":price
           }
           pagination=response.xpath('//ul[contains(@class,"pagingElements")]')
           nextpage=pagination.xpath("//span[contains(@class,'nextButton ')]/a/@href").get()
       if nextpage and page<25:    
           yield response.follow(url=nextpage,callback=self.parse,meta={"pg":page+1})
