---
title: "[sample] macOS_TurlaSnake_InstallAdobeFlashPlayer_b8ee4556（俄Turla APT macOS版Snake/Uroburos实样：伪装Install Adobe Flash Player.app com.addy.InstallAdobeFlash欺骗安装提权）"
category: 高危权限诱导
platform: macOS/Mach-O
family: Turla-Snake-macOS
sha256: b8ee4556dc09b28826359b98343a4e00680971a6f8c6602747bd5d723d26eaea
archive_sha256: 4d266c828a211d132f377c88c79f315e16e95d1ca87bd65868ee7a517d84769e
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b8ee4556dc09b288\Installdp"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Snake.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_fake_flash_installer_trojan
  - macos_apt_cross_platform_backdoor
coercion_mechanisms:
  - fake_adobe_flash_player_update_installer_lure
evasion_techniques:
  - spoofed_bundle_com_addy_installadobeflash
  - unsigned_2mb_x86_64_implant
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[APT] Turla水坑劫持政务网站弹出伪造Flash更新提示框诱导安装木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
---

# [sample] macOS_TurlaSnake_InstallAdobeFlashPlayer_b8ee4556（俄Turla APT macOS版Snake/Uroburos实样：伪装Install Adobe Flash Player.app com.addy.InstallAdobeFlash欺骗安装提权）

> **一句话画像**：俄罗斯国家级 APT 组织 **Turla** 著名旗舰木马 `Snake`（`Uroburos`）的 macOS 移植实样（2.01 MB `x86_64` 无签名 Mach-O）：外层伪装为 **`Install Adobe Flash Player.app`**（`CFBundleIdentifier=com.addy.InstallAdobeFlash`），借水坑假 Flash 更新提示诱导目标手动双击并输入管理员口令，在后台静默安装持久化加密远控内核/守护进程。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `b8ee4556dc09b28826359b98343a4e00680971a6f8c6602747bd5d723d26eaea` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/Mach-O` / `Turla-Snake-macOS` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `Snake/Install Adobe Flash Player.app/Installdp` / `x86_64` / `2,010,428` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `N/A` |
| Bundle ID / Name | `com.addy.InstallAdobeFlash` / `Install Adobe Flash Player` |
| 编译器与运行时 / 静态行为命中 | `binary_or_archive` / `wallet` |
| 本地解包实体路径 | [Installdp](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b8ee4556dc09b288/Installdp) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b8ee4556dc09b288\Installdp`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [Snake.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Snake.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Snake.zip`) |
| 挂载主事件档案 | [[[APT] Turla水坑劫持政务网站弹出伪造Flash更新提示框诱导安装木马]] |

## 2. 实际攻击手法与静态逆向实证

- **Bundle ID 与品牌强冲突实证**：正版 Adobe Flash 安装器采用 `com.adobe.*` 标识并由 Adobe 官方证书签名，本样本不仅完全无代码签名，还将 Bundle ID 写成 `com.addy.InstallAdobeFlash`。
- **跨平台 APT 沿用假更新社工入口**：证明即便是技术储备顶尖的 Turla APT，在 macOS 初始立足阶段依然高度依赖“假插件更新安装器”诱骗用户主动跨越 Gatekeeper 并授予管理员权限。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_flash_installer_trojan, macos_apt_cross_platform_backdoor`
  - 诱导/胁迫机制：`fake_adobe_flash_player_update_installer_lure`
  - 规避与对抗特征：`spoofed_bundle_com_addy_installadobeflash, unsigned_2mb_x86_64_implant`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：将已彻底退市的 `Install Adobe Flash Player` 名称 + 无 Adobe 官方签名（且 `com.addy.*` 伪造 Bundle ID）直接列为 100% 确定性高危特征。
  - **HSDR（高敏行为识别）**：拦截无签名假 Flash 安装器请求管理员提权或写入 `LaunchDaemons` 驻留。
  - **3B-Agent**：对任何网页或本地弹出的“Flash Player 更新”诱骗立即提示该插件已停止维护并阻断。
