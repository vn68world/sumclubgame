# coding: utf-8
from pathlib import Path
from html import escape
from content import PAGES
import json, re
ROOT=Path(__file__).resolve().parents[1]
DOMAIN='https://sumclubgame.it.com'
def url(slug): return '/'+slug+'/' if slug else '/'
def link(slug,label,active=None):
 return f'<a href="{url(slug)}"'+(' aria-current="page"' if slug==active else '')+'>'+escape(label)+'</a>'
def header(active):
 nav=''.join(link(p[0],p[1],active) for p in PAGES[:9])
 current=next((p[1] for p in PAGES[:9] if p[0]==active),'Menu')
 mobile=f'<details class="mobile-menu"><summary aria-label="Mở hoặc đóng danh mục"><span class="menu-icon" aria-hidden="true">☰</span><span>{escape(current)}</span><span class="menu-chevron" aria-hidden="true"></span></summary><nav aria-label="Danh mục trên điện thoại"><div class="mobile-menu-heading"><span>SumClub</span><strong>Danh mục</strong></div>{nav}</nav></details>'
 return f'''<header class="site-header"><div class="top"><a class="brand" href="/" aria-label="SumClub Trang Chủ"><span class="brand-icon"><img src="/assets/sumclub-logo.webp" alt="SumClub" width="58" height="58"></span></a><div class="actions"><a class="game-plaque register" href="https://app.adjust.com/1y6wcysf?redirect=https%3A%2F%2Fvn68casino.com%2Fapp%2Fapk%2FVN68-release.apk" rel="nofollow"><span>Đăng Ký <strong>+50K</strong></span></a><a class="game-plaque web" href="https://vn123.blog/setup_pkgs/h5-download/lp.html" rel="nofollow"><span>Chơi Nhanh <strong>Bản Web</strong></span></a></div></div><nav class="nav" aria-label="Danh mục chính">{nav}</nav>{mobile}<script>document.addEventListener("click",function(e){{const m=document.querySelector(".mobile-menu");if(m&&m.open&&!m.contains(e.target))m.open=false}});document.addEventListener("keydown",function(e){{if(e.key==="Escape"){{const m=document.querySelector(".mobile-menu");if(m&&m.open){{m.open=false;m.querySelector("summary").focus()}}}}}});</script></header>'''

SOCIAL_ICONS={
 'YouTube':'<rect x="2" y="5" width="20" height="14" rx="4"/><path d="m10 9 6 3-6 3z" fill="#301820"/>',
 'Facebook':'<path d="M14 22v-9h3l.5-4H14V7c0-1 .4-2 2-2h2V2h-3c-4 0-6 2-6 6v1H6v4h3v9z"/>',
 'Pinterest':'<path d="M12 2a10 10 0 0 0-4 19l2-8c-1-2 0-6 3-6 3 0 3 3 2 6l-1 4c3 1 6-3 6-7 0-4-3-7-8-7-5 0-9 4-9 9 0 3 2 5 4 6l1-4c-2-3 0-8 4-9 4-1 7 2 7 5 0 5-3 9-6 8l-1 5h-3l2-9"/>',
 'Reddit':'<circle cx="12" cy="14" r="7" fill="none" stroke="currentColor" stroke-width="2"/><path d="m13 7 2-4 4 1" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="19" cy="4" r="2"/><circle cx="8" cy="13" r="1.4"/><circle cx="16" cy="13" r="1.4"/><path d="M9 17q3 3 6 0" fill="none" stroke="currentColor" stroke-width="1.5"/>'
}
def social_icon(name):
 return '<svg aria-hidden="true" viewBox="0 0 24 24" fill="currentColor">'+SOCIAL_ICONS[name]+'</svg>'
def footer():
 social=[('YouTube','https://www.youtube.com/@sumclubgame-co'),('Facebook','https://www.facebook.com/profile.php?id=61595335683819'),('Pinterest','https://www.pinterest.com/gamesumclub/'),('Reddit','https://www.reddit.com/user/sumclubgame/')]
 return '''<footer class="site-footer"><div class="footer-grid"><section><h2>GIỚI THIỆU</h2><p><a href="https://sumclubgame.it.com/">SumClub</a> là trang thông tin thương hiệu được ủy quyền, giới thiệu các danh mục Game Bài, Casino, Nổ Hũ, Bắn Cá, Tài Xỉu và ứng dụng SumClub. Người đọc có thể tìm hiểu đặc điểm trò chơi, luật chơi cơ bản, thông tin thương hiệu và các hướng dẫn sử dụng liên quan.</p></section><section><h2>TỰ GIỚI THIỆU</h2><div class="foot-links">'''+''.join(link(p[0],p[1]) for p in PAGES[9:])+'''</div></section><section><h2>LIÊN HỆ</h2><a class="footer-brand" href="/"><img src="/assets/sumclub-logo.webp" alt="SumClub" width="96" height="54"></a><a class="footer-download" href="https://vn123.blog/setup_pkgs/h5-download/lp.html" rel="nofollow" aria-label="Xem SumClub App"><img src="/assets/download-sumclub.webp" alt="SumClub App" title="SumClub App"></a><div class="foot-links">'''+''.join(f'<a class="social-link" href="{escape(u)}" rel="noopener noreferrer" aria-label="{n}">{social_icon(n)}<span>{n}</span></a>' for n,u in social)+'''</div></section></div><div class="copyright">© SumClub · Trang thông tin</div></footer>'''
