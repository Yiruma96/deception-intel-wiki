---
type: sample-analysis
title: "Web 2026-11 ClipBanker（首次入库网页剪贴板劫持家族）木马化 jQuery v1.10.2（尾部植入 MutationObserver + clipboardData.setData 实时篡改 BTC 地址至 bc1qnm90... 实样）"
track: 其他用户行为诱骗
platform: Web
family: "ClipBanker-TrojanizedJQuery-JS"
sha256: 7fdb1968e2250e20e0d073d905c7dd52614a9c26924e76d641e4030ed7e57637
sample_date: "2026-11-13"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7fdb1968e2250e20/7fdb1968e2250e20e0d073d905c7dd52614a9c26924e76d641e4030ed7e57637.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/7fdb1968e2250e20e0d073d905c7dd52614a9c26924e76d641e4030ed7e57637.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["trojanized-js-library", "browser-clipboard-hijack"]
coercion_mechanisms: ["transparent-copy-address-swap", "no-ui-silent-hijack"]
evasion_techniques: ["legitimate-jquery-1102-wrapper", "mutationobserver-persistent-rehook", "clipboarddata-preventdefault-overwrite"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Web 2026-11 ClipBanker（首次入库网页剪贴板劫持家族）木马化 jQuery v1.10.2（尾部植入 MutationObserver + clipboardData.setData 实时篡改 BTC 地址至 bc1qnm90... 实样）

> 归属主线：`密码框诱导` | 平台：`Web` | 家族：`ClipBanker-TrojanizedJQuery-JS` | 关联事件页：[[[事件] Telegram小程序盲签Drainer及Discord邀请码与书签劫持]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `7fdb1968e2250e20e0d073d905c7dd52614a9c26924e76d641e4030ed7e57637` |
| **归档 SHA-256（MalwareBazaar）** | `7fdb1968e2250e20e0d073d905c7dd52614a9c26924e76d641e4030ed7e57637` |
| **原始样本名 / 格式 / 体积** | `7fdb1968e2250e20e0d073d905c7dd52614a9c26924e76d641e4030ed7e57637.bin` / `js` / `97,514` bytes |
| **捕获时间 / 家族标签** | `2026-11-13` / `ClipBanker` |
| **本地解压样本路径（永久留存）** | [7fdb1968e2250e20e0d073d905c7dd52614a9c26924e76d641e4030ed7e57637.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/7fdb1968e2250e20/7fdb1968e2250e20e0d073d905c7dd52614a9c26924e76d641e4030ed7e57637.js) |
| **本地原始加密归档（永久留存）** | [7fdb1968e2250e20e0d073d905c7dd52614a9c26924e76d641e4030ed7e57637.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/7fdb1968e2250e20e0d073d905c7dd52614a9c26924e76d641e4030ed7e57637.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-11-13 实时捕获的 **全库首例网页端实时 DOM 加密资产剪贴板劫持库 `ClipBanker`**（97.5 KB，完整保留正版 `jQuery v1.10.2` 全部压缩源码以麻痹网站管理员与 CDN 审计，仅在文件最末尾静默追加不到 1 KB 的致命劫持载荷！）。该尾注载荷同时部署双重拦截：（1）注册全局复制事件拦截 `e.clipboardData.setData('text/plain', ttc.replace(bar2, 'bc1qnm90u37nz6kthqk79vzgcrcr4w7h40936j027m')); e.preventDefault();`，当受害者在交易所/钱包/收款页面复制任意比特币地址时毫秒级无声偷换为攻击者 Bech32 地址；（2）启动 **`new MutationObserver(...).observe(document.body, { childList: true, subtree: true })`** 实时监听单页应用（SPA）的每一次 DOM 动态渲染，持续改写页面上的收款钱包文本！

### 实测字节级取证证据
- 木马化 jQuery 尾部完整剪贴板+DOM 篡改铁证：`/*! jQuery v1[.]10[.]2 ... */` 尾部追加 `ttc.replace(bar2, 'bc1qnm90u37nz6kthqk79vzgcrcr4w7h40936j027m'); e.clipboardData.setData('text/plain', ncd); e.preventDefault();` + `new MutationObserver(...)`。

## 3. 端到端诱骗与执行链条

入侵电商/加密项目网站篡改其 `jquery.min.js` -> 用户正常访问并复制比特币收款地址 -> 浏览器内无声偷换剪贴板与 DOM 显示地址 -> 受害者转账资金直入攻击者 `bc1qnm90...` 钱包。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, page-tagger, 3B-Agent`
- **分层检出与防御落地**：`SG` 对比标准 `jQuery` 哈希并检出脚本尾注硬编码加密钱包地址 + `clipboardData.setData`；`page-tagger` 在浏览器端监控到页面脚本将用户复制的加密地址篡改为不同地址时秒级红框告警阻断！

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, 3B-Agent` — 样本为明文 JS，恶意逻辑直接暴露在字节尾部；SG 可凭「完整合法 jQuery 外壳 + clipboardData[.]setData 覆写 + 硬编码 bc1 地址常量」的组合特征静态命中，无需运行时触发。
- **落盘二进制精确校验**：`SHA-256 = 7fdb1968e2250e20e0d073d905c7dd52614a9c26924e76d641e4030ed7e57637` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7fdb1968e2250e20/7fdb1968e2250e20e0d073d905c7dd52614a9c26924e76d641e4030ed7e57637.js)

**实证复核摘要**：实样为 97,514 字节纯文本 JS：头部是完整 jQuery v1[.]10[.]2 库，尾部追加一段 IIFE，在剪贴板事件中把匹配到的地址改写为硬编码 BTC bech32 地址 bc1qnm90…j027m 并阻止默认行为，同时用 MutationObserver 监听 document[.]body 的 childList 变更，实现 SPA 场景下的持续重挂钩。ground_truth 显示 urls 为空、has_pwd_input 为 false，不存在任何假密码框、网页登录框或银行覆盖层，因此它不属于「密码框诱导」，而应归为无交互 UI 的透明剪贴板地址替换型（ClipBanker）样本。静态可判定性较强，SG 层可基于「合法库外壳 + clipboardData 覆写 + bech32 常量」组合检出；但本轮仅覆盖头尾字节，中段内容未逐字节核验，结论边界限于此。

**本地磁盘实测证据锚点**：
- 实样 SHA-256 与文件名一致（7fdb1968…e57637），体积 97,514 字节，magic 头 `2f 2a 21 20 6a 51 75 65`（即 `/*! jQue`），头部为完整 jQuery v1[.]10[.]2 库声明。
- 文件尾部实测存在 `e[.]clipboardData[.]setData('text/plain', ncd)` 与 `e[.]preventDefault()`，将匹配结果替换为硬编码 BTC bech32 地址 `bc1qnm90u37nz6kthqk79vzgcrcr4w7h40936j027m`。
- 尾部同时实测 `new MutationObserver(...)` 与 `obs[.]observe(document[.]body, {childList:true, subtree:true})`，并在 1000ms 延时后调用 rca() 完成初始注入；ground_truth 记录 urls 为空、has_pwd_input=false。

**自查纠偏记录（较旧版报告修正项）**：
- 轨道归属与实测不符：ground_truth 明确 has_pwd_input=false、urls=[]，全样本不存在假密码框、网页登录框或银行覆盖层，不应继续挂在「密码框诱导」目录下。
- 枚举口径缺口：现有 deception_subtype 候选值无「浏览器剪贴板劫持」项，browser_exploit_or_drainer 会误指漏洞利用/钱包抽干，故仅能取 other 并在此显式说明。
- 扩展名口径不一致：MD 记原始样本名为 ….bin，而磁盘实测文件名为 ….js（同哈希，疑为归档重命名，需注明）。
- 归档哈希不可核验且不合常理：MD 称 .zip 归档 SHA-256 与解压后 js 相同；zip 容器哈希不可能等于内部文件哈希，ground_truth 亦未记录归档哈希。
- 核验边界：ground_truth 仅提供头部/尾部采样与体积，尾部代码引用的 bar2、ttc 等变量定义位于未采样中段，中段是否另存第二处注入未被逐字节证实。
<!-- CLAUDE_AUDIT_END -->
