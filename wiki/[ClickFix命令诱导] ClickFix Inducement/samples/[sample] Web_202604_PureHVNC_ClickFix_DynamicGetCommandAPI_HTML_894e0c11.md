---
title: "Web 2026-04 PureHVNC 动态指令接口 ClickFix HTML（?get_command=1 云端按需下发剪贴板载荷实样）"
type: sample-analysis
track: "ClickFix"
platform: "Web"
family: "PureHVNC-ClickFix-Dynamic"
sha256: "894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08"
first_seen: "2026-04-24"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\894e0c11f59eef69\894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.html"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.zip"
parent_page: "[事件] Booking.com I Paid Twice酒店后台住客投诉跳转ClickFix植入PureRAT.md"
attack_surface: ["Web-ClickFix-FakeCaptcha", "Web-Dynamic-Clipboard-Injection"]
coercion_mechanisms: ["checking-if-you-are-human-fake-captcha", "guided-winr-clipboard-paste-execution"]
evasion_techniques: ["random-path-get-command-1-dynamic-api", "zero-static-shell-command-in-html", "no-cache-anti-crawl-headers", "dual-execcommand-clipboarddata-copy"]
solvable_layers: ["HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Web 2026-04 PureHVNC 动态指令接口 ClickFix HTML（?get_command=1 云端按需下发剪贴板载荷实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08` |
| **归档 SHA-256（MalwareBazaar）** | `894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08` |
| **原始文件名 / 类型** | `894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.html` / `html`（`20,092` B） |
| **所属赛道 / 平台 / 家族** | `ClickFix` / `Web` / `PureHVNC-ClickFix-Dynamic` |
| **首次捕获日期 / 情报标签** | `2026-04-24` / `booking, halfmillion-iq-com, html, nisuwyyyqsafdas-com, PureHVNC` |
| **本地解包实样路径** | [894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/894e0c11f59eef69/894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\894e0c11f59eef69\894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.html`) |
| **本地原始加密归档路径** | [894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.zip`) |
| **挂载父页面** | [[[事件] Booking.com I Paid Twice酒店后台住客投诉跳转ClickFix植入PureRAT]] |

## 2. 实样深度逆向摘要

2026-04-24 实时捕获的 **`PureHVNC` 远控投递用服务端动态 ClickFix 页面**（`Checking if you are human`，20 KB，同期见独立随机路径孪生 `vp32ssdaq.html`）。与第 43 波俄语套件共同构成 **“2026 ClickFix 全面转向零静态命令动态接口”** 的双重实证：页面源码完全不含 PowerShell/MSHTA 明文，仅通过随机高熵路径 **`fetch('/KWwf4yRNETqNAFJKPoRVEos9C10-1HrzbjhTVo3Yr2jbFeRgUKH?get_command=1')`** 携带 `window.location.hostname` 动态换取一次性恶意命令行，再用 `execCommand('copy')` 与 `clipboardData.setData('text/plain', command)` 写入剪贴板诱导用户按 `Win+R` 执行，最终部署 `PureHVNC` 隐藏桌面远控。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`html` / `20,092` 字节
- **页面标题**：`Checking if you are human`
- **静态检测标记**：`svg_script, clickfix`
- 随机高熵 API 动态下发剪贴板载荷：`fetch('/KWwf4yRNET...RgUKH?get_command=1')` 配合 `Cache-Control: no-cache, no-store, must-revalidate` 反缓存防取证。
- 跨活动通用动态化趋势实证：与第 43 波 `/get_captcha_text` 套件分属不同代码库却同样彻底移除 HTML 内静态恶意命令，证明该逃逸范式已在 ClickFix 生态普及。

## 4. 真实诱导与攻击链还原

以酒店/客服投诉钓鱼跳转假人机校验页 -> 点击复选框实时向随机路径 `?get_command=1` 拉取 `PureHVNC` 命令行注入剪贴板 -> 诱导按 `Win+R`、`Ctrl+V`、`Enter` -> 后台植入 `PureHVNC` 窃取企业后台会话与凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`page-tagger` 针对“假人机校验标题 + 异步 `fetch` 后立刻调用 `execCommand('copy')`/`clipboardData.setData` + 引导 `Win+R`”三元特征 100% 检出；`HSDR` 在剪贴板被粘贴至运行对话框执行时二次强拦截。
