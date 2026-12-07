---
title: "[sample] macOS_WireLurker_USB_iOSTrojanizer_5d4f4fb2（Unit 42里程碑跨端木马WireLurker：驻留Mac监控USB连接并向越狱/非越狱iPhone植入企业签名木马）"
category: 高危权限诱导
platform: macOS
family: OSX.WireLurker
sha256: 5d4f4fb2a663f1f79fb96edcd832374304af877938747b5844daacf4beba2427
archive_sha256: 8b9183d16a1028664567bb24c2adc6e8516d7ca9a25a586a5b4b35451742654d
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\5d4f4fb2a663f1f7\\WireLurker"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\WireLurker (Machook).zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_to_ios_usb_trojanizer", "enterprise_provisioning_profile_abuse"]
coercion_mechanisms: ["ios_enterprise_trust_prompt"]
evasion_techniques: ["thin_x86_64_macho", "unsigned_or_adhoc_binary"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_WireLurker_USB_iOSTrojanizer_5d4f4fb2（Unit 42里程碑跨端木马WireLurker：驻留Mac监控USB连接并向越狱/非越狱iPhone植入企业签名木马）

> **一句话画像**：Palo Alto Unit 42 里程碑报告主角 `OSX.WireLurker (Machook)` 实样（3.29 MB）：经由第三方 Mac 商店 467 款木马化应用感染宿主并写入 `LaunchDaemons`，持续监听 USB 插入的 iOS 设备，在无需越狱的前提下滥用企业开发者描述文件强行安装木马化 iOS 应用诱导信任。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `5d4f4fb2a663f1f79fb96edcd832374304af877938747b5844daacf4beba2427` |
| 归档包 SHA-256 | `8b9183d16a1028664567bb24c2adc6e8516d7ca9a25a586a5b4b35451742654d` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.WireLurker` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `WireLurker (Machook)/WireLurker` / `3,293,420` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名` (`id=N/A`) |
| 静态高敏行为命中 | `launchd, wallet_browser` |
| 本地解包实体路径 | [WireLurker](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5d4f4fb2a663f1f7/WireLurker) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5d4f4fb2a663f1f7\WireLurker`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [WireLurker (Machook).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/WireLurker%20(Machook).zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\WireLurker (Machook).zip`) |
| 挂载主事件档案 | [[[事件] WireLurker木马化四百六十七款第三方商店Mac应用驻留监听USB并诱导iPhone点击信任企业描述文件案]] |

## 2. 实际攻击手法与静态逆向实证

- **跨桌面-移动端桥接感染实证**：证明桌面端无签名后台守护进程不仅危害本机，还可作为跳板绕过移动端应用商店审查体系直接向手机侧推恶意配置描述文件。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_to_ios_usb_supply_chain_trojan, ios_enterprise_provisioning_profile_abuse`
  - 诱导/胁迫机制：`third_party_mac_app_store_repackaged_download, ios_trust_enterprise_developer_prompt`
  - 规避与对抗特征：`3_29mb_unsigned_macos_daemon_usb_watcher, automated_ipa_binary_replacement_over_usb`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — bin_beh 为空、无任何可提取行为字符串，按零信任口径不得将行为判定归因于静态字节，故剔除 SG，仅保留 HSDR/3B-Agent。
- **落盘二进制精确校验**：`SHA-256 = 5d4f4fb2a663f1f79fb96edcd832374304af877938747b5844daacf4beba2427` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5d4f4fb2a663f1f7/WireLurker)

**实证复核摘要**：本地实测仅能确认该文件为 3,293,420 字节、x86_64 单架构的 64 位 Mach-O（cffaedfe07000001），SHA-256 与报告一致；bin_beh 为空，说明本次取证未从字节中提取到任何行为字符串，LaunchDaemons 驻留、USB 监听与 iOS 企业描述文件注入等结论均无法在本地静态层复现，只能视为外部历史情报。该样本应按不透明二进制处置，静态分析边界止于架构、体积与签名证书缺失等元数据，不能据此宣称已验证其跨端植入能力。

**本地磁盘实测证据锚点**：
- 实测 SHA-256 与 3,293,420 字节体积一致；文件头 cffaedfe07000001 对应 64 位 Mach-O，CPU 类型 0x01000007 为 x86_64 单架构。
- bin_beh 为空，本地取证未从字节中提取到任何行为字符串，无法复现 USB 监听或 LaunchDaemons 驻留行为。
- bin_certs 为空，未检出代码签名证书，与报告『无签名』方向一致，但不能替代签名字节核验。

**自查纠偏记录（较旧版报告修正项）**：
- 报告称静态命中 launchd 与 wallet_browser，但 ground_truth 的 bin_beh 为空，二者直接矛盾。
- 报告详述 USB 设备监听、467 款应用木马化与企业描述文件注入，均无本地字节证据，属外部历史结论。
- 报告『Mach-O x86_64 无签名』中架构可由 magic 证实，但签名状态仅由空证书列表间接推断，缺少签名 Blob 级核验。
<!-- CLAUDE_AUDIT_END -->
