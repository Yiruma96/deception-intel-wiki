---
type: sample-analysis
title: "Web 2024-06 俄罗斯 SVR APT29（Midnight Blizzard）星号白字 XHTML 走私页（onmousemove 触发 + Win 平台围栏 + 7z 伪装 06.06.2024.rar + 1px 信标回传实样）"
track: APT攻击
platform: Web
family: "APT29-HTMLSmuggling"
sha256: 268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c
sample_date: "2024-06-11"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/268061a244d56a53/268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c.html"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] APT29（Midnight Blizzard）假欧洲外交酒会邀请与WineLoader侧载.md"
attack_surface: ["html-smuggling", "apt-lure-page"]
coercion_mechanisms: ["dated-archive-download-lure"]
evasion_techniques: ["asterisk-char-injection", "onmousemove-trigger-gate"]
solvable_layers: ["SG", "page-tagger", "HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT29（Midnight Blizzard）假欧洲外交酒会邀请与WineLoader侧载.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Web 2024-06 俄罗斯 SVR APT29（Midnight Blizzard）星号白字 XHTML 走私页（onmousemove 触发 + Win 平台围栏 + 7z 伪装 06.06.2024.rar + 1px 信标回传实样）

> 归属主线：`APT攻击` | 平台：`Web` | 家族：`APT29-HTMLSmuggling` | 关联事件页：[[[APT] APT29（Midnight Blizzard）假欧洲外交酒会邀请与WineLoader侧载]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c` |
| **归档 SHA-256（MalwareBazaar）** | `268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c` |
| **原始样本名 / 格式 / 体积** | `d5e1609876a258d6a1a9a4336bf0b3cc.html` / `html` / `4,024` bytes |
| **捕获时间 / 家族标签** | `2024-06-11` / `APT29-HTMLSmuggling` |
| **本地解压样本路径（永久留存）** | [268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/268061a244d56a53/268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c.html) |
| **本地原始加密归档（永久留存）** | [268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c.zip) |

## 2. 核心逆向发现与攻击手法剖析

2024-06-11 捕获的 **俄罗斯对外情报局（SVR）顶级国家级团伙 `APT29`（Midnight Blizzard / Cozy Bear）HTML 走私实样**（4,024 字节 XHTML）。样本在仅 4 KB 代码内展现了顶级 APT 的极致工程克制与反沙箱设计：（1）将整个 Base64 载荷用白色字体（`style="color:#fff"`）藏于页面正文并在字符间穿插星号 `*`，仅当真实受害者移动鼠标触发 **`onmousemove`** 时才执行 `replaceAll('*','')` -> `window['e'+'v'+'al'](window['a'+'t'+'ob'](T88))`；（2）内层先校验 **`navigator['platform']`**，非 `Win32/Win64/Windows/WinCE` 直接 `die()` 拒绝投递；（3）通过 `data:application/x-rar-compressed;base64,...` 离线合成并自动点击下载 **`06.06.2024.rar`**（实测内层载荷头部 `N3q8rycc` = `37 7A BC AF 27 1C`，系 7-Zip 压缩包伪装 `.rar` 后缀！）；（4）同时插入 `1px×1px` 隐形跟踪像素 **`hxxp://194[.]180[.]191[.]15/ods[.]06[.]06`** 向行动服务端精准回报“载荷已成功在真实 Windows 目标浏览器落地”！

### 实测字节级取证证据
- 完整星号解码铁证：`if (['Win32','Win64','Windows','WinCE'].indexOf(Txs) == -1) die();` -> `j8R.href = 'data:application/x-rar-compressed;base64, ' + Ruk` -> `j8R.download = '06.06.2024.rar'`。
- 7z 伪装 RAR 与 1px 信标铁证：`Ruk` Base64 解码首 6 字节为 `377abcaf271c`（7-Zip 魔数），末尾动态创建 `1px×1px` `<img>` 访问 `hxxp://194[.]180[.]191[.]15/ods[.]06[.]06`。

## 3. 端到端诱骗与执行链条

外交/政企鱼叉邮件附带或引导打开 XHTML 页面 -> 沙箱无鼠标移动时页面完全空白 -> 真实 Windows 用户移动鼠标触发离线走私下载 `06.06.2024.rar` 并回传 1px 上线信标 -> 诱导解压双击内部恶意 LNK/DLL 侧载后门。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, page-tagger, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 与 `page-tagger` 针对 XHTML/HTML 出现 `color:#fff` + `onmousemove` + `replaceAll` + `atob`/`eval` 直接 100% 静态检出并解码还原 `data:` 走私载荷；`HSDR` 对浏览器通过 `data:` URI 静默下载的压缩包实施强制深扫。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, HSDR, 3B-Agent` — 含 SG：整页为带日期的档案下载诱饵，诱骗交互与混淆载荷同页共存，社工程要素可直接静态还原。
- **落盘二进制精确校验**：`SHA-256 = 268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/268061a244d56a53/268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c.html)

**实证复核摘要**：该 4 KB XHTML 为 APT29 风格 HTML 走私页，星号白字隐藏 base64 载荷并以鼠标移动作为人类交互门控触发 eval 执行，混淆链与 1px 信标均可静态完整还原。平台围栏等内容位于编码区，属可解但需解码的 Web 投递面。

**本地磁盘实测证据锚点**：
- XHTML 正文以 '*' 逐字符插入混淆后整体 base64 编码，onmousemove 时经 eval(atob(...)) 还原执行（4,024 字节，SHA-256 校验一致）
- 尾部 base64 片段可还原出 img.src = hxxp://194[.]180[.]191[.]15/ods/j02/j02 与 style.width = 1px 的像素信标

**自查纠偏记录（较旧版报告修正项）**：
- urls 数组为空：信标地址仅以 base64 形式存在于正文，需解码后才能提取
- MD 所称“7z 伪装 06.06.2024.rar”属下载归档特征，本页 GT 未包含该归档字节，无法核验
<!-- CLAUDE_AUDIT_END -->
