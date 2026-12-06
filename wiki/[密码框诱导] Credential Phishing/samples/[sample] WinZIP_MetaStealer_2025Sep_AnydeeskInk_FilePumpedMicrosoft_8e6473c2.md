---
title: "[sample] WinZIP_MetaStealer_2025Sep_AnydeeskInk_FilePumpedMicrosoft_8e6473c2（2025-09-12 MetaStealer仿微软microsoft.zip实样：经双e拼写仿冒域anydeesk[.]ink投递+文件膨胀file-pumped对抗杀软）"
category: 密码框诱导
platform: Windows/Archive
family: MetaStealer
sha256: 8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448
archive_sha256: a518206153ad691abc3bf667f2fe9790675e2c8bca869bdc65a0abdce8bfec2a
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8e6473c26b957b17\8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - typosquat_rmm_domain_stealer_delivery
  - file_pumped_archive_av_evasion
coercion_mechanisms:
  - typosquatted_anydeesk_ink_plus_microsoft_zip_lure
evasion_techniques:
  - double_e_typosquat_anydeesk_ink
  - file_pumped_5_46mb_compressed_zip
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
---

# [sample] WinZIP_MetaStealer_2025Sep_AnydeeskInk_FilePumpedMicrosoft_8e6473c2（2025-09-12 MetaStealer仿微软microsoft.zip实样：经双e拼写仿冒域anydeesk[.]ink投递+文件膨胀file-pumped对抗杀软）

> **一句话画像**：**2025-09-12** 捕获的 **`MetaStealer`** 压缩包实样 **`microsoft.zip`**（5.46 MB，标签 `anydeesk-ink`、`file-pumped`）：先借单字母重复拼写仿冒域 **`anydeesk[.]ink`**（仿冒远程协作软件 AnyDesk）引流下载伪装成微软组件的 `microsoft.zip`，再对内部可执行载荷实施 `file-pumped` 体积膨胀规避云查杀，运行后全面窃取企业终端浏览器、邮件客户端与加密钱包凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Windows/Archive` / `MetaStealer` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `microsoft.zip` / `2025-09-12` / `5,458,624` 字节 |
| 形态 / 签名链 / CodeSign ID | `Script/Archive` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `anydeesk-ink, file-pumped, MetaStealer, zip` |
| 本地解包实体路径 | [8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8e6473c26b957b17/8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8e6473c26b957b17\8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448.zip`) |
| 本地加密归档包（密码 `infected`） | [8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448.zip`) |
| 挂载主事件档案 | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实际攻击手法与静态逆向实证

- **拼写仿冒热门远控域（`anydeesk[.]ink`）+ 品牌错配载荷（`microsoft.zip`）+ 体积膨胀三重叠甲**：连同 Wave 34 的 `Video_0045.mp4.zip`（750 MB 膨胀）完整刻画 `MetaStealer` 团伙的工程化免杀打法。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`typosquat_rmm_domain_stealer_delivery, file_pumped_archive_av_evasion`
  - 诱导/胁迫机制：`typosquatted_anydeesk_ink_plus_microsoft_zip_lure`
  - 规避与对抗特征：`double_e_typosquat_anydeesk_ink, file_pumped_5_46mb_compressed_zip`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：URL 模糊匹配拦截 `anydeesk[.]ink` 类头部远控仿冒域，并由 ZIP 目录头压缩比检测识别 `file-pumped` 膨胀体。
  - **HSDR（高敏行为识别）**：拦截解压出的未签名 `microsoft.*` 载荷读取 Chrome/Edge/Outlook 凭据库。
  - **3B-Agent**：针对仿冒 AnyDesk 站点却推下载 `microsoft.zip` 的严重品牌背离即刻预警。
