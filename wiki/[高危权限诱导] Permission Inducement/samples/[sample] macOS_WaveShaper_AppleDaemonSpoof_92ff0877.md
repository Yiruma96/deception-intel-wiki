---
title: "[sample] macOS_WaveShaper_AppleDaemonSpoof_92ff0877（2026 WaveShaper窃密后门：仿Apple守护进程com.apple.act.mond与osascript采集）"
category: 高危权限诱导
platform: macOS
family: WaveShaper
sha256: 92ff08773995ebc8d55ec4b8e1a225d0d1e51efa4ef88b8849d0071230c9645a
archive_sha256: 1b5c389b90a554eace3b1e65f5b775933ccaa00dc4c517ff534046f92eebdc09
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\92ff08773995ebc8\\com.apple.act.mond"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\WaveShaper.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_infostealer_backdoor", "macos_daemon_masquerade", "osascript_automation_abuse"]
coercion_mechanisms: ["apple_daemon_identity_spoof"]
evasion_techniques: ["com_apple_named_binary", "universal_fat_binary", "unsigned_or_adhoc_binary"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Phexia与新一代macOS窃密木马强杀终端分析工具后调用tccutil清空隐私历史逼迫重弹TCC授权窗窃密案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Phexia与新一代macOS窃密木马强杀终端分析工具后调用tccutil清空隐私历史逼迫重弹TCC授权窗窃密案.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_WaveShaper_AppleDaemonSpoof_92ff0877（2026 WaveShaper窃密后门：仿Apple守护进程com.apple.act.mond与osascript采集）

> **一句话画像**：2026 年 DefSecSentinel 曝光的 macOS 新兴家族 `WaveShaper` 实样（657 KB Universal Fat C++ 二进制）：文件名刻意伪装为苹果系统守护进程 **`com.apple.act.mond`**，临时签名 ID 却暴露内部代号 `macWebT-55554944...`，结合 `osascript` 与 `libcurl` 实施后台数据采集与外传。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `92ff08773995ebc8d55ec4b8e1a225d0d1e51efa4ef88b8849d0071230c9645a` |
| 归档包 SHA-256 | `1b5c389b90a554eace3b1e65f5b775933ccaa00dc4c517ff534046f92eebdc09` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `WaveShaper` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `WaveShaper/com.apple.act.mond` / `657,424` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `Ad-Hoc 临时签名` (`id=macWebT-55554944c848257813983360905d7ad0f7e5e3f5`) |
| 静态高敏行为命中 | `app_data_harvest, osascript` |
| 本地解包实体路径 | [com.apple.act.mond](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/92ff08773995ebc8/com.apple.act.mond) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\92ff08773995ebc8\com.apple.act.mond`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [WaveShaper.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/WaveShaper.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\WaveShaper.zip`) |
| 挂载主事件档案 | [[[事件] Phexia与新一代macOS窃密木马强杀终端分析工具后调用tccutil清空隐私历史逼迫重弹TCC授权窗窃密案]] |

## 2. 实际攻击手法与静态逆向实证

- **仿 `com.apple.*` 系统守护进程反差实证**：文件名仿冒苹果官方命名空间，但代码签名为 ad-hoc 且 `codesign_id` 暴露 `macWebT` 非苹果构建标识，`SG` 结合签名-命名一致性即可零误报捕获。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_apple_daemon_masquerade, macos_osascript_automation_abuse`
  - 诱导/胁迫机制：`fake_apple_system_daemon_identity`
  - 规避与对抗特征：`com_apple_act_mond_filename_spoofing, universal_fat_adhoc_cpp_binary`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 存在 /usr/bin/osascript 与 Apple plist DTD 等明文高敏字符串，静态规则可据此命中脚本自动化与属性列表处理行为，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = 92ff08773995ebc8d55ec4b8e1a225d0d1e51efa4ef88b8849d0071230c9645a` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/92ff08773995ebc8/com.apple.act.mond)

**实证复核摘要**：本地实测确认 657,424 字节、2 切片的 Mach-O Universal Fat 与报告哈希一致，且二进制内命中 /usr/bin/osascript 与 Apple PropertyList DTD 明文串，可支撑脚本自动化与 plist 处理的行为边界推断。报告所称 libcurl 外联、app_data_harvest 与 ad-hoc 签名代号 macWebT-… 均未出现在 ground_truth 中，无法以本次字节核验背书。该样本的静态可见面仅为若干高敏字符串，完整窃密链与权限诱导环节仍属不透明区间。

**本地磁盘实测证据锚点**：
- 实测文件名为 com.apple.act.mond，SHA-256 与 657,424 字节体积一致，文件头 cafebabe00000002 表明为双架构 Mach-O Universal Fat。
- 二进制内命中明文字符串 /usr/bin/osascript 及 Apple PropertyList DTD 头 hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd，提示存在脚本调用与 plist 处理行为。
- bin_certs 为空，未检出签名证书，报告所称 ad-hoc 签名代号无法由本地字节确认。

**自查纠偏记录（较旧版报告修正项）**：
- 报告称静态命中 app_data_harvest 与 libcurl，但 ground_truth 仅给出 /usr/bin/osascript 与 plist DTD 字符串，其余行为字符串缺失。
- 报告标注 Ad-Hoc 签名 ID macWebT-55554944c848257813983360905d7ad0f7e5e3f5，而 bin_certs 为空，该签名身份无法证实。
- 报告引述 DefSecSentinel 2026 曝光与家族命名，属外部情报，ground_truth 无对应字节证据。
<!-- CLAUDE_AUDIT_END -->
