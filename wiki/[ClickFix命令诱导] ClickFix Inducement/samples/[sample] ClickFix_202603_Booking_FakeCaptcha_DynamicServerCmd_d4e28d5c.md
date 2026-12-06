---
title: "ClickFix 2026-03 Booking 假人机校验页（服务端动态下发剪贴板指令 + 全局 copy 事件劫持实样）"
type: sample_analysis
track: "ClickFix"
platform: "Windows"
family: "Booking-ClickFix-FakeCaptcha"
sha256: "d4e28d5cfe20cb35af70f03deb0855247fdc388108163d1c733beb49cb849c53"
first_seen: "2026-03-18"
source_pool: "live_malwarebazaar"
parent_event: "[事件] ClickFix 假Booking.com酒店客服订单异常与住客二次盗刷攻击.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d4e28d5cfe20cb35\d4e28d5cfe20cb35af70f03deb0855247fdc388108163d1c733beb49cb849c53.html"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d4e28d5cfe20cb35af70f03deb0855247fdc388108163d1c733beb49cb849c53.zip"
attack_surface: ["Web-ClickFix-Clipboard", "Web-FakeCaptcha-Social-Engineering"]
coercion_mechanisms: ["fake-human-verification-captcha", "hotel-booking-urgency-lure"]
evasion_techniques: ["server-side-dynamic-command-fetch", "global-copy-event-hijack", "contextmenu-rightclick-blocking"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# ClickFix 2026-03 Booking 假人机校验页（服务端动态下发剪贴板指令 + 全局 copy 事件劫持实样）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `d4e28d5cfe20cb35af70f03deb0855247fdc388108163d1c733beb49cb849c53` |
| **原始交付文件名 / 归档** | `d4e28d5cfe20cb35af70f03deb0855247fdc388108163d1c733beb49cb849c53.html` |
| **归属家族 / 赛道** | `Booking-ClickFix-FakeCaptcha` / **ClickFix**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-03-18`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `19,648` 字节 |
| **本地落盘路径（永久留存）** | [d4e28d5cfe20cb35af70f03deb0855247fdc388108163d1c733beb49cb849c53.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d4e28d5cfe20cb35/d4e28d5cfe20cb35af70f03deb0855247fdc388108163d1c733beb49cb849c53.html) |
| **本地归档路径** | [d4e28d5cfe20cb35af70f03deb0855247fdc388108163d1c733beb49cb849c53.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/d4e28d5cfe20cb35af70f03deb0855247fdc388108163d1c733beb49cb849c53.zip) |
| **父级事件档案** | [[[事件] ClickFix 假Booking.com酒店客服订单异常与住客二次盗刷攻击]] |

## 2. 核心发现摘要

2026-03-18 捕获的 19 KB `Booking.com` 假人机校验 ClickFix 页面（`d4e28d5c`，标题 `Checking if you are human`，关联域标签 `asmweosiqsaaw-com`）。不同于早期将 PowerShell/mshta 指令硬编码在 HTML 中的做法，本样本升级为**云端动态拉取指令架构**（`CommandFromServer()` 请求 `?command=1` 获取 `data.command`），静态页面中完全看不到最终恶意命令；同时挂载全局 `copy` 事件劫持与右键菜单禁用（`contextmenu`），确保受害者任何复制操作均被替换为云端最新攻击载荷。

## 3. 逆向与静态结构实证

- 载荷云端解耦（Anti-Static）：HTML 源码初始化 `command = ''`，运行期向服务端 `?command=1` 动态请求 `data.command`，攻击者可随时轮换远控家族、按 IP/UA 地理围栏返回空字符串规避沙箱抓取。
- 全局剪贴板劫持 + 禁用审查：注册全局 `copy` 监听强制覆写剪贴板（保留调试日志 `Global copy intercepted (IE), command set to clipboard`），并拦截 `contextmenu` 防止受害者右键查看网页源码。
- 2026 Booking 钓鱼链实证：与 Wave 30（`08e2c3c6`）及 Wave 36（`91132067`/`df31bc86`）共同印证针对酒店前台的 Booking ClickFix 已演进出完整的云端动态下发与统计回传体系。

## 4. 完整诱导与攻击链还原

酒店客服点击“订单核验”链接进入假人机校验页 -> 页面后台按访客指纹向 `?command=1` 拉取当前有效命令 -> 引导按步骤复制并按下 `Win+R` 粘贴运行 -> 植入窃密/远控载荷盗取酒店后台与住客信用卡信息。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Web-ClickFix-Clipboard`, `Web-FakeCaptcha-Social-Engineering`
- **诱导心理机制**：`fake-human-verification-captcha`, `hotel-booking-urgency-lure`
- **对抗逃逸特征**：`server-side-dynamic-command-fetch`, `global-copy-event-hijack`, `contextmenu-rightclick-blocking`
- **分层落地判定**：`SG` 针对假 Captcha 页面同时含 `?command=1` 动态指令拉取 + 全局 `copy` 事件覆盖剪贴板 + `contextmenu` 禁用特征判黑（无需看到静态 PowerShell 原文）；`page-tagger` 识别“Checking if you are human + Win+R 键盘指引”；`HSDR` 与 `3B-Agent` 在端侧 `Win+R` 运行框拦截来源为浏览器剪贴板的命令执行。
