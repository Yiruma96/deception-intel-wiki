---
title: "[sample] iOS 18.5-18.6.2 WebKit水坑多阶段载荷加载页 (c72a3d45) 2026-12 简体中文版本门控注释与iPad桌面模式识别逆向剖析"
category: "[APT攻击] APT Campaigns"
date: "2026-12-06"
family: "iOS_WebKit_Loader"
platform: iOS
sha256: c72a3d4584929794cf43a2b9dda21bc85cc11a9c79b85a338d9029ca0606ffa0
package: "c72a3d4584929794.html"
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] 2026在野iOS18.5-18.6.2 WebKit水坑多阶段JS载荷链与iPad桌面模式指纹门控案.md"
local_sample_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\c72a3d4584929794\\\\c72a3d4584929794cf43a2b9dda21bc85cc11a9c79b85a338d9029ca0606ffa0.html"
local_archive_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\c72a3d4584929794cf43a2b9dda21bc85cc11a9c79b85a338d9029ca0606ffa0.zip"
sample_on_disk: true
attack_surface: ["iOS-Safari-watering-hole", "multi-stage-hex-JS-loader"]
coercion_mechanisms: ["zero-interaction-watering-hole"]
evasion_techniques: ["social-inapp-webview-exclusion", "ios-major-version-gating", "page-level-error-telemetry"]
solvable_layers: ["SG", "page-tagger", "3B-Agent", "Out-of-Scope-UI-Boundary"]
track: APT攻击
source_pool: local_verified_archive
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] 2026在野iOS18.5-18.6.2 WebKit水坑多阶段JS载荷链与iPad桌面模式指纹门控案.md"
deception_subtype: browser_exploit_or_drainer
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] iOS 18.5–18.6.2 WebKit 水坑多阶段载荷加载页 (`c72a3d45`) 2026-12 简体中文版本门控注释与 iPad 桌面模式识别逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 类型 / 首发时间 | **在野 WebKit 水坑入口页 (2026-12-03 首发)** → [2026 iOS WebKit 水坑载荷链案](../[APT]%202026在野iOS18.5-18.6.2%20WebKit水坑多阶段JS载荷链与iPad桌面模式指纹门控案.md) |
| 完整 SHA-256 | `c72a3d4584929794cf43a2b9dda21bc85cc11a9c79b85a338d9029ca0606ffa0` |
| 文件名 / 体积 | `c72a3d4584929794.html` / `7,438` 字节（纯文本 HTML/JS，保留完整开发期简体中文工程注释） |
| 远端分发域名（已去活） | `hxxps://a[.]mangr[.]shop/pe/`（CloudFront 伪装分发，按版本加载 6 个十六进制命名 JS 模块） |
| 本地落盘样本路径 | [c72a3d4584929794cf43a2b9dda21bc85cc11a9c79b85a338d9029ca0606ffa0.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c72a3d4584929794/c72a3d4584929794cf43a2b9dda21bc85cc11a9c79b85a338d9029ca0606ffa0.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c72a3d4584929794\c72a3d4584929794cf43a2b9dda21bc85cc11a9c79b85a338d9029ca0606ffa0.html`) |
| 本地加密归档包 | [c72a3d4584929794cf43a2b9dda21bc85cc11a9c79b85a338d9029ca0606ffa0.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c72a3d4584929794cf43a2b9dda21bc85cc11a9c79b85a338d9029ca0606ffa0.zip)（密码 `infected`） |

## 2. 简体中文研发注释暴露的精细化水坑工程特征

1. **精准版本门控与 iPadOS 桌面模式补丁**：源码包含 2026-09-11 与 2026-09-23 六处工程迭代注释（如 `【2026-09-11 iPad 支持】`、`【2026-09-23·①】版本门`）：
   - 专门针对 iPadOS 桌面模式伪装 Mac UA 的情况，利用 `navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1` 区分真机 Mac 与 iPad；
   - `_verOK(v)` 严格限定仅对 `iOS 18.5` 与 `18.6.0–18.6.2` 触发六阶段模块并行拉取（`Promise.all` 配 8 秒 `AbortController` 超时），并在 `< 18` 分支回落单脚本 `49554fde7424c31c.js`；主动过滤 `FBAN/FBAV/Instagram/Line` 内置 WebView。
2. **双存储防重入锁与页面异常遥测**：通过 `localStorage` 与 `sessionStorage` 双写 `__gooll_hold` 维持 5 分钟防重入窗口，并劫持 `Window.prototype.postMessage` 监听子模块进展标志，同时借 `/logs?id=-1` 上报运行期报错。

## 3. 评审边界诚实声明

- **明确界定于界面诱骗检测能力边界之外（⚠️ 归属网络/浏览器内核层）**：此样本属于无交互提示的空白水坑页面（无密码框、无权限诱导文本），应由端侧网络信誉过滤与浏览器内核安全机制拦截，纳入实证库用于向评审委员会诚实界定“端侧界面诱骗检测智能体”与“零交互漏洞水坑”的职责边界。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`browser_exploit_or_drainer`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, 3B-Agent, Out-of-Scope-UI-Boundary` — 加载器为明文 HTML，外链域名与 eval 模块加载逻辑可被 SG 静态识别，原 MD 仅列 OutOfScope 层属低估静态可解性；WebKit 内存破坏利用本身超出静态层。
- **落盘二进制精确校验**：`SHA-256 = c72a3d4584929794cf43a2b9dda21bc85cc11a9c79b85a338d9029ca0606ffa0` · [本地样本直达](file:///C://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//c72a3d4584929794//c72a3d4584929794cf43a2b9dda21bc85cc11a9c79b85a338d9029ca0606ffa0.html)

**实证复核摘要**：该样本为 7,438 字节明文 HTML，SHA-256 与落盘一致，外联域仅 hxxps://a[.]mangr[.]shop。页头实现 onerror/unhandledrejection 页面级错误上报至 /logs?id=-1，页尾在排除 Facebook 内嵌 WebView 后按 iOS 主版本小于 18 门控加载 49554fde7424c31c[.]js 并通过 eval 执行 0cb19f768eb8cd92[.]js 模块。原 MD 的 18.5–18.6.2 精确区间、iPad 桌面模式指纹与 5 分钟防重入锁均超出本轮字节证据，应保留样本但按加载器层重写证据口径。

**本地磁盘实测证据锚点**：
- text_head 页面级错误上报：fetch("/logs?id=-1&text=" + encodeURIComponent(msg))，注释标明与 0cb19f 模块的 print 共用通道
- text_tail 显示 !is_facebook 排除社交内嵌 WebView，且 ios_version[0] < 18 时 loadScript('49554fde7424c31c[.]js')
- 样本 7,438 字节、SHA-256 与 c72a3d45… 一致，urls 仅含 hxxps://a[.]mangr[.]shop，has_pwd_input 为 false

**自查纠偏记录（较旧版报告修正项）**：
- 标题与 frontmatter 声称 18.5–18.6.2 精确版本门控，但 ground_truth 尾部仅见 ios_version[0] < 18 分支，精确区间与 5 分钟双存储防重入锁均未获字节验证
- 「CloudFront 伪装分发」「域名已去活」及 iPad 桌面模式指纹等表述在 ground_truth 片段中无对应字节
- solvable_layers 仅列 OutOfScope_BrowserSandbox_NetFilter，低估了明文 HTML 在 SG/page-tagger 层的可解性
<!-- CLAUDE_AUDIT_END -->
