---
title: "[sample] ModStealer_CrossPlatformNodeJS_75484707（2025-09 跨平台免杀Node.js窃密器全盘通配符扫描password/secret/credential配置）"
category: 密码框诱导
platform: macOS
family: ModStealer
sha256: 754847071523c4ab549693e433ec7887659f3c4ed383aac0434cd45f509ad0f2
archive_sha256: ef519a3563b58fa2642dd7018f589d7107bbcc218221b77f4c6f50962017cf79
first_seen: ObjectiveSee_Archive
parent_event: "[[[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ModStealer.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ModStealer.zip"
attack_surface: ["macos_nodejs_credential_stealer", "macos_browser_credential_theft"]
coercion_mechanisms: ["fake_recruiter_or_npm_project_delivery"]
evasion_techniques: ["heavily_obfuscated_javascript_244kb", "wildcard_credential_file_harvesting", "launchd_persistence"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, ModStealer]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] ModStealer_CrossPlatformNodeJS_75484707（2025-09 跨平台免杀Node.js窃密器全盘通配符扫描password/secret/credential配置）

> **一句话核心结论**：2025 年 9 月曝光时主流杀软检出率为零的跨平台 Node.js 窃密样本 `ModStealer/decoded.js`（`754847071523`），经高度混淆封装并按通配符 `*password*`、`*secret*`、`*config*`、`*credential*`、`*.json` 扫描收割开发密钥与浏览器钱包，辅以 `osascript` 与 `LaunchAgents` 驻留。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `754847071523c4ab549693e433ec7887659f3c4ed383aac0434cd45f509ad0f2` |
| 归档包 SHA-256 / 体积 | `ef519a3563b58fa2642dd7018f589d7107bbcc218221b77f4c6f50962017cf79` / `244,824` 字节（含 `4` 项） |
| 威胁家族 / 平台 / 来源池 | **ModStealer** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串]] |
| 归档内核心路径 | `ModStealer/decoded.js` |
| 载荷形态 | `Script/Text` (`ModStealer/decoded.js`) |
| 静态命中行为特征 | `browser_or_wallet_theft, launchd_persist, osascript` |
| 本地实体归档路径（密码 `infect3d`） | [ModStealer.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/ModStealer.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ModStealer.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **开发者凭据文件通配符收割实证**：解码脚本显式定义目标清单 `["*password*", "*secret*", "*config*", "*credential*", "*.json", "*.xml"]`，精准覆盖 `.env`、云 API Key 与钱包备份，同时命中 `browser_or_wallet_theft`、`osascript` 与 `launchd_persist`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_nodejs_credential_stealer`, `macos_browser_credential_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_recruiter_or_npm_project_delivery`
- **对抗规避手法（`evasion_techniques`）**：`heavily_obfuscated_javascript_244kb`, `wildcard_credential_file_harvesting`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
