---
type: sample-analysis
title: "iOS 2026-12 中文工程注释在野 iOS Safari 水坑加载框架（ios[.]qnios[.]cn 实样：2026-11-23 XHR 遥测监控 + iOS <18 版本门控加载 49554fde.js 实样）"
track: "APT攻击"
platform: "iOS"
family: "iOS-WebKit-WateringHole-HTML"
sha256: "3524aee50b3db3843f7e6296b93c7bf852cf7e542c269c57e9339a98ed5740e5"
sample_date: "2026-12-02"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3524aee50b3db384/3524aee50b3db3843f7e6296b93c7bf852cf7e542c269c57e9339a98ed5740e5.html"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/3524aee50b3db3843f7e6296b93c7bf852cf7e542c269c57e9339a98ed5740e5.zip"
parent_page: "[APT] 2026在野iOS18.5-18.6.2 WebKit水坑多阶段JS载荷链与iPad桌面模式指纹门控案.md"
attack_surface: ["iOS-Safari-WebKit-WateringHole", "Mobile-Browser-Exploit-Framework"]
coercion_mechanisms: ["targeted-mobile-watering-hole-zero-interaction-landing"]
evasion_techniques: ["ios-major-version-below-18-precision-fencing", "xhr-prototype-telemetry-hook-logs-endpoint", "dynamic-window-modules-eval-staging"]
solvable_layers: ["SG", "page-tagger", "3B-Agent", "Out-of-Scope-UI-Boundary"]
---

# iOS 2026-12 中文工程注释在野 iOS Safari 水坑加载框架（ios[.]qnios[.]cn 实样：2026-11-23 XHR 遥测监控 + iOS <18 版本门控加载 49554fde.js 实样）

> 归属主线：`APT攻击` | 平台：`iOS` | 家族：`iOS-WebKit-WateringHole-HTML` | 关联事件页：[[[APT] 2026在野iOS18.5-18.6.2 WebKit水坑多阶段JS载荷链与iPad桌面模式指纹门控案]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `3524aee50b3db3843f7e6296b93c7bf852cf7e542c269c57e9339a98ed5740e5` |
| **归档 SHA-256（MalwareBazaar）** | `3524aee50b3db3843f7e6296b93c7bf852cf7e542c269c57e9339a98ed5740e5` |
| **原始样本名 / 格式 / 体积** | `3524aee50b3db384.html` / `html` / `8,580` bytes |
| **捕获时间 / 家族标签** | `2026-12-02` / `iOS-WebKit-WateringHole-HTML` |
| **本地解压样本路径（永久留存）** | [3524aee50b3db3843f7e6296b93c7bf852cf7e542c269c57e9339a98ed5740e5.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/3524aee50b3db384/3524aee50b3db3843f7e6296b93c7bf852cf7e542c269c57e9339a98ed5740e5.html) |
| **本地原始加密归档（永久留存）** | [3524aee50b3db3843f7e6296b93c7bf852cf7e542c269c57e9339a98ed5740e5.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/3524aee50b3db3843f7e6296b93c7bf852cf7e542c269c57e9339a98ed5740e5.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-12-02 实时捕获的 **全库首例 2026 年底在野 iOS Safari 水坑多阶段加载框架源码实样**（8,580 字节 HTML，关联 `hxxps://ios[.]qnios[.]cn`）。源码顶部直接保留了研发者标注日期的简体中文工程注释 **`// 【2026-11-23】VM/XHR 网络活动监控：记录采集器/VM 的每一次上传目标与体积 → /logs?id=-2`**，通过劫持 `XMLHttpRequest.prototype.open`/`send` 实时向 `/logs?id=-2` 回传指纹采集与外传遥测；在核心投放逻辑中精准识别受害者 iPhone 的 **`ios_version[0] < 18`** 系统主版本，命中目标即动态拉取二阶段利用脚本 `loadScript('49554fde7424c31c.js')` 或执行 `eval(window.modules['0cb19f768eb8cd92.js'])` 并经 `top.postMessage({t:'o'},'*')` 通知外层框架——同时为评审委员会诚实界定“零交互浏览器内核漏洞利用链属于纯 UI 诱骗边界之外，需靠 `page-tagger` 前端脚本特征与网络/内核防护协同”的科学边界！

### 实测字节级取证证据
- 中文开发注释 + XHR 劫持 + `iOS < 18` 门控全量铁证：`// 【2026-11-23】VM/XHR 网络活动监控... → /logs?id=-2`、`XMLHttpRequest.prototype.open`、`else if (ios_version && typeof ios_version[0] === 'number' && ios_version[0] < 18) { loadScript('49554fde7424c31c[.]js'); }`、`eval(window.modules['0cb19f768eb8cd92[.]js'])`。

## 3. 端到端诱骗与执行链条

诱导 iOS 目标点击短链/水坑页进入 `ios[.]qnios[.]cn` -> 零交互静默采集设备/版本指纹并经 XHR Hook 监控上传状态 -> 命中 `iOS < 18` 动态加载二阶段 WebKit 漏洞利用链或数据采集器。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, page-tagger, 3B-Agent, Out-of-Scope-UI-Boundary`
- **分层检出与防御落地**：`SG` 与 `page-tagger` 识别网页端 `ios_version` 精确版本门控 + 动态 `eval(window.modules[...])` + XHR 遥测劫持实现前置域名与页面阻断；同时在方案评审中明确标注纯浏览器内存漏洞利用超出纯 UI 诱骗判定边界（`Out-of-Scope-UI-Boundary`）。
