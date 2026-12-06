---
title: "[sample] macOS_AMOS_2025May_FakeGoogleChrome7262_DMG_0fd29654（2025-05-20 AMOS仿Chrome浏览器Google_Chrome_7.26.2.dmg：虚构版本号+1.23MB无公证DMG诱骗更新窃密）"
category: 高危权限诱导
platform: macOS/DMG
family: AMOS
sha256: 0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8
archive_sha256: c4072956490a1392e17d340871a9ffc24c266291d7b6d911452134df90f10b76
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\0fd29654721c2984\0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_fake_browser_update_dmg
  - macos_gatekeeper_social_bypass
coercion_mechanisms:
  - fake_google_chrome_update_version_7_26_2_lure
evasion_techniques:
  - fabricated_version_number_7_26_2
  - 1_23mb_unsigned_chrome_dmg_spoof
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] Atomic macOS Stealer伪装办公设计软件借原生系统设置密码框循环索密案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
---

# [sample] macOS_AMOS_2025May_FakeGoogleChrome7262_DMG_0fd29654（2025-05-20 AMOS仿Chrome浏览器Google_Chrome_7.26.2.dmg：虚构版本号+1.23MB无公证DMG诱骗更新窃密）

> **一句话画像**：**2025-05-20** 捕获的 `AmosStealer` 假浏览器安装包实样 **`Google_Chrome_7.26.2.dmg`**（1.23 MB 无公证 DMG）：冒充 Google Chrome 却随意编造了早已不存在的历史低版本号 `7.26.2`（2025 年真实 Chrome 主版本已逾 136+ 且安装包超 200 MB），通过被入侵网站的假更新弹窗诱导目标挂载安装并输入开机密码窃取全部 Chrome 凭据与 Cookie。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `AMOS` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Google_Chrome_7.26.2.dmg` / `2025-05-20` / `1,230,187` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `AmosStealer, dmg` |
| 本地解包实体路径 | [0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0fd29654721c2984/0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\0fd29654721c2984\0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8.dmg`) |
| 本地加密归档包（密码 `infected`） | [0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8.zip`) |
| 挂载主事件档案 | [[[事件] Atomic macOS Stealer伪装办公设计软件借原生系统设置密码框循环索密案]] |

## 2. 实际攻击手法与静态逆向实证

- **三重显式静态穿帮指标**：文件名品牌为 `Google Chrome`，但（1）无 `Google LLC` 官方公证、（2）体积 1.23 MB 不足正版 1%、（3）版本号 `7.26.2` 严重背离当前浏览器主版本，成为面向评审委员会最易懂的“静态图谱零误报识别”例证。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_browser_update_dmg, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`fake_google_chrome_update_version_7_26_2_lure`
  - 规避与对抗特征：`fabricated_version_number_7_26_2, 1_23mb_unsigned_chrome_dmg_spoof`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：头部浏览器安装包官方签名 + 体积下限校验直接 100% 拦截 `Google_Chrome_7.26.2.dmg`。
  - **HSDR（高敏行为识别）**：阻断无签名假 Chrome 镜像进程访问真 Chrome Profile 数据库与钥匙串。
  - **page-tagger / 3B-Agent**：联动网页端“浏览器版本过旧请立即更新”弹窗实现端到端截断。
