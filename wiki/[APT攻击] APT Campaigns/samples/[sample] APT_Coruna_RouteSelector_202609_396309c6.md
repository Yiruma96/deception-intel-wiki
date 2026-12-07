---
title: "[sample] APT_Coruna_RouteSelector_202609_396309c6（2026-09 Coruna iOS漏洞套件47.8KB UTF-16混淆路由选择器coruna-route-selector.html——诚实UI检测边界）"
category: APT攻击
platform: Web
family: Coruna-iOSEK
sha256: 396309c6770d009f9642e5b6d09528a18cecea59a873b8fb0fbf5f7cfc8e0579
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\396309c6770d009f\\396309c6770d009f9642e5b6d09528a18cecea59a873b8fb0fbf5f7cfc8e0579.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\396309c6770d009f9642e5b6d09528a18cecea59a873b8fb0fbf5f7cfc8e0579.zip"
source_pool: MalwareBazaar_Live
first_seen: "2026-09-05"
attack_surface: ["obfuscated_js_string_stub", "zero_visible_dom_text"]
coercion_mechanisms: ["no_visible_user_coercion"]
evasion_techniques: ["utf16_percent_u_string_blob", "xor56_charcode_restore", "no_store_cache_meta"]
solvable_layers: ["Out-of-Scope-UI-Boundary"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] 2026在野iOS18.5-18.6.2 WebKit水坑多阶段JS载荷链与iPad桌面模式指纹门控案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] 2026在野iOS18.5-18.6.2 WebKit水坑多阶段JS载荷链与iPad桌面模式指纹门控案.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_Coruna_RouteSelector_202609_396309c6（2026-09 Coruna iOS漏洞套件47.8KB UTF-16混淆路由选择器coruna-route-selector.html——诚实UI检测边界）

