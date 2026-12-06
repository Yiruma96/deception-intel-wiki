---
title: "[sample] Odyssey_ATTActiveArmorDMG_9a4b14a7（仿冒电信安全套件AT&T ActiveArmor的804KB Odyssey macOS DMG投递载体）"
category: 密码框诱导
platform: macOS
family: Odyssey
sha256: 9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71
first_seen: 2025-10-22
parent_event: "[[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9a4b14a7ff3cc644\9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71.dmg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71.zip"
attack_surface: ["macos_dmg_installer_lure", "macos_fake_password_dialog_chain"]
coercion_mechanisms: ["fake_att_activearmor_security_app_lure", "dmg_right_click_gatekeeper_bypass"]
evasion_techniques: ["compressed_dmg_container_masking", "brand_security_tool_masquerade"]
solvable_layers: ["HSDR", "3B-Agent", "SG"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, Odyssey]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Odyssey_ATTActiveArmorDMG_9a4b14a7（仿冒电信安全套件AT&T ActiveArmor的804KB Odyssey macOS DMG投递载体）

> **一句话核心结论**：804 KB Odyssey 磁盘映像投递载体 `ATTActiveArmor.dmg`（与 Wave 9 解剖的 `ATTActiveArmor` Mach-O 形成“完整 DMG 外壳 ↔ 内部二进制”配对实证），冒充美国运营商 AT&T 安全防护工具诱导用户挂载并绕过 Gatekeeper 运行窃密与假密码框。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71` |
| 威胁家族 / 平台 | **Odyssey** / macOS |
| 捕获日期（MalwareBazaar） | `2025-10-22` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |
| 原始样本名 / 体积 | `ATTActiveArmor.dmg` / `804,019` 字节 |
| 文件类型 / 签名状态 | `Script/Text` / `adhoc=False`, `id=N/A` |
| 本地样本实体路径 | [9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71.dmg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9a4b14a7ff3cc644/9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71.dmg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9a4b14a7ff3cc644\9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71.dmg`) |
| 本地加密归档包（密码 `infected`） | [9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **安全软件品牌借壳**：伪装知名运营商反诈防护软件 `AT&T ActiveArmor` 降低受害者对“需要输入开机密码完成安全组件安装”的戒心，形成完整 DMG 视觉图文指引 → 内部 `crypt<>` 加密二进制 → 假系统密码弹窗闭环。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 未公证 DMG 镜像冒充运营商安全品牌且挂载卷内含未签名/Ad-Hoc 可执行体 | **直接命中** |
| `HSDR` / `3B-Agent` | 拦截自 `/Volumes/ATTActiveArmor*` 启动的进程触发 `osascript` 假系统密码框与钥匙串读取 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_dmg_installer_lure`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_att_activearmor_security_app_lure`, `dmg_right_click_gatekeeper_bypass`
- **对抗规避手法（`evasion_techniques`）**：`compressed_dmg_container_masking`, `brand_security_tool_masquerade`
- **可解决分层（`solvable_layers`）**：`HSDR`, `3B-Agent`, `SG`
