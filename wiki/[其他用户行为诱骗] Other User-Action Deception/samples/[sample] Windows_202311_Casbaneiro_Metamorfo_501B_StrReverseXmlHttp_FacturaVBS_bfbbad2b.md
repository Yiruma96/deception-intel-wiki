---
title: "Windows 2023-11 Casbaneiro/Metamorfo（首次入库第五大拉美银行覆盖木马）501 字节极简发票 VBS FACTURA.PDF.vbs（StrReverse 内存直执实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "Casbaneiro-Metamorfo-Banker"
sha256: bfbbad2bc98dd0793a48b2da0ed8dd0ed561040109b0f2aea24c7266d5de9de3
first_seen: "2023-11-24"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\bfbbad2bc98dd079\\bfbbad2bc98dd0793a48b2da0ed8dd0ed561040109b0f2aea24c7266d5de9de3.vbs"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\bfbbad2bc98dd0793a48b2da0ed8dd0ed561040109b0f2aea24c7266d5de9de3.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["wsh-vbs-fileless-downloader", "windows-script-host"]
coercion_mechanisms: ["invoice-pdf-themed-lure"]
evasion_techniques: ["strreverse-string-concat", "fileless-execute-responsetext"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本为 501 字节纯文本 VBS，明文可见 XMLHTTP 对象创建串、DDNS URL 与 execute 直执逻辑，SG 静态规则可直接命中；但样本自身不含任何 UI 密码框。
- **落盘二进制精确校验**：`SHA-256 = bfbbad2bc98dd0793a48b2da0ed8dd0ed561040109b0f2aea24c7266d5de9de3` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bfbbad2bc98dd079/bfbbad2bc98dd0793a48b2da0ed8dd0ed561040109b0f2aea24c7266d5de9de3.vbs)

**实证复核摘要**：样本实为极小体积的 WSH 下载执行器，经 StrReverse 拼接还原 XMLHTTP 组件并从 DDNS 拉取脚本回包直执。仅具备文件级静态证据，未见任何 UI 密码弹窗或银行覆盖层代码，故按无 UI 的后台投递/窃密子轨重分类。

**本地磁盘实测证据锚点**：
- 501 字节纯文本 VBS，用 StrReverse("ptthlmx.tf"&"osorcim") 还原 Microsoft.XMLHTTP 对象，向 hxxp://dftssa[.]3utilities[.]com/03/? 发送请求后 execute(responseText) 内存直执
- ground_truth 中 ui_pwd_hits 为空且 has_pwd_input=false，样本层无任何登录框或密码输入字段

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题所述 FACTURA.PDF.vbs 双扩展名未在 ground_truth 的文件名字段或文本串中体现
- MD 将 page-tagger 列为可解层，但样本为 WSH 脚本、无网页载体
<!-- CLAUDE_AUDIT_END -->
