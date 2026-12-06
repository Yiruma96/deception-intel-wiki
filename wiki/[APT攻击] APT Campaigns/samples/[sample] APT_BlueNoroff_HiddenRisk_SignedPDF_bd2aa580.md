---
title: "[sample] APT_BlueNoroff_HiddenRisk_SignedPDF_bd2aa580（朝鲜BlueNoroff 2024-2025 HiddenRisk行动：有效签名Avantis Regtech+假比特币研报.app+Google Drive真PDF掩护）"
category: APT攻击
platform: macOS
family: HiddenRisk-BlueNoroff
sha256: bd2aa5805b76f272b43a595b3d73e29d0fc4647e15e87950b8f904ea26dcf053
archive_sha256: 747b5adfc9bbbcdd46ffd214138857a63c52ffe00dbfb0eadd6e9964d715a9f6
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bd2aa5805b76f272\growth"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\HiddenRisk.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - apt_signed_fake_pdf_research_app
  - macos_google_drive_decoy_distraction
coercion_mechanisms:
  - fake_bitcoin_price_surge_research_report_app_lure
evasion_techniques:
  - valid_apple_developer_id_avantis_regtech
  - real_google_drive_pdf_decoy_plus_matuaner_c2
  - benign_codesign_id_education_lessonone
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[APT] APT38 BlueNoroff伪装加密新闻PDF诱饵与zshenv持久化定向渗透macOS.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
---

# [sample] APT_BlueNoroff_HiddenRisk_SignedPDF_bd2aa580（朝鲜BlueNoroff 2024-2025 HiddenRisk行动：有效签名Avantis Regtech+假比特币研报.app+Google Drive真PDF掩护）

> **一句话画像**：SentinelOne 2024 年末披露的朝鲜 **BlueNoroff** 定向加密金融 APT 实样 **`Hidden Risk Behind New Surge of Bitcoin Price.app`**（5.33 MB，`codesign_id=Education.LessonOne`）：滥用被盗/壳公司有效苹果证书 **`Developer ID Application: Avantis Regtech Private Limited (2S8XHJ7948)`** 绕过 Gatekeeper，双击后一边从合法 Google Drive 下载展示真实加密研究 PDF 掩人耳目，一边静默回连 `matuaner[.]com/kgtjixwidu` 植入持久后门。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `bd2aa5805b76f272b43a595b3d73e29d0fc4647e15e87950b8f904ea26dcf053` |
| 归档包 SHA-256 | `747b5adfc9bbbcdd46ffd214138857a63c52ffe00dbfb0eadd6e9964d715a9f6` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS` / `HiddenRisk-BlueNoroff` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `HiddenRisk/growth` / `5,337,372` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `Developer ID Application: Avantis Regtech Private Limited (2S8XHJ7948)` (`id=Education.LessonOne`) |
| 本地解包实体路径 | [growth](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bd2aa5805b76f272/growth) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bd2aa5805b76f272\growth`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [HiddenRisk.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/HiddenRisk.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\HiddenRisk.zip`) |
| 挂载主事件档案 | [[[APT] APT38 BlueNoroff伪装加密新闻PDF诱饵与zshenv持久化定向渗透macOS]] |

## 2. 实际攻击手法与静态逆向实证

- **国家级 APT 合法企业证书 + 真 PDF 双线并行实证**：外皮为加密市场研报标题、内部签名 ID 却是毫不相干的 `Education.LessonOne` 与印度金融合规公司 `Avantis Regtech` 证书，跨维度元数据背离特征极强。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_signed_fake_pdf_research_app, macos_google_drive_decoy_distraction`
  - 诱导/胁迫机制：`fake_bitcoin_price_surge_research_report_app_lure`
  - 规避与对抗特征：`valid_apple_developer_id_avantis_regtech, real_google_drive_pdf_decoy_plus_matuaner_c2, benign_codesign_id_education_lessonone`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。
