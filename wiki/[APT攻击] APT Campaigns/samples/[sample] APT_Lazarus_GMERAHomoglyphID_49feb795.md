---
title: "[sample] APT_Lazarus_GMERAHomoglyphID_49feb795（朝鲜Lazarus克隆交易端：有效开发者签名+大写I冒充l的同形字com.appIe.Trezarusios）"
category: APT攻击
platform: macOS
family: OSX.GMERA
sha256: 49feb795e6d9bce63ee445e581c4cf4a8297fbf7848b6026538298d708bed172
archive_sha256: c08c30e956c20ba2c2b4f671344dcf5c45ff66c9b03d32fad58951bc543d86bd
first_seen: ObjectiveSee_Archive
parent_event: "[[[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\GMERA.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\GMERA.zip"
attack_surface: ["macos_signed_trojanized_crypto_app", "macos_apt_implant"]
coercion_mechanisms: ["cloned_crypto_trading_terminal_licatrade_lure"]
evasion_techniques: ["valid_apple_developer_id_cert", "homoglyph_com_appIe_capital_i_bundle_id", "base64_bash_persistence_script"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, OSX.GMERA]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] APT_Lazarus_GMERAHomoglyphID_49feb795（朝鲜Lazarus克隆交易端：有效开发者签名+大写I冒充l的同形字com.appIe.Trezarusios）

> **一句话核心结论**：真实 Objective-See `GMERA.zip` 实测套件（`Licatrade` `49feb795e6d9` + `Cointrazer/nytyntrun.sh`），携真实有效苹果开发者签名 `Andrei Sobolev (A265HSB92F)`，并在 CodeDirectory 中用**大写 `I` 替代小写 `l` 构造同形字标识 `com.appIe.Trezarusios.Trezarus`** 欺骗人工与静态规则。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `49feb795e6d9bce63ee445e581c4cf4a8297fbf7848b6026538298d708bed172` |
| 归档包 SHA-256 / 体积 | `c08c30e956c20ba2c2b4f671344dcf5c45ff66c9b03d32fad58951bc543d86bd` / `21,123,036` 字节（含 `7` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.GMERA** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）]] |
| 归档内核心路径 | `GMERA/Licatrade/Licatrade` |
| Mach-O 架构 / 签名链 | `x86_64` / `Developer ID Application: Andrei Sobolev (A265HSB92F)` (`id=com.appIe.Trezarusios.Trezarus`) |
| 静态命中行为特征 | `launchd_persist, remote_stage_fetch` |
| 本地实体归档路径（密码 `infect3d`） | [GMERA.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/GMERA.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\GMERA.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **macOS 签名标识符同形字欺诈实证**：`com.appIe.Trezarusios.Trezarus` 中的 `appIe` 实为 `a-p-p-大写I-e`，配合合法苹果开发者证书（TeamID `A265HSB92F`）同时绕过 Gatekeeper 与粗放的 `com.apple.` 前缀规则；外联 `nagsrsdfsudinasa[.]com/link.php` 与 `stepbystepby[.]com/link.php`，内附 Base64 编码脚本 `nytyntrun.sh`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_signed_trojanized_crypto_app`, `macos_apt_implant`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`cloned_crypto_trading_terminal_licatrade_lure`
- **对抗规避手法（`evasion_techniques`）**：`valid_apple_developer_id_cert`, `homoglyph_com_appIe_capital_i_bundle_id`, `base64_bash_persistence_script`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
