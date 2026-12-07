---
type: sample-analysis
title: "Windows 2023-04 QakBot 伪装 Azure 云服务通知 OneNote 文档 Qui.one（1.11 MB 内嵌隐藏附件 AprilClaim(B5691).wsf 诱点击实样）"
track: "高危权限诱导"
platform: "Windows"
family: "QakBot-AzureLure-OneNote"
sha256: "bbdde10ca28507f0ba7c2859874c3d295a63421d1c49dd16ec4118d51ed170e5"
sample_date: "2023-04-05"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bbdde10ca28507f0/bbdde10ca28507f0ba7c2859874c3d295a63421d1c49dd16ec4118d51ed170e5.one"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/bbdde10ca28507f0ba7c2859874c3d295a63421d1c49dd16ec4118d51ed170e5.zip"
parent_page: "[事件] Bumblebee假语音留言Voicemail与OneDrive宏文档及LNK卷土重来加载链.md"
attack_surface: ["Windows-OneNote-EmbeddedAttachment", "Ransomware-Initial-Access-Loader"]
coercion_mechanisms: ["forged-azure-cloud-service-claim-button-overlay-lure"]
evasion_techniques: ["onenote-embedded-wsf-under-visual-button", "dictionary-gibberish-wsf-obfuscation"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2023-04 QakBot 伪装 Azure 云服务通知 OneNote 文档 Qui.one（1.11 MB 内嵌隐藏附件 AprilClaim(B5691).wsf 诱点击实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`QakBot-AzureLure-OneNote` | 关联事件页：[[[事件] Bumblebee假语音留言Voicemail与OneDrive宏文档及LNK卷土重来加载链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `bbdde10ca28507f0ba7c2859874c3d295a63421d1c49dd16ec4118d51ed170e5` |
| **归档 SHA-256（MalwareBazaar）** | `bbdde10ca28507f0ba7c2859874c3d295a63421d1c49dd16ec4118d51ed170e5` |
| **原始样本名 / 格式 / 体积** | `Qui.one` / `one` / `1,109,595` bytes |
| **捕获时间 / 家族标签** | `2023-04-05` / `Quakbot` |
| **本地解压样本路径（永久留存）** | [bbdde10ca28507f0ba7c2859874c3d295a63421d1c49dd16ec4118d51ed170e5.one](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/bbdde10ca28507f0/bbdde10ca28507f0ba7c2859874c3d295a63421d1c49dd16ec4118d51ed170e5.one) |
| **本地原始加密归档（永久留存）** | [bbdde10ca28507f0ba7c2859874c3d295a63421d1c49dd16ec4118d51ed170e5.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/bbdde10ca28507f0ba7c2859874c3d295a63421d1c49dd16ec4118d51ed170e5.zip) |

## 2. 核心逆向发现与攻击手法剖析

经典后宏时代代表性载体 **`QakBot` 武器化 OneNote 文档 `Qui.one`**（1.11 MB）。文档页面冒充 **`AZURE CLOUD SERVICE AprilDetails(vR9814)`** 云端受保护文件通知，在“双击查看附件”的伪按钮图层下方直接嵌入加密混淆的 Windows 脚本 **`AprilClaim(B5691).wsf`**（内含 `_WScriptCreateObject` 与海量生僻词典乱词噪声），绕过 Office 宏禁用政策，诱骗企业员工双击按钮即经 `wscript.exe` 拉取 `QakBot` 加载器。

### 实测字节级取证证据
- OneNote 视觉伪装与内嵌 `.wsf` 铁证：UTF-16LE 文本提取 `AZURE CLOUD SERVICE AprilDetails(vR9814)`，内嵌流提取 `AprilClaim(B5691)[.]wsf` 与 `'_WScriptCreateObject'`（1,109,595 字节）。

## 3. 端到端诱骗与执行链条

邮件投递 `Qui.one` 绕过 Word/Excel 宏拦截 -> OneNote 展示伪 Azure 云文档按钮 -> 受害者双击触发底层内嵌 `AprilClaim(B5691).wsf` -> `wscript.exe` 下载并植入 `QakBot`。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 解析 `.one` 二进制流，凡内嵌 `.wsf`/`.vbs`/`.bat`/`.cmd`/`.hta` 脚本文件直接 100% 静态判黑；`HSDR` 阻断 `ONENOTE.EXE` 派生 `wscript.exe` 或 `cmd.exe`。
