---
title: "APT 2024-04 UAC-0050（首次入库组织）乌克兰法律索赔函双扩展名 LNK Форма претензії.chm.lnk（双载荷拉取 RemcosRAT 实样）"
type: sample-analysis
track: "APT攻击"
platform: "Windows"
family: "UAC0050-UkrainianClaim-LNK"
sha256: "2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78"
first_seen: "2024-04-05"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2e7aa640b2da6d93\2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78.lnk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78.zip"
parent_page: "[APT] TAG-110 UAC-0063 中亚政务Word宏文档与HATVIBE定向渗透.md"
attack_surface: ["Windows-LNK-PowerShell-Execution", "Targeted-Ukrainian-Legal-Spearphishing"]
coercion_mechanisms: ["ukrainian-legal-claim-form-pretext", "double-extension-chm-lnk-masquerade"]
evasion_techniques: ["hidden-powershell-appdata-staging", "dual-stage-compromised-ua-domain-delivery"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# APT 2024-04 UAC-0050（首次入库组织）乌克兰法律索赔函双扩展名 LNK Форма претензії.chm.lnk（双载荷拉取 RemcosRAT 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78` |
| **归档 SHA-256（MalwareBazaar）** | `2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78` |
| **原始文件名 / 类型** | `Форма претензії.chm.lnk` / `lnk`（`22,528` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Windows` / `UAC0050-UkrainianClaim-LNK` |
| **首次捕获日期 / 情报标签** | `2024-04-05` / `apt, lnk, RemcosRAT, UAC-0050` |
| **本地解包实样路径** | [2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78.lnk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2e7aa640b2da6d93/2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78.lnk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2e7aa640b2da6d93\2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78.lnk`) |
| **本地原始加密归档路径** | [2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78.zip`) |
| **挂载父页面** | [[[APT] TAG-110 UAC-0063 中亚政务Word宏文档与HATVIBE定向渗透]] |

## 2. 实样深度逆向摘要

2024-04-05 捕获的 **全库首例乌克兰 CERT-UA 重点追踪威胁组织 `UAC-0050` 真实实样**——乌克兰语“索赔申诉表”双扩展名快捷方式 **`Форма претензії.chm.lnk`**（22.5 KB，部署 `RemcosRAT`）。样本通过隐藏窗口 `powershell.exe -WindowStyle hidden` 落地 `%appdata%`，并从被控乌克兰本土域名 **`i-like-hokku[.]co[.]ua`** 连续拉取两枚仿冒安全与司法执行程序的载荷 **`securitycheck[.]exe`** 与 **`sud/dvs[.]exe`**（`ДВС` 为乌克兰国家司法执行局缩写！），专攻乌克兰政府、法院与国防承包商终端。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`lnk` / `22,528` 字节
- **文件头魔数**：`0x4c000000`
- **提取网络指标（已去活）**：`hxxp://i-like-hokku[.]co[.]ua/securitycheck[.]exe, hxxp://i-like-hokku[.]co[.]ua/sud/dvs[.]exe`
- 乌语本土司法机构双载荷伪装铁证：从 `hxxp://i-like-hokku[.]co[.]ua/securitycheck[.]exe` 与 `/sud/dvs[.]exe`（`sud`=法院，`dvs`=国家执行局）拉取执行 `RemcosRAT`。
- 双扩展名 `.chm.lnk` 隐藏真实快捷方式后缀，降低收件人警觉。

## 4. 真实诱导与攻击链还原

以“法院/税务索赔函”向乌克兰机构投递 `Форма претензії.chm.lnk` -> 触发隐藏 PowerShell 下载 `securitycheck.exe` 与 `dvs.exe` 至 `%appdata%` -> 植入 `RemcosRAT` 长期窃取政企机密与银行凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `.chm.lnk` 双扩展名指向隐藏 `powershell.exe` 外链拉取 `.exe` 至 `%appdata%` 100% 静态判黑；`HSDR` 阻断 `powershell.exe` 从非常规 HTTP 域落地执行 `%appdata%` 二进制。
