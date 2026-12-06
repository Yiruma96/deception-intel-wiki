---
title: "Windows 2026-12 GuLoader 马来西亚大学主题 UiTM-2026-02619pdf.js（丹麦词表数组 + 尾部伪造 // SIG // 签名块双重混淆实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "GuLoader-ForgedSig-JS"
sha256: "b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3"
first_seen: "2026-12-03"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b713b4f45549b058\b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3.js"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Windows-WSH-JScript-Downloader", "Windows-Credential-Stealer-Delivery"]
coercion_mechanisms: ["malaysian-university-uitm-2026-pdf-masquerade"]
evasion_techniques: ["danish-english-dictionary-array-obfuscation", "forged-authenticode-sig-block-tail"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-12 GuLoader 马来西亚大学主题 UiTM-2026-02619pdf.js（丹麦词表数组 + 尾部伪造 // SIG // 签名块双重混淆实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3` |
| **归档 SHA-256（MalwareBazaar）** | `b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3` |
| **原始文件名 / 类型** | `UiTM-2026-02619pdf.js` / `js`（`250,457` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `GuLoader-ForgedSig-JS` |
| **首次捕获日期 / 情报标签** | `2026-12-03` / `GuLoader, js` |
| **本地解包实样路径** | [b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b713b4f45549b058/b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b713b4f45549b058\b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3.js`) |
| **本地原始加密归档路径** | [b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3.zip`) |
| **挂载父页面** | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实样深度逆向摘要

2026-12-03 实时捕获的 250 KB 马来西亚玛拉工艺大学（UiTM）2026 年度公文编号伪装脚本 **`UiTM-2026-02619pdf.js`**（`GuLoader`，同期另见意大利语财务预算 `Budgetperlultimotrimestredella...js`）。该样本组合两项经典逃逸手法：主体由 `begyndelsestidspunktets`、`Vaabenstyringssystems` 等丹麦/英语词典数组掩护，文件末尾则额外伪造微软 Authenticode 注释签名块 **`// SIG // ... // SIG // End signature block`** 企图欺骗仅检查签名块格式的静态规则。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `250,457` 字节
- **文件头魔数**：`0x0d0a0d0a`
- 词典数组 + 尾注伪造签名块双重伪装：既冒充高校编号 `UiTM-2026-02619pdf.js`，又在尾部追加无真实有效签名的 `// SIG // End signature block`。

## 4. 真实诱导与攻击链还原

以高校/机构编号公文 `UiTM-2026-02619pdf.js` 诱骗双击 -> 借伪造签名块与北欧词表绕过静态网关 -> 解码触发 `GuLoader` 壳内存注入下游凭据窃密器。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 对验签失败的伪 `// SIG //` 注释块直接赋予高危伪造加权；`HSDR` 拦截 `wscript.exe` 派生 PowerShell 申请可执行内存。
