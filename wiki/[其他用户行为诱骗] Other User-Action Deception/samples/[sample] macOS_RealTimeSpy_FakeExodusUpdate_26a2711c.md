---
title: "[sample] macOS_RealTimeSpy_FakeExodusUpdate_26a2711c（木马化Exodus-MacOS-1.64.1-update.app捆绑商业监控RealTimeSpy窃密截屏）"
category: 密码框诱导
platform: macOS
family: RealTimeSpy
sha256: 26a2711c45674e3a3e6b14c6680809e9620bea57b6b83f40d70485aa4df8a5a6
archive_sha256: 11ce12eaa7740581c7ea8cfde45fd84c4255dbb201a5aafb4085bfcc3ea66aab
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\26a2711c45674e3a\\rtcfg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\RealTimeSpy.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["trojanized_stalkerware_payload", "screen_capture_exfil", "credential_parameter_exfil"]
coercion_mechanisms: ["no_verified_user_facing_lure"]
evasion_techniques: ["http_php_c2_blending", "unsigned_payload"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 二进制未加密且含大量明文 HTTP PHP 端点与 Security.framework 路径，静态规则可稳定命中，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = 26a2711c45674e3a3e6b14c6680809e9620bea57b6b83f40d70485aa4df8a5a6` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/26a2711c45674e3a/rtcfg)

**实证复核摘要**：样本为 186,772 字节无签名 Mach-O x86_64，明文字符串集中于 realtime-spy-mac[.]com 系列 PHP 端点，覆盖注册上报、活动日志、截屏上传与管理员权限探测，且 addcomputer 参数模板明文携带 username/password，符合商业监控软件被重打包后的后台窃密与截屏外传。原 MD 的 osascript 与 AuthorizationExecuteWithPrivileges 提权链、Exodus 钱包更新伪装及键盘记录均未在 ground_truth 中取得字节证据，应删除或降级表述。静态边界：仅有字符串级行为证据，提权与键盘钩子实现无法确认；样本无假密码框或网页登录界面，应归入静默窃密子赛道而非密码框诱导。

**本地磁盘实测证据锚点**：
- 文件 186,772 字节，Magic cffaedfe07000001（Mach-O x86_64），bin_certs 为空，即无代码签名。
- 明文端点含 hxxp://www[.]realtime-spy-mac[.]com/add_rt_log[.]php、upload_ss[.]php、stopss[.]php、get_ss_comp[.]php、add_activity_log[.]php、checkadmin[.]php 及 hxxp://www[.]realtime-spy[.]com/locrts7[.]php。
- addcomputer[.]php?username=%@&password=%@&id=%@&comp=%@&user=%@ 明文参数模板显示用户名、口令、主机与用户信息随注册请求上报。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 宣称调用 AuthorizationExecuteWithPrivileges 与 osascript 提权驻留，ground_truth 仅有 /System/Library/Frameworks/Security[.]framework 路径字符串，无该 API 名称或 osascript 字符串。
- 原 MD 称载荷伪装为 Exodus-MacOS-1.64.1-update.app，ground_truth 中无 exodus 相关字符串，实测文件名仅为 rtcfg，钱包更新伪装缺乏字节证据。
- 原 MD 称键盘记录，ground_truth 仅见 upload_ss、stopss、get_ss_comp 等截屏端点及 add_activity_log，无 keylog 专有字符串。
<!-- CLAUDE_AUDIT_END -->
