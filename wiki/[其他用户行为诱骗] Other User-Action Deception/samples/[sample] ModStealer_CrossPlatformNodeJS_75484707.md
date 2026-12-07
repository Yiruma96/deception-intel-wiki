---
title: "[sample] ModStealer_CrossPlatformNodeJS_75484707（2025-09 跨平台免杀Node.js窃密器全盘通配符扫描password/secret/credential配置）"
category: 密码框诱导
platform: Cross-Platform
family: ModStealer
sha256: 754847071523c4ab549693e433ec7887659f3c4ed383aac0434cd45f509ad0f2
archive_sha256: ef519a3563b58fa2642dd7018f589d7107bbcc218221b77f4c6f50962017cf79
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\754847071523c4ab\\inner_extracted\\75484707_decoded.js"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\ModStealer.zip"
attack_surface: ["nodejs_cross_platform_infostealer", "developer_credential_and_wallet_harvest", "browser_profile_exfiltration"]
coercion_mechanisms: ["silent_background_execution", "sysupdater_dat_disguised_member"]
evasion_techniques: ["powershell_executionpolicy_bypass_hidden_launcher", "dual_windows_linux_persistence", "inline_270kb_javascript_no_external_deps"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, ModStealer]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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
| 本地实体归档路径（密码 `infect3d`） | [ModStealer.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/754847071523c4ab/inner_extracted/75484707_decoded.js) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\754847071523c4ab\inner_extracted\75484707_decoded.js`) |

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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 文件头 magic 为明文 `const w8` 的 270,709 字节 JavaScript，可直接 grep 出 C2 模板、HKCU Run 持久化命令、PowerShell 隐藏启动器与浏览器凭据目录清单，SG 静态层确实成立。
- **落盘二进制精确校验**：`SHA-256 = 754847071523c4ab549693e433ec7887659f3c4ed383aac0434cd45f509ad0f2` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/754847071523c4ab/inner_extracted/75484707_decoded.js)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：本地实体为明文 `const w8` 开头的 270 KB Node.js 脚本，归档含 `decoded.js`、`com.apple.system.session.plist`、`readme.txt`、`sysupdater.dat` 四个成员。实测行为字符串显示其经 `os.platform()` 分支在 Windows 侧写入 HKCU Run 键并布置 PowerShell 隐藏启动器，在 Linux 侧铺设 crontab 与 systemd 双重驻留，C2 走 `hxxp://${config[.]serverIp}` 模板上传。该样本无假密码弹窗、无网页登录框、无银行覆盖层，属后台静默窃密的跨平台投递载荷，应从 `[密码框诱导]` 主轨拆分至静默窃密子轨。

**本地磁盘实测证据锚点**：
- 本地实体 `decoded.js` 为 270,709 字节明文 JavaScript，SHA-256 `754847071523c4ab549693e433ec7887659f3c4ed383aac0434cd45f509ad0f2`，magic 为 `const w8`；所在归档共 4 个成员：`ModStealer/com.apple.system.session.plist`、`ModStealer/decoded.js`、`ModStealer/readme.txt`、`ModStealer/sysupdater.dat`。
- beh_hits 捕获 Windows 持久化命令：向 `...\Microsoft\Windows\CurrentVersion\Run` 写入值名 `WindowsUpdate`、数据为 `wscript.exe \"${wrapperPath}\"`，并落盘 `svchost.ps1` 与 `powershell.exe -ExecutionPolicy Bypass -File ... >nul 2>&1` 的隐藏批处理启动器。
- beh_hits 同时捕获 Linux 侧 `crontab -l` 查询 / `echo '${newCrontab}' | crontab -` 用户级定时任务与 systemd 用户服务两条持久化路径；C2 为模板化 `hxxp://${config[.]serverIp}/api/service/makelog`、`hxxp://${config[.]serverIp}/api/service/process/${config[.]uid}` 与 `hxxp://${config[.]serverUploadIP}/upload`。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的 `local_sample_path` 仍指向 `ModStealer.zip` 归档，未按 E1 修正落盘到 `.../inner_extracted/75484707_decoded.js`，与 ground_truth 的 sha256 匹配实体脱节。
- 原 MD 宣称的 `osascript` 与 `LaunchAgents` 驻留无法在 ground_truth 的 beh_hits 中复现——实测仅见 HKCU Run 键、`svchost.ps1` + `powershell.exe -ExecutionPolicy Bypass` 隐藏批处理、`crontab -l`/`| crontab -` 与 systemd 服务四条路径。
- 原 MD 平台标为单一 macOS，但字节内 `os.platform()==='win32' ? 'cmd.exe' : '/bin/bash'` 表明双平台分支，应归 Cross-Platform；归档提取器对 `decoded.js` 标记 `is_script=false`，与 MD 的 `Script/Text` 判定不一致。
<!-- CLAUDE_AUDIT_END -->
