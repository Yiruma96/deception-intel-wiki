# [事件] DarkSpectre 与 StegoAd 图像/字体隐写潜伏浏览器扩展集群（ShadyPanda / GhostPoster）

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 全球桌面浏览器生态（Chrome / Edge / Firefox 累计感染超 880 万终端）
* **涉事软件与样本**：`DarkSpectre` 旗下 `ShadyPanda`（430 万安装）、`GhostPoster` 与微软/Intrinsec 披露的 119 款 `StegoAd` 隐写扩展集群（共享核心 C2 `liveupdt.com`、`dealctr.com`；含 `Canvas Tab Shield` 及 `mallorybowes/chrome-mal-ids` 收录的 9 款 DarkSpectre CRX 哈希与 21 个 `Lunex`/`Needle` 样本哈希）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 在官方扩展商店上架伪装防考试切屏检测、壁纸美化、VPN、音量增强或文档转换的实用小工具，长期保持 100% 纯净无害功能长达数月至 5 年以积累高评分与百万级自然安装。 | **【伪装防切屏检测与生产力工具简介】**<br>「Professional protection against Canvas tab switching detection.」 |
| **2. 诱导进入/下载** | 安装时预先声明宽泛主机访问与网络请求修改权限（`declarativeNetRequest` / `<all_urls>`）；度过 48 小时静默期且检测到未开启 `F12` 开发者工具后，借静默自动更新拉取携带隐写载荷的图标或字体资源。 | — |
| **3. 端内强迫交互** | 从扩展自身的 PNG 图标尾部（`IEND` / `__vpn_settings__` 标记后）或 WebP/WOFF2 字体码位中解码远控脚本，动态下发 MV3 规则剥离目标网页 CSP 与 `X-Frame-Options` 安全头，并在页面最顶层铺设全屏透明点击劫持遮罩（`id="zIndexUpMostLayerCopy"`）接管用户正常点击。 | **【全屏透明点击劫持层】**<br>复用既有扩展权限零弹窗静默热更，在受害者毫无感知下劫持页面顶层点击事件与表单输入。 |
| **4. 盗刷/收割** | 窃取浏览器保存的 Google 账号密码与实时 2FA 验证码、抓取 28+ 协作平台在线会议私密链接、篡改 20+ 国家主流电商平台返利推广 Cookie 窃取佣金，并扫描窃取加密钱包助记词。 | — |

### 汇聚信源与样本
* [Microsoft Edge Security: Inside StegoAd — Investigating a Large-Scale Malicious Extension Campaign (2025/2026)](https://microsoftedge.github.io/edgevr/assets/files/stego_ad/Microsoft_Edge_Security_StegoAd.pdf)
* [Akamai Security Research: Browser Extensions Gone Rogue — The Full Scope of the GhostPoster Campaign (2025)](https://www.akamai.com/blog/security-research/browser-extensions-gone-rogue-the-full-scope-of-the-ghostposter-campaign)
* [The Hacker News: DarkSpectre Browser Extension Campaigns Exposed After Impacting 8.8 Million Users (2025-12)](https://thehackernews.com/2025/12/darkspectre-browser-extension-campaigns.html)
* [The Hacker News: ShadyPanda Turns Popular Browser Extensions with 4.3 Million Installs Into Spyware (2025-12)](https://thehackernews.com/2025/12/shadypanda-turns-popular-browser.html)
* [Intrinsec CERT: Malicious Browser Extensions Ecosystem Overview (2026-11-05)](https://www.intrinsec.com/wp-content/uploads/2026/11/TLP-CLEAR-20261105-Malicious-extensions.pdf)
* [GitHub: mallorybowes/chrome-mal-ids Malicious Chrome Extension STIX 2.1 Database](https://github.com/mallorybowes/chrome-mal-ids)
