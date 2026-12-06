---
title: "[sample] OSX_Siggen_FakeWhatsAppDropBox_6f551940（假WhatsApp应用包内藏DropBox执行体+伪造inc.dropbox.com+LSUIElement隐藏）"
category: 高危权限诱导
platform: macOS
family: OSX.Siggen
sha256: 6f551940380e2a4d4db3c9b25e85ef9d3c7628dbb60994b0ec066024cd355d45
archive_sha256: 6e7c3b518e0f501ae2c83431562ecbbe48f9cb3f764568142d96561f03361662
first_seen: ObjectiveSee_Archive
parent_event: "[[[事件] OSX.Siggen克隆WhatsApp桌面版下载站投递Platypus封装应用捆绑包冒用Dropbox标识驻留案]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Siggen.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Siggen.zip"
attack_surface: ["macos_trojanized_installer_app", "macos_admin_elevation"]
coercion_mechanisms: ["cloned_whatsapp_desktop_download_lure"]
evasion_techniques: ["lsui_element_dock_hiding", "spoofed_inc_dropbox_bundle_id", "quarantine_bypass", "launchctl_watchdog_script"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 高危权限诱导, OSX.Siggen]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] OSX_Siggen_FakeWhatsAppDropBox_6f551940（假WhatsApp应用包内藏DropBox执行体+伪造inc.dropbox.com+LSUIElement隐藏）

> **一句话核心结论**：真实 Objective-See `Siggen.zip` 实测套件（`WhatsAppService.app/Contents/MacOS/DropBox` `6f551940380e` + 守护脚本 `c.sh`），外壳冒充 WhatsApp 桌面版、内部 `Info.plist` 却伪造 `inc.dropbox.com` 且置 `LSUIElement=True`，集提权、清除隔离与 `launchctl` 远程开关控制于一体。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `6f551940380e2a4d4db3c9b25e85ef9d3c7628dbb60994b0ec066024cd355d45` |
| 归档包 SHA-256 / 体积 | `6e7c3b518e0f501ae2c83431562ecbbe48f9cb3f764568142d96561f03361662` / `94,162` 字节（含 `15` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.Siggen** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] OSX.Siggen克隆WhatsApp桌面版下载站投递Platypus封装应用捆绑包冒用Dropbox标识驻留案]] |
| 归档内核心路径 | `Siggen/WhatsAppService.app/Contents/MacOS/DropBox` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| Info.plist 关键属性 | `CFBundleIdentifier=inc.dropbox.com` / `CFBundleName=DropBox` / `LSUIElement=True` |
| 静态命中行为特征 | `auth_exec_privs, browser_or_wallet_theft, launchd_persist, quarantine_bypass, remote_stage_fetch` |
| 本地实体归档路径（密码 `infect3d`） | [Siggen.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Siggen.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Siggen.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **跨品牌套娃与远程开关守卫**：包内 `c.sh` 轮询 `hxxp://usb[.]mine[.]nu/p.php` 检查 `'open'` 指令并核对 `launchctl list | grep HEYgiNb` 维持驻留，主 Mach-O 同步命中 `auth_exec_privs`、`quarantine_bypass`、`browser_or_wallet_theft` 与 `launchd_persist`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_trojanized_installer_app`, `macos_admin_elevation`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`cloned_whatsapp_desktop_download_lure`
- **对抗规避手法（`evasion_techniques`）**：`lsui_element_dock_hiding`, `spoofed_inc_dropbox_bundle_id`, `quarantine_bypass`, `launchctl_watchdog_script`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
