---
title: "Web 2024-03 Pikabot 高仿 Microsoft Word Online 弹窗 HTML eao4.html（2px 隐形逆序 Base64 DOM 隐写 + 真 Chrome 商店假按钮实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Web"
family: "Pikabot-FakeWordOnline-HTML"
sha256: "7543eb88a74a54a38602af9426049621bd64460ecb36c6b1cf08d7c221038974"
first_seen: "2024-03-27"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7543eb88a74a54a3\7543eb88a74a54a38602af9426049621bd64460ecb36c6b1cf08d7c221038974.html"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\7543eb88a74a54a38602af9426049621bd64460ecb36c6b1cf08d7c221038974.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Web-Fake-CloudOffice-Modal-Phishing", "Web-DOM-Steganography-Downloader"]
coercion_mechanisms: ["microsoft-word-online-cloud-view-brand-impersonation", "legitimate-chrome-webstore-details-button-trust-anchor"]
evasion_techniques: ["2px-micro-font-reversed-base64-dom-uri", "official-microsoft-favicon-and-wikimedia-logo-hotlink"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Web 2024-03 Pikabot 高仿 Microsoft Word Online 弹窗 HTML eao4.html（2px 隐形逆序 Base64 DOM 隐写 + 真 Chrome 商店假按钮实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `7543eb88a74a54a38602af9426049621bd64460ecb36c6b1cf08d7c221038974` |
| **归档 SHA-256（MalwareBazaar）** | `7543eb88a74a54a38602af9426049621bd64460ecb36c6b1cf08d7c221038974` |
| **原始文件名 / 类型** | `eao4.html` / `html`（`5,553` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Web` / `Pikabot-FakeWordOnline-HTML` |
| **首次捕获日期 / 情报标签** | `2024-03-27` / `html, Pikabot, ta577, tr` |
| **本地解包实样路径** | [7543eb88a74a54a38602af9426049621bd64460ecb36c6b1cf08d7c221038974.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/7543eb88a74a54a3/7543eb88a74a54a38602af9426049621bd64460ecb36c6b1cf08d7c221038974.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7543eb88a74a54a3\7543eb88a74a54a38602af9426049621bd64460ecb36c6b1cf08d7c221038974.html`) |
| **本地原始加密归档路径** | [7543eb88a74a54a38602af9426049621bd64460ecb36c6b1cf08d7c221038974.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/7543eb88a74a54a38602af9426049621bd64460ecb36c6b1cf08d7c221038974.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\7543eb88a74a54a38602af9426049621bd64460ecb36c6b1cf08d7c221038974.zip`) |
| **挂载父页面** | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实样深度逆向摘要

2024-03-27 捕获的极具交互心理设计的 **`Pikabot` 高仿 `Word Online` 钓鱼下载页 `eao4.html`**。该页面堪称“合法信任锚点混搭”典范：直接热链微软官网 `favicon.ico` 与维基百科官方 Word Logo，展示 `© Microsoft 2024` 模态框并放置两个并排按钮——次按钮 **`Details` 竟然指向真实的 Google Chrome 网上应用店官方 Word Online 扩展页**（供起疑用户核验真伪！），而主蓝按钮 **`Cloud View`** 则暗中读取隐藏在 `<div id="uri" style="font-size: 2px;">=JsJXduYjMuMDMfRnbl1Wdj9GZ9knclVXcv8iOz1WLoNmchV2c</div>` 里的**逆序 Base64 恶意下载地址**触发 `Pikabot` 投放！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`html` / `5,553` 字节
- **提取网络指标（已去活）**：`hxxps://chromewebstore[.]google[.]com/detail/word-online/fiombg, hxxps://chromewebstore[.]google[.]com/detail/word-online/fiombgjlkfpdpkbhfioofeeinbehmajg?hl=en, hxxps://code[.]jquery[.]com/jquery-3[.]7[.]1[.]min[.]js, hxxps://jasonfnorth[.]com/assets/images/background[.]gif`
- 2px 极微字体 DOM 逆序 Base64 隐写：`<div id="uri" style="font-size: 2px;">=JsJXduYj...V2c</div>` 刻意将 `=` 置于开头，规避静态 `https://` 与正向 Base64 扫描。
- 真假双按钮信任操纵：次按钮外链真 `chromewebstore[.]google[.]com/detail/word-online/...`，主按钮 `Cloud View` 诱导下载恶意归档。

## 4. 真实诱导与攻击链还原

受害者打开邮件附件或落地页 `eao4.html` -> 看到高仿真 Microsoft Word Online `Cloud View` 弹窗且 `Details` 真能跳转 Chrome 商店 -> 彻底放松警惕点击蓝色 `Cloud View` -> 下载执行 `Pikabot` 窃取企业邮箱与域控凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`page-tagger` 与 `3B-Agent` 针对“本地打开/非微软域渲染 `© Microsoft` Word Online 模态框 + 极微字体（`2px`）隐藏逆序 Base64 `div#uri`”精准识别并拦截。
