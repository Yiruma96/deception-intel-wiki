---
title: "俄 GRU APT28 定向乌克兰 UKR.NET 邮箱钓鱼页 report.html（60KB Base64 data:text/html Iframe 本地克隆登录框实样）"
type: sample_analysis
track: "密码框诱导"
platform: "Web"
family: "APT28 (Forest Blizzard / UKR.NET Phish)"
sha256: "8d6a24eac7a90860edaf6721856ff11ce0cff9dd3dc9c2b546a3fdf9d15be4ed"
first_seen: "2024-01-22"
source_pool: "live_malwarebazaar"
parent_event: "[APT] APT28借高仿UKR.NET网页邮箱登录框与PDF链接窃取政军凭据.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8d6a24eac7a90860\8d6a24eac7a90860edaf6721856ff11ce0cff9dd3dc9c2b546a3fdf9d15be4ed.html"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8d6a24eac7a90860edaf6721856ff11ce0cff9dd3dc9c2b546a3fdf9d15be4ed.zip"
attack_surface: ["Web-DataURI-Base64-Iframe-Phish", "APT-Webmail-Credential-Harvest"]
coercion_mechanisms: ["ukrnet-national-webmail-pixel-clone", "official-favicon-logo-hotlinking"]
evasion_techniques: ["data-text-html-base64-iframe-rendering", "hotlinked-real-ukrnet-assets", "ukrainian-locale-system-font-clone"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
---

# 俄 GRU APT28 定向乌克兰 UKR.NET 邮箱钓鱼页 report.html（60KB Base64 data:text/html Iframe 本地克隆登录框实样）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `8d6a24eac7a90860edaf6721856ff11ce0cff9dd3dc9c2b546a3fdf9d15be4ed` |
| **原始交付文件名 / 归档** | `report.html` |
| **归属家族 / 赛道** | `APT28 (Forest Blizzard / UKR.NET Phish)` / **密码框诱导**（`Web`） |
| **首次捕获 / 归档日期** | `2024-01-22`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `60,458` 字节 |
| **本地落盘路径（永久留存）** | [8d6a24eac7a90860edaf6721856ff11ce0cff9dd3dc9c2b546a3fdf9d15be4ed.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/8d6a24eac7a90860/8d6a24eac7a90860edaf6721856ff11ce0cff9dd3dc9c2b546a3fdf9d15be4ed.html) |
| **本地归档路径** | [8d6a24eac7a90860edaf6721856ff11ce0cff9dd3dc9c2b546a3fdf9d15be4ed.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/8d6a24eac7a90860edaf6721856ff11ce0cff9dd3dc9c2b546a3fdf9d15be4ed.zip) |
| **父级事件档案** | [[[APT] APT28借高仿UKR.NET网页邮箱登录框与PDF链接窃取政军凭据]] |

## 2. 核心发现摘要

俄罗斯总参谋部情报总局（GRU）关联 **`APT28`（Forest Blizzard）** 针对乌克兰军政人员的真实离线钓鱼 HTML 实样 `report.html`（60.4 KB，MalwareBazaar 标签 `APT28 / UKR`）。页面直链乌克兰国民邮箱 `UKR.NET` 真实图标与徽标（`accounts[.]ukr[.]net/login/favicon[.]ico`、`upst[.]fwdcdn[.]com/img/top-logo-ua-mod3[.]gif`）及高仿域 `accounts[.]ukr[.]com`，并将完整登录表单页编码为巨型 Base64 字符串通过 **`ifrm.setAttribute("src", 'data:text/html;base64,'+content)`** 动态注入全屏无边框 `<iframe>`，使纯 HTML 静态扫描器根本看不到 `<input type="password">` 标签！

## 3. 逆向与静态结构实证

- 零明文 `<input>` 的 Base64 Iframe 登录框渲染：外层 60 KB HTML 尾部执行 `document.createElement("iframe")` 并赋值 `data:text/html;base64,...` 挂载到 `#window`，规避静态检测密码表单的邮件安全网关。
- 像素级官方资产热链 + 顶级域仿冒：同时混用真实 `accounts[.]ukr[.]net` 图标与仿冒域名 `accounts[.]ukr[.]com`（`.net` 换 `.com`），搭配 `lang="uk"` 乌克兰语界面实现高仿真伪装。

## 4. 完整诱导与攻击链还原

以涉军政报告附件发送 `report.html` -> 受害者本地打开后页面动态通过 `data:text/html;base64` 渲染像素级 `UKR.NET` 会话过期登录弹窗 -> 键入邮箱密码后即被回传 GRU 控制端用于邮箱接管与后续情报窃取。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Web-DataURI-Base64-Iframe-Phish`, `APT-Webmail-Credential-Harvest`
- **诱导心理机制**：`ukrnet-national-webmail-pixel-clone`, `official-favicon-logo-hotlinking`
- **对抗逃逸特征**：`data-text-html-base64-iframe-rendering`, `hotlinked-real-ukrnet-assets`, `ukrainian-locale-system-font-clone`
- **分层落地判定**：`SG` 针对本地 HTML 内嵌超长 Base64 构造 `iframe.src = 'data:text/html;base64,...'` 并热链 `accounts.ukr.net` 等知名邮箱图标直接判黑；`page-tagger` 穿透 `data:` Iframe 识别渲染出的 `UKR.NET` 密码表单与 `file://` 本地打开环境矛盾；`3B-Agent` 精准阻断。
