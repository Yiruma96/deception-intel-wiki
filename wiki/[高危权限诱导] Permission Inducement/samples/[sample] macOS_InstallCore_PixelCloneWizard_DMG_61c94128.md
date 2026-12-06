---
title: "[sample] macOS_InstallCore_PixelCloneWizard_DMG_61c94128（InstallCore像素级仿苹果原生安装向导DMG实样：1.79MB捆绑投毒安装器诱骗管理员授权与静默下发多款流氓载荷）"
category: 高危权限诱导
platform: macOS/DMG
family: InstallCore
sha256: 61c941280e3f49e176361a1696200ab304a7c10b529e418bf14fae0642d18118
archive_sha256: c7c6da4840fa79e6682b3de0701bf42bd5d7f9b41e9824b7f0d9b2452c45e984
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\61c941280e3f49e1\installCore.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\InstallCore.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_fake_native_installer_wizard_dmg
  - macos_admin_password_bundle_dropper
coercion_mechanisms:
  - pixel_cloned_apple_installer_wizard_ui
  - right_click_open_gatekeeper_bypass_graphic
evasion_techniques:
  - unsigned_1_79mb_dmg_wrapper
  - dynamic_remote_offer_payload_fetch
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
---

# [sample] macOS_InstallCore_PixelCloneWizard_DMG_61c94128（InstallCore像素级仿苹果原生安装向导DMG实样：1.79MB捆绑投毒安装器诱骗管理员授权与静默下发多款流氓载荷）

> **一句话画像**：macOS 历史上影响面最广的捆绑投毒安装器家族 **`InstallCore`** 代表实样 `installCore.dmg`（1.79 MB）：通过搜索引擎盗版/免费软件下载站分发，界面像素级克隆 macOS 原生 `Installer.app` 向导并附带“右键→打开”图文绕过指引，在用户填入管理员密码完成安装的同时静默捆绑下发广告木马、浏览器劫持扩展与配置描述文件。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `61c941280e3f49e176361a1696200ab304a7c10b529e418bf14fae0642d18118` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `InstallCore` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `InstallCore/installCore.dmg` / `DMG` / `1,787,406` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `N/A` |
| 编译器与运行时 / 静态行为命中 | `binary_or_archive` / `packed_or_container_payload` |
| 本地解包实体路径 | [installCore.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/61c941280e3f49e1/installCore.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\61c941280e3f49e1\installCore.dmg`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [InstallCore.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/InstallCore.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\InstallCore.zip`) |
| 挂载主事件档案 | [[[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案]] |

## 2. 实际攻击手法与静态逆向实证

- **假安装向导范式源头实证**：与同期 `MacInstaller.dmg`（`6e22a1d9`）、`Xamloader.dmg`（`11ae97b5`）及 `MacVX.dmg`（`c0a0c4ca`）共同构成 macOS 经典 DMG 假安装器样本族，清晰呈现该诱导手法如何演化为今日 `Cthulhu`/`AMOS` 的右键打开+假密码框套路。
- **管理员授权“一票多用”滥用**：用户本意仅为安装单一软件输入一次管理员密码，安装器随即复用特权静默部署多款未披露的持久化组件。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_native_installer_wizard_dmg, macos_admin_password_bundle_dropper`
  - 诱导/胁迫机制：`pixel_cloned_apple_installer_wizard_ui, right_click_open_gatekeeper_bypass_graphic`
  - 规避与对抗特征：`unsigned_1_79mb_dmg_wrapper, dynamic_remote_offer_payload_fetch`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：识别无公证或命中黑名单模板结构的 `InstallCore` 系列 DMG 镜像。
  - **HSDR（高敏行为识别）**：监控下载来源安装器获管理员权后向 `LaunchAgents`/`LaunchDaemons` 或浏览器扩展目录静默批量写入非目标组件。
  - **page-tagger / 3B-Agent**：识别非 `/System/Library/CoreServices/Installer.app` 进程渲染的高仿系统安装向导与“右键打开”规避图。
