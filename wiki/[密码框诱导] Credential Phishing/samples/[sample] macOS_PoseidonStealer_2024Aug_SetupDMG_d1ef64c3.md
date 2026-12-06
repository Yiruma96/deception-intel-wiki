---
title: "[sample] macOS_PoseidonStealer_2024Aug_SetupDMG_d1ef64c3（2024-08-19 PoseidonStealer Setup.dmg实样：1.13MB磁盘映像借搜索广告诱导右键绕过拦截与密码框窃密）"
category: 密码框诱导
platform: macOS/DMG
family: Poseidon
sha256: d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46
archive_sha256: 246c843aa622743d300a611b1568a056b8721ab477fe81fd35c4a3dc41e9c851
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d1ef64c3be316b24\d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_fake_setup_dmg
  - macos_credential_and_keychain_stealer
coercion_mechanisms:
  - search_ad_setup_dmg_right_click_open_lure
evasion_techniques:
  - 1_13mb_unsigned_poseidon_dmg
  - xprotect_algorithm_reuse_evasion
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] Poseidon Stealer借搜索广告伪造macOS软件DMG引导右键打开并弹假密码框案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
---

# [sample] macOS_PoseidonStealer_2024Aug_SetupDMG_d1ef64c3（2024-08-19 PoseidonStealer Setup.dmg实样：1.13MB磁盘映像借搜索广告诱导右键绕过拦截与密码框窃密）

> **一句话画像**：**2024-08-19** 捕获的 **`PoseidonStealer`** 实样 **`Setup.dmg`**（1.13 MB 无公证 DMG，与 5 天后同家族 `Launcher.dmg` `82bda195` 并行活跃）：代表 2024 年下半年接替/分流 AMOS 的主流 macOS MaaS 窃密镜像，通过 Google 搜索广告导流诱导用户右键打开绕过 Gatekeeper 并借循环系统密码框收割钥匙串、Apple Notes 与 160+ 浏览器/钱包扩展数据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `Poseidon` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Setup.dmg` / `2024-08-19` / `1,130,280` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg, PoseidonStealer` |
| 本地解包实体路径 | [d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d1ef64c3be316b24/d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d1ef64c3be316b24\d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.dmg`) |
| 本地加密归档包（密码 `infected`） | [d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.zip`) |
| 挂载主事件档案 | [[[事件] Poseidon Stealer借搜索广告伪造macOS软件DMG引导右键打开并弹假密码框案]] |

## 2. 实际攻击手法与静态逆向实证

- **与 Wave 30 `Poseidon` Mach-O（`23f900e9`）形成“外层 DMG 载体 + 内层 Universal Fat 载荷”双视角覆盖**：支撑评审委员会关于 macOS 窃密器全生命周期（下载镜像 -> 挂载诱导 -> 进程窃密）的分层拦截论证。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_setup_dmg, macos_credential_and_keychain_stealer`
  - 诱导/胁迫机制：`search_ad_setup_dmg_right_click_open_lure`
  - 规避与对抗特征：`1_13mb_unsigned_poseidon_dmg, xprotect_algorithm_reuse_evasion`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：阻断无 Apple 公证的外部下载 `Setup.dmg` 并解析内嵌 Mach-O 临时签名特征。
  - **HSDR（高敏行为识别）**：拦截运行期密码弹窗、钥匙串访问与 Apple Notes 数据库窃取。
  - **page-tagger / 3B-Agent**：针对定制 DMG 右键打开背景图与假密码窗双重预警。
