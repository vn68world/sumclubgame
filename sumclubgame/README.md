# SumClub 静态演示站

## 预览

在本目录运行 `python3 -m http.server 8000`，访问 http://localhost:8000/ 。网站使用根路径，需通过 HTTP 服务预览。

## 修改和构建

- `src/content.py` 保存越南语文章及页面信息。
- `src/build.py` 包含共享 header、footer 和页面模板。运行 `python3 src/build.py` 后，每页直接包含共享 HTML，无需客户端脚本。
- `src/art.py` 生成本地 SVG 插画。修改后运行 `python3 src/art.py`。
- `assets/site.css` 包含响应式样式。

## 部署

将本目录部署到 sumclubgame.it.com 的站点根目录。每个栏目同时提供指定的 .html 文件及对应目录的 index.html，规范地址使用带斜杠的目录 URL。请确认托管服务支持目录索引。sitemap.xml 和 robots.txt 已生成。

## 测试

安装 Node.js 24 和 Google Chrome 后运行 `node src/test.mjs`。非 macOS 环境可通过 CHROME 环境变量指定浏览器路径。测试启动本地临时服务，检查四种视口下的页面结构、图片加载及横向溢出。

## 发布前

这是演示内容。请核实品牌信息、社交账号、适用地区要求及隐私和条款文本。插画为本地生成的 SVG，未使用网络图片。网站未提供登录、下载或支付功能。

## SEO 与部署补充

- 每页使用独立 canonical、SEO 描述、Open Graph 和 Twitter 分享图。
- robots meta 允许索引及大型图片预览，robots.txt 指向 sitemap。
- 首页预加载 Banner，栏目页预加载首张特色图。
- 页面显示构建日期。内容未修改时重新构建也会刷新该日期，可按实际编辑日期维护。
- 404.html 提供返回首页入口。Nginx 可参考 nginx-example.conf，确保未知地址返回 HTTP 404。其他托管平台需配置对应的自定义 404。
- 图片与页面在域名根目录部署。请勿将所有未知地址重定向至首页。
