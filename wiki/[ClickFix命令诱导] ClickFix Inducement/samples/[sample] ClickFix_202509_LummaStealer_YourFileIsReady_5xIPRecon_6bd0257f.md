---
title: "ClickFix 2025-09 LummaStealer 假下载准备页（五路公网 IP 指纹探针 + 伪造只读下载链接复制陷阱实样）"
type: sample_analysis
track: ClickFix命令诱导
platform: Web
family: "LummaStealer-ClickFix"
sha256: 6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a
first_seen: "2025-09-08"
source_pool: live_malwarebazaar
parent_event: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClickFix 仿冒浏览器验证与报错弹窗滥用 mshta 加载远控木马.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6bd0257f45b4ed35\\6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a.htm"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a.zip"
attack_surface: ["Web-Fake-Download-Page", "Clipboard-Copy-Lure"]
coercion_mechanisms: ["fake-download-progress-bar", "readonly-link-copy-trap"]
evasion_techniques: ["multi-endpoint-ip-recon", "service-worker-registration"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClickFix 仿冒浏览器验证与报错弹窗滥用 mshta 加载远控木马.md"
deception_subtype: clickfix_clipboard_lure
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# ClickFix 2025-09 LummaStealer 假下载准备页（五路公网 IP 指纹探针 + 伪造只读下载链接复制陷阱实样）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a` |
| **原始交付文件名 / 归档** | `Your file is ready!.htm` |
| **归属家族 / 赛道** | `LummaStealer-ClickFix` / **ClickFix**（`Windows`） |
| **首次捕获 / 归档日期** | `2025-09-08`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `16,993` 字节 |
| **本地落盘路径（永久留存）** | [6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a.htm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/6bd0257f45b4ed35/6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a.htm) |
| **本地归档路径** | [6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a.zip) |
| **父级事件档案** | [[[事件] ClickFix 仿冒浏览器验证与报错弹窗滥用 mshta 加载远控木马]] |

## 2. 核心发现摘要

2025-09-08 捕获的 16 KB `LummaStealer` ClickFix 伪下载就绪页面 `Your file is ready!.htm`（`6bd0257f`）。页面配置 `<meta name="robots" content="noindex">` 逃避搜索引擎收录，加载后依次通过 **5 个独立公网 IP 探测接口**（`icanhazip`、`ident.me`、`ipecho.net`、`ipecho.net/plain`、`tnedi.me`）执行 `spgfp()` 客户端指纹与出口 IP 识别，同时展示 800 ms 步进假下载进度条与只读文本框 `#setupLink`，诱导受害者复制实际已被脚本动态覆写为 `gotourl` 的 ClickFix 恶意命令。

## 3. 逆向与静态结构实证

- 五重冗余出口 IP 探针：同时嵌入 `ipv4[.]icanhazip[.]com`、`ipv4[.]ident[.]me`、`ipv4[.]ipecho[.]net`、`ipv4[.]tnedi[.]me` 等 5 个端点确保在任一探针被企业代理屏蔽时仍可完成受害者地域/云沙箱 ASN 判定。
- 只读输入框“所见非所得”陷阱：页面初始占位 `<input value="hxxps://yourdomain[.]com/setup[.]exe" id="setupLink" readonly />`，加载后动态赋值为 `gotourl` 并经 `navigator.clipboard.writeText(link.value)` 写入剪贴板，欺骗受害者以为自己复制的是下载链接。
- 进度条心理锚定：`setInterval(updateProgress, 800)` 制造文件正在云端打包校验的沉浸体验，诱导点击复制并执行修复指令。

## 4. 完整诱导与攻击链还原

下载站/SEO 投毒跳转至 `Your File is Getting Ready...` -> 后台 5 路探测 IP 过滤安全爬虫 -> 进度条满格后诱导复制文本框内容并在终端/`Win+R` 运行 -> 投递 `LummaStealer` 窃取全套浏览器凭据与钱包。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Web-ClickFix-Clipboard`, `Web-Fake-Download-Lure`
- **诱导心理机制**：`fake-file-download-progress-bar`, `readonly-setup-link-copy-trap`
- **对抗逃逸特征**：`five-redundant-ip-recon-endpoints`, `noindex-crawler-evasion`, `dynamic-gotourl-clipboard-overwrite`
- **分层落地判定**：`SG` 针对单 HTML 页面密集调用 3 个以上公网 IP 查询 API + 伪进度条 + `writeText` 覆写剪贴板组合快速预警；`page-tagger` 识别“假文件下载就绪 + 诱导终端粘贴”；`HSDR` 与 `3B-Agent` 联合在终端执行入口阻断 `LummaStealer` 落地。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`clickfix_clipboard_lure`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 页面标题与正文为“Your File is Getting Ready...”伪造下载准备界面并配合进度条动画，构成完整可读的社工诱导 UI 文本。
- **落盘二进制精确校验**：`SHA-256 = 6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6bd0257f45b4ed35/6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a.htm)

**实证复核摘要**：纯明文 ClickFix 落地页，字节级可完整判读：以伪造下载进度条施压、借只读链接复制与多处公网 IP 指纹探针完成受害者画像，四层防御均可覆盖，无需改写证据。

**本地磁盘实测证据锚点**：
- HTML 全文 printable_ratio=1.0，标题为 'Your File is Getting Ready...'，脚本以 setTimeout(300+random*400) 伪造进度百分比增长
- 页面预连接 hxxps://ipv4[.]icanhazip[.]com、hxxps://ipv6[.]icanhazip[.]com 等多路出口 IP 探针，并加载 /service-worker.js 与 code[.]jquery[.]com 脚本
<!-- CLAUDE_AUDIT_END -->