extra=[
('Đọc thông tin trên từng trang','Khi truy cập một danh mục, hãy bắt đầu từ tiêu đề và phần giới thiệu để xác định chủ đề. Các bài viết sử dụng hình ảnh minh họa nhằm giúp phân biệt nhóm nội dung. Bạn có thể quay lại trang chủ bằng logo ở đầu trang hoặc sử dụng các liên kết ở cuối trang. Trên điện thoại, vuốt thanh danh mục sang ngang để xem thêm mục.'),
('Phân biệt các danh mục','Game Bài tập trung vào bộ bài và ký hiệu, trong khi Nổ Hũ thường sử dụng các cuộn hình. Bắn Cá có bối cảnh dưới nước và Tài Xỉu sử dụng hình ảnh xúc xắc. Casino là tên gọi rộng hơn cho một nhóm trò chơi bàn. Hãy đọc hướng dẫn của từng sản phẩm để hiểu cách trình bày cụ thể.'),
('Sử dụng giao diện di động','Website có thể điều chỉnh bố cục theo chiều rộng màn hình. Hình ảnh trong bài được thu nhỏ theo vùng nội dung để hạn chế cuộn ngang. Nếu chữ quá nhỏ, bạn có thể dùng chức năng phóng to của trình duyệt. Khi đổi thiết bị, hãy kiểm tra lại địa chỉ trang và các tùy chọn riêng tư.'),
('Kiểm tra điều kiện sử dụng','Thông tin về dịch vụ có thể thay đổi theo thời gian và khu vực. Trước khi đăng ký ở bất kỳ nền tảng nào, hãy đọc điều khoản, chính sách bảo mật và yêu cầu về độ tuổi. Chỉ cung cấp thông tin cần thiết qua kênh đã xác minh. Nếu có điểm chưa rõ, hãy tìm thông tin hỗ trợ phù hợp.'),
('Bảo vệ tài khoản cá nhân','Sử dụng mật khẩu riêng cho từng tài khoản và bật xác thực bổ sung nếu có. Không chia sẻ mã xác thực qua tin nhắn. Khi sử dụng thiết bị chung, hãy đăng xuất sau khi hoàn tất. Nếu nghi ngờ tài khoản bị truy cập trái phép, kiểm tra các phiên đăng nhập và thay đổi mật khẩu.'),
('Giữ trải nghiệm có chừng mực','Trò chơi có yếu tố may rủi có thể gây tổn thất tài chính. Hãy cân nhắc giới hạn thời gian và chi phí phù hợp với hoàn cảnh. Không cố gắng bù đắp khoản đã mất. Nếu việc chơi ảnh hưởng đến sinh hoạt hoặc tài chính, hãy nghỉ và tìm sự hỗ trợ từ người đáng tin cậy.')]
home_more=[
('Cách sử dụng thanh điều hướng','Thanh điều hướng được đặt ngay dưới khu vực thương hiệu để bạn có thể chuyển chủ đề mà không cần quay lại đầu trang bằng nút của trình duyệt. Trên máy tính, các mục nằm trên một hàng khi đủ không gian. Trên điện thoại, bạn có thể vuốt ngang để xem những mục ở phía cuối. Logo dẫn về trang chủ. Khi đang đọc một danh mục, mục tương ứng sẽ có nền khác để bạn nhận biết vị trí hiện tại. Các liên kết ở cuối bài cũng giúp chuyển nhanh sang chủ đề liên quan.'),
('Đọc hình minh họa và nội dung','Hình ảnh trong các bài viết được tạo để mô tả chủ đề bằng màu sắc và biểu tượng. Chẳng hạn, hình bộ bài giúp nhận diện danh mục Game Bài, còn hình xúc xắc gợi đến Tài Xỉu. Những hình này không phải ảnh chụp giao diện thực tế. Khi cần biết một sản phẩm hoạt động như thế nào, hãy đọc tài liệu của phiên bản cụ thể. Nội dung giới thiệu có thể dùng các tên gọi quen thuộc, nhưng cách hiển thị trong sản phẩm có thể thay đổi.'),
('Tìm thông tin hỗ trợ','Nếu bạn cần tìm kênh liên hệ, hãy mở mục Liên Hệ ở cuối website. Các liên kết mạng xã hội được trình bày theo tên nền tảng để dễ nhận biết. Trước khi gửi tin nhắn, hãy kiểm tra địa chỉ tài khoản và tránh cung cấp dữ liệu nhạy cảm. Khi báo lỗi giao diện, bạn có thể ghi lại tên trang, loại thiết bị và thời điểm xuất hiện lỗi. Những thông tin này giúp việc mô tả vấn đề rõ ràng hơn.'),
('Tra cứu các trang chính sách','Khu vực cuối trang tập hợp phần giới thiệu và các tài liệu liên quan đến việc sử dụng website. Chính Sách Bảo Mật đề cập đến quyền riêng tư, trong khi Điều Khoản Và Điều Kiện trình bày những nội dung cần xem trước khi sử dụng dịch vụ. Trang Miễn Trừ Trách Nhiệm cung cấp thêm lưu ý về phạm vi thông tin. Các bản mẫu cần được đơn vị vận hành hoàn thiện và kiểm tra trước khi áp dụng cho website chính thức.'),
('Câu hỏi khi mới truy cập','Nếu chưa biết bắt đầu từ đâu, bạn có thể xem danh mục phù hợp với chủ đề đang tìm hiểu. Mục Câu Hỏi Thường Gặp tập hợp các thắc mắc cơ bản về điều hướng và giao diện. Khi một trang hiển thị chưa đầy đủ, hãy kiểm tra kết nối và thử tải lại. Nếu sử dụng thiết bị chung, bạn nên tránh lưu thông tin cá nhân trong trình duyệt và đăng xuất khỏi các tài khoản đã sử dụng.')
]
def image(kind,label,i=0):
 alt=f'Minh họa {label} – hình {i+1}'
 return f'<figure><img src="/assets/{kind}.svg" alt="{escape(alt)}" title="{escape(alt)}" data-subject="{escape(label)}" subject="{escape(label)}" width="800" height="360" '+('fetchpriority="high"' if i==0 else 'loading="lazy"')+'></figure>'
