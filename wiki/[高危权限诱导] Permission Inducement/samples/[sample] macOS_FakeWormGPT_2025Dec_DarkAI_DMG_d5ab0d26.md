---
title: "[sample] macOS_FakeWormGPT_2025Dec_DarkAI_DMG_d5ab0d26（2025-12-20 仿冒暗网AI工具WormGPT.dmg实样：2.57MB无公证磁盘映像瞄准尝鲜与灰产人群反噬窃密）"
category: 高危权限诱导
platform: macOS/DMG
family: FakeAI-WormGPT-DMG
sha256: d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c
archive_sha256: 303375528d245c48a7ac77629fe68b83429997fe0adb47e5592be59152da336d
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d5ab0d265bbeb15f\d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_fake_ai_client_dmg
  - macos_gatekeeper_social_bypass
coercion_mechanisms:
  - underground_uncensored_wormgpt_ai_client_lure
evasion_techniques:
  - 2_57mb_unsigned_dmg_trojan
  - black_hat_targeting_backdoored_tool
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] 恶意搜索广告持续仿冒Claude与Codex及Homebrew诱骗macOS开发者执行终端命令投递MacSync与AMOS案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
---

# [sample] macOS_FakeWormGPT_2025Dec_DarkAI_DMG_d5ab0d26（2025-12-20 仿冒暗网AI工具WormGPT.dmg实样：2.57MB无公证磁盘映像瞄准尝鲜与灰产人群反噬窃密）

> **一句话画像**：**2025-12-20** 捕获的暗网 AI 话题投毒实样 **`WormGPT.dmg`**（2.57 MB 无公证 DMG）：利用“无审查大模型 WormGPT 桌面版”噱头在社媒、Telegram 频道与 GitHub 假仓库分发，专门诱骗寻求非官方 AI 破解工具的技术人员与好奇用户主动忽略 macOS 安全拦截手动放行，实为反噬窃密木马。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `FakeAI-WormGPT-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `WormGPT.dmg` / `2025-12-20` / `2,571,182` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg` |
| 本地解包实体路径 | [d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d5ab0d265bbeb15f/d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d5ab0d265bbeb15f\d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.dmg`) |
| 本地加密归档包（密码 `infected`） | [d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.zip`) |
| 挂载主事件档案 | [[[事件] 恶意搜索广告持续仿冒Claude与Codex及Homebrew诱骗macOS开发者执行终端命令投递MacSync与AMOS案]] |

## 2. 实际攻击手法与静态逆向实证

- **“破解/越狱 AI 工具”高转化绕过心理**：由于目标主动下载本就不在官方商店上架的“灰产/破解 AI 客户端”，其对“未验证开发者”系统告警的戒备几乎降为零，主动右键打开甚至在终端执行 `xattr -cr` 的比例远高于常规办公软件诱饵。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_ai_client_dmg, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`underground_uncensored_wormgpt_ai_client_lure`
  - 规避与对抗特征：`2_57mb_unsigned_dmg_trojan, black_hat_targeting_backdoored_tool`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接标记未公证 `WormGPT*.dmg` 及黑产/破解 AI 桌面端诱饵命名模式。
  - **HSDR（高敏行为识别）**：阻断挂载执行后读取浏览器凭据、SSH 私钥、环境变量与加密钱包。
  - **3B-Agent**：在用户尝试为未知 AI 破解 DMG 解除隔离属性时发出高敏窃密提示。
