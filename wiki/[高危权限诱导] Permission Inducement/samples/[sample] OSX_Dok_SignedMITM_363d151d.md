---
title: "[sample] OSX_Dok_SignedMITM_363d151d（有效Apple开发者签名锁死全屏假更新框骗管理员密码+植入流氓根证书）"
category: 高危权限诱导
platform: macOS
family: OSX.Dok
sha256: 363d151d451a9687d5c0863933a15f7968d3d7018b26f6ba8df54dea9e2f635c
archive_sha256: 7731de7c9fc9bc153c8849090f65f1d934b6c65d2026290c58c32bb4adfff369
first_seen: Historical/LocalPool
parent_event: "[[[事件] OSX.Dok带有效开发者签名突破Gatekeeper后锁死全屏伪造系统更新框骗取密码植入受信任根证书劫持流量案]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Dok.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Dok.zip"
attack_surface: ["macos_fake_password_dialog", "macos_root_ca_install", "macos_mitm_proxy_hijack"]
coercion_mechanisms: ["fullscreen_modal_lockout", "fake_macos_security_update_prompt", "infinite_password_demand_until_ok"]
evasion_techniques: ["valid_apple_developer_id_cert", "lsui_element_dock_hiding", "trusteer_appstore_bundle_spoof", "homebrew_socat_tor_mitm"]
solvable_layers: ["HSDR", "page-tagger", "3B-Agent", "SG"]
tags: [实测在野样本, 个案逆向剖析, macOS, 高危权限诱导, OSX.Dok]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] OSX_Dok_SignedMITM_363d151d（有效Apple开发者签名锁死全屏假更新框骗管理员密码+植入流氓根证书）

> **一句话核心结论**：真实 Objective-See `Dok.zip` 实测二进制（`Dokument.app/Contents/MacOS/AppStore`），携有效苹果开发者证书 `Seven Muller (FUP9692NN6)` 与 `LSUIElement=True` 隐藏 Dock 图标，全屏锁死桌面弹出 `'password and click OK'` 假系统更新密码窗，骗取管理员口令后向 `System.keychain` 植入流氓根证书劫持全部 HTTPS 流量。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `363d151d451a9687d5c0863933a15f7968d3d7018b26f6ba8df54dea9e2f635c` |
| 归档包 SHA-256 / 体积 | `7731de7c9fc9bc153c8849090f65f1d934b6c65d2026290c58c32bb4adfff369` / `223,254` 字节（含 `18` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.Dok** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] OSX.Dok带有效开发者签名突破Gatekeeper后锁死全屏伪造系统更新框骗取密码植入受信任根证书劫持流量案]] |
| 归档内核心路径 | `Dok/Dok.B/Dokument.app/Contents/MacOS/AppStore` |
| Mach-O 架构 / 签名链 | `x86_64` / `Developer ID Application: Seven Muller (FUP9692NN6)` (`id=Trusteer.AppStore`) |
| Info.plist 关键属性 | `CFBundleIdentifier=Trusteer.AppStore` / `LSUIElement=True` |
| 静态命中行为特征 | `launchd_persist, remote_stage_fetch, root_cert_install` |
| 本地实体归档路径（密码 `infect3d / infected`） | [Dok.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Dok.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Dok.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **合法签名 + 隐藏后台属性**：`Dok.A`/`Dok.B` 中 `Dokument.app` 均以真实苹果开发者证书 `Developer ID Application: Seven Muller (FUP9692NN6)` 签名，BundleID 伪装成安全厂商与苹果混合名 `Trusteer.AppStore`，`Info.plist` 设置 `LSUIElement=True` 彻底隐藏菜单栏与 Dock 图标。
- **全屏强胁迫假更新密码框**：界面 nib/字符串直接检出 `'password and click OK'`（`ObjectID = "58i-HG-y3j"`）与 `'administrator privileges'`，通过最高窗口层级遮蔽屏幕阻断正常切换，直至受害者输入真实开机密码。
- **流氓根证书与全局代理劫持**：静态检出 `Keychains/System.keychain %@`、`root_cert_install`（调用 `security add-trusted-cert`）、`launchd_persist` 及拉取 `Homebrew/install` 部署本地转发代理，实现对所有网银与邮件 HTTPS 流量的透明中间人窃密。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `page-tagger` / `3B-Agent` | 非苹果官方进程弹出全屏遮蔽式“系统更新需要管理员密码”模态窗（进程归属与视觉声称强冲突） | **直接命中** |
| `HSDR` | 拦截非系统更新进程向 `System.keychain` 注入受信任根证书与篡改全局代理配置 | **直接命中** |
| `SG` | 个人开发者证书却冒用 `Trusteer.AppStore` + `LSUIElement=True` + 根证书注入调用链 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_fake_password_dialog`, `macos_root_ca_install`, `macos_mitm_proxy_hijack`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fullscreen_modal_lockout`, `fake_macos_security_update_prompt`, `infinite_password_demand_until_ok`
- **对抗规避手法（`evasion_techniques`）**：`valid_apple_developer_id_cert`, `lsui_element_dock_hiding`, `trusteer_appstore_bundle_spoof`, `homebrew_socat_tor_mitm`
- **可解决分层（`solvable_layers`）**：`HSDR`, `page-tagger`, `3B-Agent`, `SG`
