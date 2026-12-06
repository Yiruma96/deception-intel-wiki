---
title: "[sample] macOS_AMOS_2026Jan_FakeChatGPTAtlas_DMG_13894d94（2026-01-19 AMOS蹭OpenAI智能体浏览器热度仿冒ChatGPT_Atlas.dmg：266KB无公证DMG诱骗右键绕过Gatekeeper并弹密码框窃密）"
category: 高危权限诱导
platform: macOS/DMG
family: AMOS
sha256: 13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77
archive_sha256: 05d898dd6a63ad4ccbdddcf4d9f62c2ef9b63091179ace479db90af8f0859a21
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\13894d9441c78486\13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_fake_ai_browser_dmg
  - macos_gatekeeper_social_bypass
coercion_mechanisms:
  - openai_chatgpt_atlas_browser_launch_hype_lure
evasion_techniques:
  - 266kb_unsigned_dmg_container
  - rapid_ai_product_brand_hijack_2026
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] 恶意搜索广告持续仿冒Claude与Codex及Homebrew诱骗macOS开发者执行终端命令投递MacSync与AMOS案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
---

# [sample] macOS_AMOS_2026Jan_FakeChatGPTAtlas_DMG_13894d94（2026-01-19 AMOS蹭OpenAI智能体浏览器热度仿冒ChatGPT_Atlas.dmg：266KB无公证DMG诱骗右键绕过Gatekeeper并弹密码框窃密）

> **一句话画像**：**2026-01-19** 在野捕获的 `AmosStealer` AI 热点仿冒实样 **`ChatGPT_Atlas.dmg`**（266.3 KB 无公证 DMG）：精准蹭 OpenAI 推出的 macOS 智能体浏览器 **ChatGPT Atlas** 首发热度，通过仿冒官网或搜索广告导流诱导早期尝鲜开发者与办公用户手动绕过 Gatekeeper 挂载运行，随后触发 AMOS 假系统密码框窃取钥匙串、浏览器凭据与 API 密钥。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `AMOS` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `ChatGPT_Atlas.dmg` / `2026-01-19` / `266,327` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `AmosStealer, dmg` |
| 本地解包实体路径 | [13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/13894d9441c78486/13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\13894d9441c78486\13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77.dmg`) |
| 本地加密归档包（密码 `infected`） | [13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77.zip`) |
| 挂载主事件档案 | [[[事件] 恶意搜索广告持续仿冒Claude与Codex及Homebrew诱骗macOS开发者执行终端命令投递MacSync与AMOS案]] |

## 2. 实际攻击手法与静态逆向实证

- **AI 旗舰新品极速武器化实证**：正版桌面浏览器安装包通常超过百兆字节且由 `OpenAI, L.L.C.` 官方公证，本样本仅 **266 KB** 且完全无公证签名，印证“热点 AI 客户端名 + 极小体积无公证 DMG”的高置信度静态识别特征。
- **与同批 `WormGPT.dmg`（`d5ab0d26`）呼应**：两起 2025-12 至 2026-01 的 AI 主题 DMG 证实大模型桌面客户端已成为 macOS 窃密投毒最热门诱饵类别之一。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_ai_browser_dmg, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`openai_chatgpt_atlas_browser_launch_hype_lure`
  - 规避与对抗特征：`266kb_unsigned_dmg_container, rapid_ai_product_brand_hijack_2026`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接阻断命名含 `ChatGPT`/`Atlas`/`Claude`/`DeepSeek` 却缺失对应厂商官方 Developer ID 公证且体积 < 5 MB 的异常 DMG。
  - **HSDR（高敏行为识别）**：拦截挂载镜像内脚本/二进制执行 `xattr` 去隔离、`osascript` 循环密码框与钥匙串读取。
  - **page-tagger / 3B-Agent**：在搜索广告跳转假 AI 官网下载页及 DMG 拖拽/右键绕过引导图处实时预警。
