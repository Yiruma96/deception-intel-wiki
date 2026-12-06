---
title: "[sample] macOS_OSAMiner_InstallLOL_RunOnlyApplet_ec3a3a23（OSAMiner假英雄联盟安装器Install-LOL.app实样：仅25KB双架构Run-Only编译AppleScript逃逸源码审计）"
category: 密码框诱导
platform: macOS/AppleScript
family: OSAMiner
sha256: ec3a3a23177e973187283048295dac7b7e366ec9d49bdc9f20bdf645c9279cd4
archive_sha256: 4a14eca2cf6f930ad99a867e361090d9341e5fe037e36650215013a442d904d2
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ec3a3a23177e9731\applet"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\OSAMiner.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_run_only_applescript_applet
  - macos_pirated_game_installer_trojan
coercion_mechanisms:
  - fake_league_of_legends_installer_lure
evasion_techniques:
  - run_only_compiled_applescript_anti_decompile
  - legitimate_apple_scripteditor_applet_stub_25kb
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
---

# [sample] macOS_OSAMiner_InstallLOL_RunOnlyApplet_ec3a3a23（OSAMiner假英雄联盟安装器Install-LOL.app实样：仅25KB双架构Run-Only编译AppleScript逃逸源码审计）

> **一句话画像**：长期肆虐中文区 Mac 游戏玩家群体的 **`OSAMiner`** 典型实样 `Install-LOL.app`（`Contents/MacOS/applet`，25 KB Universal Fat，`CFBundleIdentifier=com.apple.ScriptEditor.id.main`）：表面借热门网游《英雄联盟》Mac 插件/安装器诱骗下载运行，核心恶意逻辑全部编译为 **Run-Only（只运行不可反编译）AppleScript**，利用系统正版 `ScriptEditor` 引导壳绕过针对 Mach-O 主程序的静态查杀并在后台窃取系统密码提权驻留。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `ec3a3a23177e973187283048295dac7b7e366ec9d49bdc9f20bdf645c9279cd4` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/AppleScript` / `OSAMiner` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `OSAMiner/Install-LOL.app/Contents/MacOS/applet` / `Universal Fat` / `25,032` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `N/A` |
| Bundle ID / Name | `com.apple.ScriptEditor.id.main` / `main` |
| 编译器与运行时 / 静态行为命中 | `binary_or_archive` / `packed_or_container_payload` |
| 本地解包实体路径 | [applet](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ec3a3a23177e9731/applet) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ec3a3a23177e9731\applet`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [OSAMiner.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/OSAMiner.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\OSAMiner.zip`) |
| 挂载主事件档案 | [[[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串]] |

## 2. 实际攻击手法与静态逆向实证

- **正版苹果 `applet` 壳 + Run-Only 脚本双盲区**：由于主可执行文件 `applet` 本身是系统 Script Editor 生成的标准 25 KB 通用启动器（无异常 API 导入），纯二进制查杀极易漏报，必须深度解析 `Contents/Resources/Scripts/main.scpt` 的 `FasdUAS` Run-Only 字节码或依赖运行期行为阻断。
- **中文区游戏外挂/安装器高发场景**：直击国内 Mac 玩家群体下载非官方游戏助手的高频诱骗路径。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_run_only_applescript_applet, macos_pirated_game_installer_trojan`
  - 诱导/胁迫机制：`fake_league_of_legends_installer_lure`
  - 规避与对抗特征：`run_only_compiled_applescript_anti_decompile, legitimate_apple_scripteditor_applet_stub_25kb`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：检测下载来源、无公证且 `CFBundleIdentifier` 为默认 `com.apple.ScriptEditor.id.*` 且包含 `FasdUAS` Run-Only 脚本的假游戏安装器捆绑包。
  - **HSDR（高敏行为识别）**：拦截由 `applet`/`osascript` 派生的特权密码弹窗、隐藏进程驻留及异常网络外联。
  - **3B-Agent**：针对假冒游戏安装器的伪装脚本弹窗给出风险提示。
