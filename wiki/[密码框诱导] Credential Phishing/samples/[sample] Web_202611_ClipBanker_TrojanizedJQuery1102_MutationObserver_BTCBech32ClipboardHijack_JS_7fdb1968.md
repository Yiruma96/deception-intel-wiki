---
type: sample-analysis
title: "Web 2026-11 ClipBanker（首次入库网页剪贴板劫持家族）木马化 jQuery v1.10.2（尾部植入 MutationObserver + clipboardData.setData 实时篡改 BTC 地址至 bc1qnm90... 实样）"
track: "密码框诱导"
platform: "Web"
family: "ClipBanker-TrojanizedJQuery-JS"
sha256: "7fdb1968e2250e20e0d073d905c7dd52614a9c26924e76d641e4030ed7e57637"
sample_date: "2026-11-13"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7fdb1968e2250e20/7fdb1968e2250e20e0d073d905c7dd52614a9c26924e76d641e4030ed7e57637.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/7fdb1968e2250e20e0d073d905c7dd52614a9c26924e76d641e4030ed7e57637.zip"
parent_page: "[事件] Telegram小程序盲签Drainer及Discord邀请码与书签劫持.md"
attack_surface: ["Web-Trojanized-JS-Library", "Browser-DOM-Clipboard-Hijacker"]
coercion_mechanisms: ["transparent-crypto-copy-address-swap-drainer"]
evasion_techniques: ["legitimate-jquery-1102-full-library-wrapper", "mutationobserver-spa-dom-persistent-hook", "clipboarddata-preventdefault-address-replacement"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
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
