---
title: "[sample] macOS_XcodeSpy_SecondHuobi_TCCSupplyChain_6d93a714（XcodeSpy供应链攻击实样：伪装Huobi交易所相关second_huobi编译产物+恶意Run Script继承Xcode TCC权限窃听录屏）"
category: 高危权限诱导
platform: macOS/Mach-O
family: XcodeSpy
sha256: 6d93a714dd008746569c0fbd00fadccbd5f15eef06b200a4e831df0dc8f3d05b
archive_sha256: e0318520361451dd23ea4bf682e2784711a86fdfbed11c0fb31c187c1c6ab103
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6d93a714dd008746\update_556a2174398890e3d628aec0163a42a7b7fb8ffd"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\XcodeSpy.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_xcode_run_script_supply_chain
  - macos_tcc_inheritance_abuse
coercion_mechanisms:
  - open_source_ios_xcode_project_build_lure
evasion_techniques:
  - linker_signed_second_huobi_55554944_adhoc
  - inherit_parent_xcode_tcc_permissions
  - crypto_exchange_dev_targeting
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[APT] XcodeSpy篡改开源iOS动画工程Run Script诱导Mac开发者编译植入EggShell弹密码框与录屏窃听案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
---

# [sample] macOS_XcodeSpy_SecondHuobi_TCCSupplyChain_6d93a714（XcodeSpy供应链攻击实样：伪装Huobi交易所相关second_huobi编译产物+恶意Run Script继承Xcode TCC权限窃听录屏）

> **一句话画像**：知名 macOS 开发者供应链木马 **`XcodeSpy`** 实样（334 KB `x86_64` ObjC Mach-O）：内部代码签名 ID 直接暴露针对加密交易所开发者的定向代号 **`second_huobi-55554944020be5da302331f4b8af1314f47dc18d`**，静态同时命中 `wallet` 与 `tcc_spy` 隐私监控原语，通过篡改开源 Xcode 工程 `Run Script` 在开发者点击 Build 时静默继承 Xcode 已获批的磁盘/麦克风/录屏 TCC 权限并投放 EggShell 后门。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `6d93a714dd008746569c0fbd00fadccbd5f15eef06b200a4e831df0dc8f3d05b` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/Mach-O` / `XcodeSpy` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `XcodeSpy/update_556a2174398890e3d628aec0163a42a7b7fb8ffd` / `x86_64` / `333,904` 字节 |
| 代码签名链 / CodeSign ID | `Ad-Hoc 临时签名` / `second_huobi-55554944020be5da302331f4b8af1314f47dc18d` |
| Bundle ID / Name | `$(PRODUCT_BUNDLE_IDENTIFIER)` / `$(PRODUCT_NAME)` |
| 编译器与运行时 / 静态行为命中 | `objc` / `wallet, tcc_spy` |
| 本地解包实体路径 | [update_556a2174398890e3d628aec0163a42a7b7fb8ffd](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6d93a714dd008746/update_556a2174398890e3d628aec0163a42a7b7fb8ffd) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6d93a714dd008746\update_556a2174398890e3d628aec0163a42a7b7fb8ffd`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [XcodeSpy.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/XcodeSpy.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\XcodeSpy.zip`) |
| 挂载主事件档案 | [[[APT] XcodeSpy篡改开源iOS动画工程Run Script诱导Mac开发者编译植入EggShell弹密码框与录屏窃听案]] |

## 2. 实际攻击手法与静态逆向实证

- **精准靶向 Web3/交易所研发人员实证**：`LC_CODE_SIGNATURE` 标识符明确出现 `second_huobi`，配套 `$(PRODUCT_BUNDLE_IDENTIFIER)` 未展开构建模板，证实攻击者直接基于 Xcode 编译链定向攻击加密金融研发终端。
- **父进程 TCC 权限静默继承盲区**：由于脚本由开发者主动点击构建的 `Xcode` 拉起，系统不会再次向用户弹出高敏权限确认窗，对仅靠 UI 弹窗监控的防御构成经典绕过，需由 `SG` 工程构建阶段审计 + `HSDR` 子进程 TCC 越权外联补齐。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_xcode_run_script_supply_chain, macos_tcc_inheritance_abuse`
  - 诱导/胁迫机制：`open_source_ios_xcode_project_build_lure`
  - 规避与对抗特征：`linker_signed_second_huobi_55554944_adhoc, inherit_parent_xcode_tcc_permissions, crypto_exchange_dev_targeting`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：扫描待打开 `.xcodeproj/project.pbxproj` 中的混淆 `Run Script` 阶段，并对无有效开发者证书的 `second_huobi-55554944` 临时签名 Mach-O 静态定性。
  - **HSDR（高敏行为识别）**：拦截由 `xcodebuild`/`Xcode` 派生的未签名后台常驻进程访问加密钱包、键盘监听或隐蔽回连。
  - **3B-Agent**：针对陌生开源 Xcode 项目触发非构建类网络下载与密码框弹出给出研发供应链高危预警。