from datetime import datetime
import subprocess
import hashlib
def image_size(path):
 try:
  out=subprocess.check_output(['sips','-g','pixelWidth','-g','pixelHeight',str(path)],text=True,stderr=subprocess.DEVNULL)
  return tuple(int(re.search(k+r':\s*(\d+)',out).group(1)) for k in ('pixelWidth','pixelHeight'))
 except (OSError,subprocess.SubprocessError,AttributeError):return (800,400)
telegram='<a class="telegram-float" href="https://t.me/vn123apps" target="_blank" rel="noopener noreferrer" aria-label="Liên hệ qua Telegram" title="Liên hệ qua Telegram"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M22 3 2 11l6 2 2 7 4-5 5 4z M9 13l10-7-8 9z"/></svg></a>'
published_dates={
 '':'2026-03-20','game-bai':'2026-04-14','casino':'2026-05-05',
 'ban-ca':'2026-05-29','no-hu':'2026-06-17','tai-xiu':'2026-07-31',
 'khuyen-mai':'2026-08-24','app':'2026-09-11','tin-tuc':'2026-10-16',
 'gioi-thieu':'2026-11-04','lien-he':'2026-11-23',
 'chinh-sach-bao-mat':'2026-12-07','dieu-khoan-dieu-kien':'2026-12-21',
 'faq':'2026-08-12','mien-tru-trach-nhiem':'2026-10-29'
}
articles=json.loads((ROOT/'src/articles.json').read_text())
def editorial_image(im, priority=False):
 loading="eager" if priority else "lazy"
 return f'<figure><img src="/assets/{escape(im["src"])}" alt="{escape(im["alt"])}" title="{escape(im["title"])}" subject="{escape(im["subject"])}" data-subject="{escape(im["subject"])}" width="800" height="360" loading="{loading}" decoding="async"><figcaption>{escape(im["subject"])}</figcaption></figure>'