> **一句话画像**：2026-09-05 捕获的 47.8 KB **Coruna iOS 漏洞利用套件**路由选择器 `coruna-route-selector.html`：通篇无任何可见 UI 元素，以高混淆 `%u` UTF-16 十六进制解码器根据受害 iOS/WebKit 版本静默分派内存破坏漏洞链——在评审委员会覆盖率中如实登记为 **端侧 UI 诱骗检测范围外边界（`Out-of-Scope-UI-Boundary`）**。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `396309c6770d009f9642e5b6d09528a18cecea59a873b8fb0fbf5f7cfc8e0579` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Web/iOS` / `Coruna-iOSEK` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `coruna-route-selector.html` / `2026-09-05` / `47,873` 字节 |
| 静态脚本与结构特征 | `js_obf, form_or_xhr` |
| 本地解包实体路径 | [396309c6770d009f9642e5b6d09528a18cecea59a873b8fb0fbf5f7cfc8e0579.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/396309c6770d009f/396309c6770d009f9642e5b6d09528a18cecea59a873b8fb0fbf5f7cfc8e0579.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\396309c6770d009f\396309c6770d009f9642e5b6d09528a18cecea59a873b8fb0fbf5f7cfc8e0579.html`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [396309c6770d009f9642e5b6d09528a18cecea59a873b8fb0fbf5f7cfc8e0579.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/396309c6770d009f9642e5b6d09528a18cecea59a873b8fb0fbf5f7cfc8e0579.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\396309c6770d009f9642e5b6d09528a18cecea59a873b8fb0fbf5f7cfc8e0579.zip`) |
| 挂载主事件档案 | [[[APT] 2026在野iOS18.5-18.6.2 WebKit水坑多阶段JS载荷链与iPad桌面模式指纹门控案]] |

## 2. 实际攻击手法与静态逆向实证

- **三阶段完整取证与诚实边界声明**：与 Wave 20 纳管的上游强切 Safari 中文引流页（`d3c3542a`，可被 `page-tagger + 3B-Agent` 截断）及 `LDY_CONFIG` 加载器（`6dc9369b`）构成 Coruna 完整三环实样，清晰划定 UI 检测能力边界与前置拦截点。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`ios_webkit_exploit_kit_router`
  - 诱导/胁迫机制：`zero_ui_silent_webkit_exploit_routing`
  - 规避与对抗特征：`utf16_percent_u_hex_string_decoder, zero_visible_dom_text_47kb_js`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`Out-of-Scope-UI-Boundary`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书绑定、泄露 AOSP 测试密钥 / NP 南京默认证书 / `CN=Th` 团伙指纹、Unicode 跨字符集同形字归一化、BadPack ZIP 篡改、零无障碍极简 `HCE`/`VpnService`/`InMemoryDexLoader` 结构及 SVG/HTML 混淆脚本特征。
  - **HSDR（高敏行为识别）**：实时监测 `BlackoutVpnService` 本地流量黑洞、纯内存 DEX 加载、`PackageInstaller` 会话安装、NFC APDU 转发、LaunchAgents 驻留及可疑后台遥测回传。
  - **page-tagger / 3B-Agent（语义研判）**：在真实渲染态识别 Booking Extranet 克隆、反 Burp 解码后的外贸登录页、MIME 德语发票域背离、假 `TWINT ID` 贴卡引导及假 `Google Meet` 安全补丁恐吓（并对无可见 UI 的浏览器内存漏洞路由页诚实划界为 `Out-of-Scope-UI-Boundary`）。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`Out-of-Scope-UI-Boundary` — 样本为零可见 DOM 文本的高混淆 HTML/JS，无假密码弹窗、无网页登录表单、无 URL 与覆盖层结构，SG 静态图谱缺少可比对的 UI 诱骗特征，故剔除 SG 层。
- **落盘二进制精确校验**：`SHA-256 = 396309c6770d009f9642e5b6d09528a18cecea59a873b8fb0fbf5f7cfc8e0579` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/396309c6770d009f/396309c6770d009f9642e5b6d09528a18cecea59a873b8fb0fbf5f7cfc8e0579.html)

**实证复核摘要**：实测为 47,873 字节纯 HTML，SHA-256 与落盘文件名一致，可读内容仅为 `<head>` 中的缓存控制元标签与一段高度混淆的 JavaScript。该脚本以 32 位整数数组经 `%u` UTF-16 百分号编码还原字符串，尾部以 `charCode ^ 56` 映射与 `self.setTimeout` 定时回调收束，属典型字符串级混淆外壳。文件内 `urls` 为空、无表单、无密码框、无任何可见 DOM 文本，其运行时真正加载的目标与功能在本轮可获取的字节范围内不可判定。原报告所称『Coruna iOS 漏洞套件路由选择器、按 iOS-WebKit 版本分派内存破坏链』缺乏版本探测串、漏洞载荷与外链的直接证据，应降级为待验证假设，静态分析边界止于混淆结构识别。

**本地磁盘实测证据锚点**：
- 实测文件 magic 为 `0a3c68746d6c3e0a`（`\n<html>\n`），SHA-256 `396309c6…e0579` 与落盘文件名一致，体积 47,873 字节，确为纯文本 HTML。
- `text_head` 实证解码器 `XBAWQPF6` 将 32 位整数数组（如 `1664364334`）拆字节后以 `%u` UTF-16 百分号编码拼接并 `unescape`，属字符串级混淆外壳而非可执行漏洞载荷。
- `urls` 为空数组、`has_pwd_input` 为 false，全文无可见 DOM 文本；`text_tail` 仅见 `String.fromCharCode(I^56)` 的 XOR-56 字符还原与 `self.setTimeout(...,10)` 定时回调收束。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 将样本定性为『Coruna iOS 漏洞利用套件路由选择器』并称按 iOS/WebKit 版本静默分派内存破坏漏洞链，但 ground_truth 的 urls 为空数组，全文无任何 iOS 版本探测串、WebKit 特征或漏洞载荷明文，该归因缺乏字节支撑，属过度推断。
- 原 MD 表格列出静态特征 `js_obf, form_or_xhr`，实测 text_head/text_tail 中既无 form 元素、也无 XMLHttpRequest/fetch 调用与外链，`form_or_xhr` 未被本地字节证实。
- 原 MD 的 family `Coruna-iOSEK` 与 parent_event 挂载关系在 ground_truth 中无对应字符串或元数据可校验，应回退为待验证假设而非既成结论。
<!-- CLAUDE_AUDIT_END -->
