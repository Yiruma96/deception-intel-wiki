---
title: "Windows 2023-11 Casbaneiro/Metamorfo（首次入库第五大拉美银行覆盖木马）501 字节极简发票 VBS FACTURA.PDF.vbs（StrReverse 内存直执实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "Casbaneiro-Metamorfo-Banker"
sha256: "bfbbad2bc98dd0793a48b2da0ed8dd0ed561040109b0f2aea24c7266d5de9de3"
first_seen: "2023-11-24"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bfbbad2bc98dd079\bfbbad2bc98dd0793a48b2da0ed8dd0ed561040109b0f2aea24c7266d5de9de3.vbs"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bfbbad2bc98dd0793a48b2da0ed8dd0ed561040109b0f2aea24c7266d5de9de3.zip"
parent_page: "[事件] Bizarro 拉美欧洲70家银行全屏遮罩与比特币剪贴板劫持桌面木马.md"
attack_surface: ["Windows-WSH-Fileless-VBS-Banker", "Desktop-Bank-Overlay-Credential-Phishing"]
coercion_mechanisms: ["spanish-factura-pdf-double-ext-lure"]
evasion_techniques: ["501b-minimal-strreverse-microsoft-xmlhttp", "ddns-3utilities-fileless-execute-responsetext"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2023-11 Casbaneiro/Metamorfo（首次入库第五大拉美银行覆盖木马）501 字节极简发票 VBS FACTURA.PDF.vbs（StrReverse 内存直执实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `bfbbad2bc98dd0793a48b2da0ed8dd0ed561040109b0f2aea24c7266d5de9de3` |
| **归档 SHA-256（MalwareBazaar）** | `bfbbad2bc98dd0793a48b2da0ed8dd0ed561040109b0f2aea24c7266d5de9de3` |
| **原始文件名 / 类型** | `FACTURAhdthkJ_j_kA(547).PDF.vbs` / `vbs`（`501` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `Casbaneiro-Metamorfo-Banker` |
| **首次捕获日期 / 情报标签** | `2023-11-24` / `149.100.158.179, casbaneiro, MetaMorfo, vbs` |
| **本地解包实样路径** | [bfbbad2bc98dd0793a48b2da0ed8dd0ed561040109b0f2aea24c7266d5de9de3.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/bfbbad2bc98dd079/bfbbad2bc98dd0793a48b2da0ed8dd0ed561040109b0f2aea24c7266d5de9de3.vbs) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bfbbad2bc98dd079\bfbbad2bc98dd0793a48b2da0ed8dd0ed561040109b0f2aea24c7266d5de9de3.vbs`) |
| **本地原始加密归档路径** | [bfbbad2bc98dd0793a48b2da0ed8dd0ed561040109b0f2aea24c7266d5de9de3.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/bfbbad2bc98dd0793a48b2da0ed8dd0ed561040109b0f2aea24c7266d5de9de3.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bfbbad2bc98dd0793a48b2da0ed8dd0ed561040109b0f2aea24c7266d5de9de3.zip`) |
| **挂载父页面** | [[[事件] Bizarro 拉美欧洲70家银行全屏遮罩与比特币剪贴板劫持桌面木马]] |

## 2. 实样深度逆向摘要

2023-11-24 捕获的 **全库首例拉美第五大桌面银行覆盖木马 `Casbaneiro`（又名 `Metamorfo`，至此集齐拉美五大桌面银行覆盖木马全景实样！）** 极简 501 字节发票双扩展名脚本 **`FACTURAhdthkJ_j_kA(547).PDF.vbs`**。脚本不落盘任何二阶段文件，直接用 `CreateObject(StrReverse("ptthlmx.tf"&"osorcim"))` 逆序还原 `microsoft.xmlhttp`，向动态域名 **`hxxp://dftssa[.]3utilities[.]com/03/?...`** 发送 `c=55` 后立刻调用 **`execute(GRWANFOPA.responseText)`** 纯内存执行远程下发的银行覆盖窃密代码！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`vbs` / `501` 字节
- **文件头魔数**：`0x73657420`
- **提取网络指标（已去活）**：`hxxp://dftssa[.]3utilities[.]com/03/?`
- 501 字节极简无文件倒序执行铁证：`StrReverse("ptthlmx[.]tf"&"osorcim")` + `StrReverse("teg")` + `dftssa[.]3utilities[.]com/03/?` + `execute(responseText)`。

## 4. 真实诱导与攻击链还原

以西语电子发票 `FACTURA...PDF.vbs` 诱骗双击 -> 501 字节极简脚本倒序拼出 `microsoft.xmlhttp` 并无文件 `execute` 远端载荷 -> 植入 `Casbaneiro` 弹出银行假覆盖框与劫持加密钱包剪贴板。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `.vbs` 内 `StrReverse` 还原 `xmlhttp` + `execute(*.responseText)` 100% 秒级静态判黑；`HSDR` 阻断 `wscript.exe` 访问动态域名 DDNS 加载内存脚本。