for idx,(slug,name,kind,title,paras) in enumerate(PAGES):
 published=published_dates[slug]
 article=articles[slug]
 seo_title=article['title']
 desc=article['description']
 crumbs='' if not slug else f'<nav class="crumb" aria-label="Breadcrumb"><a href="/">SumClub</a><span aria-hidden="true"> / </span><span aria-current="page">{escape(name)}</span></nav>'
 banner='' if slug else '<div class="banner"><img src="/assets/sumclub-banner.webp" alt="SumClub – Cổng game tiếng Việt" title="SumClub" subject="SumClub" data-subject="SumClub" fetchpriority="high"></div>'
 blocks=article['blocks']
 if True:
  folded=[]
  in_faq=False
  i=0
  while i<len(blocks):
   b=blocks[i]
   if b.startswith('<h2>'):
    in_faq=re.sub('<[^>]+>','',b).strip().casefold()=='câu hỏi thường gặp'
   if in_faq and b.startswith('<h3>') and re.sub('<[^>]+>','',b).strip().endswith('?'):
    j=i+1
    while j<len(blocks) and blocks[j].startswith(('<p>','<blockquote>','<div class="table-wrap">')):
     j+=1
    if j>i+1:
     folded.append('<details class="faq-item"><summary>'+b[4:-5]+'</summary><div class="faq-answer">'+''.join(blocks[i+1:j])+'</div></details>')
     i=j
     continue
   folded.append(b)
   i+=1
  blocks=folded

 # Editorial placement by the ordered H2 sections in each supplied article.
 sections=[
  (0,1,2), # Trang Chủ: brand, categories, app
  (1,1,2), # Game Bài: hand, turns, results
  (0,1,3), # Casino: forms, table components, versions
  (1,1,3), # Nổ Hũ: symbols, paytable, RTP
  (1,2,3), # Bắn Cá: targets, equipment, versions
  (0,1,2), # Tài Xỉu: dice, scores, versions
  (1,1,2), # Khuyến Mãi: time, audience, conditions
  (2,1,3), # App: distribution, version, permissions
  (1,3,4), # Tin Tức: articles, updates, notices
  (0,2,3), # Giới Thiệu: brand, scope, sources
  (2,1,0), # Liên Hệ: feedback, correction, channels
  (1,2,4), # Privacy: data, cookies, rights
  (1,3,0), # Terms: content, responsibility, scope
  (0,2,4), # FAQ: lookup, app, feedback
  (0,1,3), # Disclaimer: scope, sources, responsibility
 ][idx]
 headings=[i for i,b in enumerate(blocks) if b.startswith('<h2>')]
 anchors=[]
 keywords=[
  ('thương hiệu','danh mục trò chơi','ứng dụng'),
  ('bộ bài','lượt chơi','kết quả'),
  ('hình thức','thành phần','phiên bản'),
  ('biểu tượng','bảng trả thưởng','rtp'),
  ('mục tiêu','trang bị','phiên bản'),
  ('xúc xắc','điểm số','phiên bản'),
  ('thời gian','đối tượng','điều kiện'),
  ('nguồn','phiên bản','quyền truy cập'),
  ('bài viết','ngày cập nhật','thông báo'),
  ('thương hiệu','phạm vi nội dung','nguồn'),
  ('phản hồi','sửa thông tin','kênh liên hệ'),
  ('dữ liệu cá nhân','cookie','quyền'),
  ('sử dụng nội dung','trách nhiệm','phạm vi'),
  ('tra cứu','ứng dụng','phản hồi'),
  ('phạm vi','nguồn','trách nhiệm')
 ][idx]
 for section,keyword in zip(sections,keywords):
  start=headings[section]
  stop=next((h for h in headings if h>start),len(blocks))
  pos=next((i for i in range(start+1,stop) if blocks[i].startswith('<p>')),start)
  matches=[i for i in range(start+1,stop) if keyword.casefold() in re.sub('<[^>]+>','',blocks[i]).casefold() and blocks[i].startswith(('<h3>','<p>'))]
  sub=next((i for i in matches if blocks[i].startswith('<h3>')),None)
  if sub is not None:
   pos=next((i for i in range(sub+1,stop) if blocks[i].startswith('<p>')),sub)
  elif matches:pos=matches[0]
  if pos in anchors:pos=next((i for i in range(pos+1,stop) if blocks[i].startswith('<p>') and i not in anchors),pos)
  anchors.append(pos)
 body=''
 for i,b in enumerate(blocks):
  body+=b
  for j,at in enumerate(anchors):
   if j==0 and i==0: body+=editorial_image(article['images'][j], True)
   elif j>0 and at==i: body+=editorial_image(article['images'][j])
 canonical=DOMAIN+url(slug)
 css_version=hashlib.sha256((ROOT/"assets/site.css").read_bytes()).hexdigest()[:12]
 html=f'''<!doctype html><html lang="vi"><head><meta charset="utf-8"><link rel="icon" type="image/webp" sizes="48x48" href="assets/favicon-48x48.webp"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{escape(seo_title)}</title><meta name="description" content="{escape(desc)}"><link rel="canonical" href="{canonical}"><meta property="og:title" content="{escape(seo_title)}"><meta property="og:description" content="{escape(desc)}"><meta property="og:url" content="{canonical}"><meta property="og:type" content="website"><link rel="stylesheet" href="assets/site.css?v={css_version}"></head><body><a class="skip" href="#main">Đến nội dung</a>{header(slug)}{banner}<main id="main">{crumbs}<article>{body}</article></main>{footer()}</body></html>'''
 feature=article['images'][0]
 fw,fh=image_size(ROOT/'assets'/feature['src'])
 feature_url=DOMAIN+'/assets/'+feature['src']
 preload='assets/sumclub-banner.webp' if not slug else 'assets/'+feature['src']
 extra_head=f'''
  <meta name="robots" content="index, follow, max-snippet:-1, max-video-preview:-1, max-image-preview:large">
  <meta property="article:published_time" content="{published}">
  <meta property="og:locale" content="vi_VN">
  <meta property="og:site_name" content="SumClub">
  <meta property="og:image" content="{feature_url}">
  <meta property="og:image:secure_url" content="{feature_url}">
  <meta property="og:image:type" content="image/webp">
  <meta property="og:image:width" content="{fw}">
  <meta property="og:image:height" content="{fh}">
  <meta property="og:image:alt" content="{escape(feature['alt'])}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{escape(seo_title)}">
  <meta name="twitter:description" content="{escape(desc)}">
  <meta name="twitter:image" content="{feature_url}">
  <link rel="preload" as="image" href="{preload}" fetchpriority="high">
'''
 html=html.replace('</head>',extra_head+'</head>').replace('</article>',f'<p class="updated">Ngày đăng <time datetime="{published}">{datetime.fromisoformat(published).strftime("%d/%m/%Y")}</time></p></article>').replace('</body>',telegram+'</body>')

 def image_attributes(m):
  tag=m.group(0)
  alt=re.search(r' alt="([^"]*)"',tag)
  label=alt.group(1) if alt else 'SumClub'
  for attr in ('title','subject'):
   if not re.search(r' '+attr+r'=',tag):tag=tag[:-1]+' '+attr+'="'+label+'">'
  return tag
 html=re.sub(r'<img\b[^>]*>',image_attributes,html)
 html=html.replace('src="/assets/','src="assets/').replace('href="/assets/','href="assets/')
 if slug:
  (ROOT/(slug+'.html')).write_text(html)
  folder=ROOT/slug; folder.mkdir(exist_ok=True); (folder/'index.html').write_text(html.replace('src="assets/','src="../assets/').replace('href="assets/','href="../assets/').replace('url("assets/','url("../assets/'))
 else: (ROOT/'index.html').write_text(html)
(ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{DOMAIN}{url(p[0])}</loc></url>\n' for p in PAGES)+'</urlset>\n')
(ROOT/'robots.txt').write_text('User-agent: *\nAllow: /\n\nSitemap: '+DOMAIN+'/sitemap.xml\n')

# Use the same navigation, footer and stylesheet on the error page.
not_found=f'''<!doctype html>
<html lang="vi">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex">
  <base href="/">
  <script>if (location.protocol === "file:") document.querySelector("base").href = new URL(".", location.href).href;</script>
  <title>Không tìm thấy trang | SumClub</title>
  <link rel="icon" type="image/webp" href="/assets/favicon-48x48.webp">
  <link rel="stylesheet" href="/assets/site.css?v={css_version}">
</head>
<body>
  <a class="skip" href="#main">Đến nội dung</a>
  {header(None)}
  <main id="main" class="error-page">
    <article class="error-panel">
      <p class="error-code" aria-hidden="true">404</p>
      <div class="error-content">
        <h1>Rất tiếc! Không tìm thấy trang.</h1>
        <p>Trang bạn yêu cầu không tồn tại hoặc đã được chuyển địa chỉ. Bạn có thể trở về trang chủ hoặc mở trang tải ứng dụng.</p>
        <div class="error-actions">
          <a class="error-home" href="index.html">Trang Chủ</a>
          <a class="error-download" href="https://vn123.blog/setup_pkgs/h5-download/lp.html" rel="nofollow">Tải App</a>
        </div>
      </div>
    </article>
  </main>
  {footer()}
  {telegram}
</body>
</html>
'''
not_found=not_found.replace('href="/assets/','href="assets/').replace('src="/assets/','src="assets/')
(ROOT/'404.html').write_text(not_found)
