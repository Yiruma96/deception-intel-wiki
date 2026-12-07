---
type: sample-analysis
title: "Windows 2026-11 FormBook 波黑机械采购单 Bosna hersek Siparis Makine.wsf（(function(global){'use strict'}) 洁净闭包 + 失陷俄站 WordPress wp-includes 拉取 4KMK4.ps1 实样）"
track: "密码框诱导"
platform: "Windows"
family: "FormBook-CleanIIFE-WSF"
sha256: "a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796"
sample_date: "2026-11-23"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a49d1d23b34d9ad0/a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796.wsf"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Windows-WSF-Script-Dropper", "Compromised-WordPress-Staging"]
coercion_mechanisms: ["bosnia-turkey-industrial-machinery-order-lure"]
evasion_techniques: ["clean-strict-iife-wsf-low-entropy", "compromised-wordpress-wp-includes-payload-hosting"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-11 FormBook 波黑机械采购单 Bosna hersek Siparis Makine.wsf（(function(global){'use strict'}) 洁净闭包 + 失陷俄站 WordPress wp-includes 拉取 4KMK4.ps1 实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`FormBook-CleanIIFE-WSF` | 关联事件页：[[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796` |
| **归档 SHA-256（MalwareBazaar）** | `a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796` |
| **原始样本名 / 格式 / 体积** | `Bosna hersek Siparis Makine ve Aksamları-34525 Talep .wsf` / `wsf` / `5,443` bytes |
| **捕获时间 / 家族标签** | `2026-11-23` / `Formbook` |
| **本地解压样本路径（永久留存）** | [a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796.wsf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a49d1d23b34d9ad0/a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796.wsf) |
| **本地原始加密归档（永久留存）** | [a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-11-23 捕获的 **`FormBook` 巴尔干/土耳其跨境机械订单钓鱼脚本 `Bosna hersek Siparis Makine ve A...wsf`**（5,443 字节）。脚本与次日 `c3a4cac3` 形成连续两日多态演进对比：同样采用洁净低熵 `(function (global) { 'use strict'; ... })` 现代 JS 模块风格包裹在 XML `.wsf` `<job>` 中，将二阶段 PowerShell 载荷 **`4KMK4.ps1`** 寄生在被入侵俄罗斯 WordPress 网站核心目录 **`hxxps://dbulyakov[.]ru/wp-includes/Text/1zquynx/atrxgsh/gufzwrv/4KMK4[.]ps1`** 下以借助正常域名逃避网关封堵。

### 实测字节级取证证据
- 洁净 `.wsf` IIFE + 失陷 WordPress 核心目录铁证：`<?xml version='1.0'?><job><script language='JScript'><![CDATA[(function (global) { 'use strict'...` 指向 `hxxps://dbulyakov[.]ru/wp-includes/Text/1zquynx/atrxgsh/gufzwrv/4KMK4[.]ps1`（5,443 字节）。

## 3. 端到端诱骗与执行链条

发送波黑机械设备采购单 `.wsf` -> `wscript.exe` 无混淆访问失陷 WordPress 核心目录拉取 `4KMK4.ps1` -> 落地并注入 `FormBook` 窃取外贸企业浏览器与邮件凭据。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `.wsf` 脚本连接陌生域名 `/wp-includes/` 下载 `.ps1` 并结合 `WScript.Shell` 执行 100% 静态判黑；`HSDR` 阻断 `wscript.exe` 外连并派生隐藏 PowerShell。
