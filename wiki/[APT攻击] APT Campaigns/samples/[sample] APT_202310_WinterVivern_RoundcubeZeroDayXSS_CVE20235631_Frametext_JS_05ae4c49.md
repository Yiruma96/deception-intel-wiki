---
title: "APT 2023-10 东欧 Winter Vivern（首次入库组织）Roundcube 网页邮箱零日 XSS 载荷 checkupdate.js（CVE-2023-5631 跨帧注入窃取全量邮件实样）"
type: sample-analysis
track: "APT攻击"
platform: "Web"
family: "WinterVivern-Roundcube-XSS"
sha256: "05ae4c495c10835af57430ca2dfed387aad221ff0651bbe17fc75bbd1f96369a"
first_seen: "2023-10-25"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\05ae4c495c10835a\05ae4c495c10835af57430ca2dfed387aad221ff0651bbe17fc75bbd1f96369a.js"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\05ae4c495c10835af57430ca2dfed387aad221ff0651bbe17fc75bbd1f96369a.zip"
parent_page: "[APT] Winter Vivern Roundcube邮件客户端SVG零日XSS静默窃密.md"
attack_surface: ["Web-Roundcube-ZeroDay-XSS-CVE20235631", "Webmail-Session-Mailbox-Exfiltration"]
coercion_mechanisms: ["zero-click-email-preview-svg-xss-trigger"]
evasion_techniques: ["iframe-parent-dom-frametext-script-injection", "27kb-base64-atob-roundcube-folder-harvester", "singleton-countprocessing-guard"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# APT 2023-10 东欧 Winter Vivern（首次入库组织）Roundcube 网页邮箱零日 XSS 载荷 checkupdate.js（CVE-2023-5631 跨帧注入窃取全量邮件实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `05ae4c495c10835af57430ca2dfed387aad221ff0651bbe17fc75bbd1f96369a` |
| **归档 SHA-256（MalwareBazaar）** | `05ae4c495c10835af57430ca2dfed387aad221ff0651bbe17fc75bbd1f96369a` |
| **原始文件名 / 类型** | `checkupdate.js` / `js`（`27,117` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Web` / `WinterVivern-Roundcube-XSS` |
| **首次捕获日期 / 情报标签** | `2023-10-25` / `js, WinterVivern` |
| **本地解包实样路径** | [05ae4c495c10835af57430ca2dfed387aad221ff0651bbe17fc75bbd1f96369a.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/05ae4c495c10835a/05ae4c495c10835af57430ca2dfed387aad221ff0651bbe17fc75bbd1f96369a.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\05ae4c495c10835a\05ae4c495c10835af57430ca2dfed387aad221ff0651bbe17fc75bbd1f96369a.js`) |
| **本地原始加密归档路径** | [05ae4c495c10835af57430ca2dfed387aad221ff0651bbe17fc75bbd1f96369a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/05ae4c495c10835af57430ca2dfed387aad221ff0651bbe17fc75bbd1f96369a.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\05ae4c495c10835af57430ca2dfed387aad221ff0651bbe17fc75bbd1f96369a.zip`) |
| **挂载父页面** | [[[APT] Winter Vivern Roundcube邮件客户端SVG零日XSS静默窃密]] |

## 2. 实样深度逆向摘要

2023-10-25 捕获的 **全库首例东欧亲俄 APT 组织 `Winter Vivern`（UAC-0114 / TA473）实战利用 Roundcube 网页邮箱零日 XSS 漏洞（`CVE-2023-5631`）窃取欧洲政府与外交官邮件的标志性载荷 `checkupdate.js`**（27,117 字节）！该脚本由恶意邮件中的特制 SVG 触发，立即检测并逃逸至父级窗口 **`window.parent.document`**，在父文档 `<body>` 动态注入 `<script id="frametext">` 并通过 `atob(jsBodyBase64)` 解码运行 27 KB 邮件收割器（`countprocessing` 防重入 + `var folders = []` 自动遍历并外传受害者 Roundcube 全部收件箱、发件箱与附件，全程零密码框、零点击交互！）。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `27,117` 字节
- **文件头魔数**：`0x69662821`
- CVE-2023-5631 跨帧注入源码铁证：`if(!window.parent.document.getElementById("frametext")){ ... var jsBodyContent = atob(jsBodyBase64); jsBodyElement.id = "frametext"; bodyElement.appendChild(jsBodyElement); }`，Base64 头部明文解出 `if(!countprocessing){ var countprocessing = 0; } ... var folders = [];`。
- 诚实说明防御启示：此类零点击 Webmail 漏洞 XSS 属于浏览器内 DOM 越权窃密，必须靠 `page-tagger` / 浏览器端内容安全策略（CSP）与异常跨帧 `<script>` 注入检测兜底。

## 4. 真实诱导与攻击链还原

向欧洲外交部/国防部官员发送含特制 SVG 的钓鱼邮件 -> 官员仅在 Roundcube 预览邮件即零点击触发 `CVE-2023-5631` -> 加载 `checkupdate.js` 向 `window.parent.document` 注入 `frametext` 脚本 -> 静默遍历全部邮箱文件夹外传敏感外交电报。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 静态命中 `window.parent.document.getElementById("frametext")` + 超大 `atob()` 跨帧 `<script>` 注入；`page-tagger` 与浏览器安全扩展监控 Webmail 域内异常 DOM 脚本注入及批量拉取邮箱文件夹 API 行为。
