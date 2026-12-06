---
title: "[sample] macOS_RealTimeSpy_FakeExodusUpdate_26a2711c（木马化Exodus-MacOS-1.64.1-update.app捆绑商业监控RealTimeSpy窃密截屏）"
category: 密码框诱导
platform: macOS
family: RealTimeSpy
sha256: 26a2711c45674e3a3e6b14c6680809e9620bea57b6b83f40d70485aa4df8a5a6
archive_sha256: 11ce12eaa7740581c7ea8cfde45fd84c4255dbb201a5aafb4085bfcc3ea66aab
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\26a2711c45674e3a\rtcfg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\RealTimeSpy.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_trojanized_crypto_wallet_update
  - macos_auth_exec_privs
  - macos_keylog_screen_capture
coercion_mechanisms:
  - fake_exodus_wallet_1_64_1_update_lure
  - admin_authorization_prompt_coercion
evasion_techniques:
  - commercial_stalkerware_repackaging_as_wallet
  - periodic_http_php_log_exfil
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] macOS假CleanMyMac与钱包替换后弹出假Ledger Live三步恢复向导窃助记词.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
---

# [sample] macOS_RealTimeSpy_FakeExodusUpdate_26a2711c（木马化Exodus-MacOS-1.64.1-update.app捆绑商业监控RealTimeSpy窃密截屏）

> **一句话画像**：将商业 macOS 监控件 `RealTimeSpy`（`rtcfg`，186 KB）伪装成加密钱包更新包 **`Exodus-MacOS-1.64.1-update.app`** 的实测木马样本：调用 `AuthorizationExecuteWithPrivileges` 与 `osascript` 提权驻留，持续记录键盘输入、活动窗口与屏幕截图，打包凭据回传至 `realtime-spy-mac[.]com`（`add_rt_log.php`、`upload_ss.php`）。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `26a2711c45674e3a3e6b14c6680809e9620bea57b6b83f40d70485aa4df8a5a6` |
| 归档包 SHA-256 | `11ce12eaa7740581c7ea8cfde45fd84c4255dbb201a5aafb4085bfcc3ea66aab` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `RealTimeSpy` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `RealTimeSpy/Exodus-MacOS-1.64.1-update.app/Contents/MacOS/rtcfg` / `186,772` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名` (`id=N/A`) |
| 静态高敏行为命中 | `app_data_harvest, auth_exec_privs, browser_or_wallet_theft, osascript, screen_or_key_capture` |
| 本地解包实体路径 | [rtcfg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/26a2711c45674e3a/rtcfg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\26a2711c45674e3a\rtcfg`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [RealTimeSpy.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/RealTimeSpy.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\RealTimeSpy.zip`) |
| 挂载主事件档案 | [[[事件] macOS假CleanMyMac与钱包替换后弹出假Ledger Live三步恢复向导窃助记词]] |

## 2. 实际攻击手法与静态逆向实证

- **商业监控借壳加密钱包实证**：应用包外皮直接命名为 `Exodus-MacOS-1.64.1-update.app`，内部 `rtcfg` 链接 `Carbon`/`AppKit`/`ApplicationServices`，硬编码 10 余个 `realtime-spy-mac[.]com` 控制接口及 `password:acctid:compUser:event_target` 上报结构。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_trojanized_crypto_wallet_update, macos_auth_exec_privs, macos_keylog_screen_capture`
  - 诱导/胁迫机制：`fake_exodus_wallet_1_64_1_update_lure, admin_authorization_prompt_coercion`
  - 规避与对抗特征：`commercial_stalkerware_repackaging_as_wallet, periodic_http_php_log_exfil`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。
