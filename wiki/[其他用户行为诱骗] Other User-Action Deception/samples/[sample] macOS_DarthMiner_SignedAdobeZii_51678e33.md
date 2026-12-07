---
title: "[sample] macOS_DarthMiner_SignedAdobeZii_51678e33（OSX.DarthMiner有效签名Fatih Eroglu伪装盗版激活器Adobe Zii.app：LSUIElement隐身+osascript拉载荷）"
category: 高危权限诱导
platform: macOS
family: OSX.DarthMiner
sha256: 51678e33f687bea9f4930599c5483a1b0dba74dc9511a740855a20abe07bcfdb
archive_sha256: f07c4344eb9dbec22c4ae3c571062628dec4afc45e654ca4002ac9feaa1662fd
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\51678e33f687bea9\\Application_Stub"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\DarthMiner.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["signed_automator_app_stub", "developer_id_signed_executable"]
coercion_mechanisms: ["unverified_crack_lure_context"]
evasion_techniques: ["valid_developer_id_signature", "automator_stub_no_behavior_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_DarthMiner_SignedAdobeZii_51678e33（OSX.DarthMiner有效签名Fatih Eroglu伪装盗版激活器Adobe Zii.app：LSUIElement隐身+osascript拉载荷）

> **一句话画像**：持有有效个人苹果证书 **`Developer ID Application: Fatih Eroglu (3977268L2F)`** 的盗版设计工具投毒实样 `DarthMiner / Adobe Zii.app`（`com.apple.automator.Adobe Zii`，`LSUIElement=True`，79.8 KB）：以破解 Adobe 套件为诱饵，后台经 `osascript` 从 `ptpb[.]pw/jj9a` 动态拉取二阶段脚本植入流氓代理/根证书与挖矿模块。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `51678e33f687bea9f4930599c5483a1b0dba74dc9511a740855a20abe07bcfdb` |
| 归档包 SHA-256 | `f07c4344eb9dbec22c4ae3c571062628dec4afc45e654ca4002ac9feaa1662fd` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.DarthMiner` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `DarthMiner/Adobe Zii.app/Contents/MacOS/Application Stub` / `79,856` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `Developer ID Application: Fatih Eroglu (3977268L2F)` (`id=com.apple.automator.Adobe Zii`) |
| Bundle ID / 名称 / 隐身标记 | `com.apple.automator.Adobe Zii` / `Adobe Zii` / `LSUIElement=True` |
| 静态高敏行为命中 | `osascript` |
| 本地解包实体路径 | [Application_Stub](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/51678e33f687bea9/Application_Stub) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\51678e33f687bea9\Application_Stub`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [DarthMiner.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/DarthMiner.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\DarthMiner.zip`) |
| 挂载主事件档案 | [[[事件] OSX DarthMiner伪装热门设计软件破解补丁诱导提权安装流氓根证书与挖矿模块案]] |

## 2. 实际攻击手法与静态逆向实证

- **盗版激活器 + 有效签名 + 剪贴板站拉取载荷**：利用设计师高频搜索的 `Adobe Zii` 诱骗放行，`HSDR` 监控 Automator 进程拉取外网文本管道执行即可一举截断。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_pirated_adobe_zii_trojan, macos_signed_automator_dropper`
  - 诱导/胁迫机制：`pirated_adobe_zii_crack_patcher_lure`
  - 规避与对抗特征：`valid_apple_developer_id_fatih_eroglu, lsuielement_true_com_apple_automator_wrapper, pastebin_ptpb_pw_remote_stage`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 该 79,856 字节 Mach-O 实为 Automator 应用桩程序，bin_beh 仅命中 Apple 证书链/CRL/OCSP 与 plist DTD 等 URL，无恶意行为明文，SG 静态层无判定依据，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 51678e33f687bea9f4930599c5483a1b0dba74dc9511a740855a20abe07bcfdb` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/51678e33f687bea9/Application_Stub)

**实证复核摘要**：本地落盘为 79,856 字节 x86_64 Mach-O（magic cffaedfe…），SHA-256 与主载荷一致；签名链经 Apple CA 逐级验证至 Developer ID Application: Fatih Eroglu (3977268L2F)，属真实第三方开发者签名。但 bin_beh 仅命中 Apple CRL/OCSP 与 plist DTD 等证书链 URL，未出现 osascript、ptpb[.]pw、Pastebin 等 MD 所述恶意行为字符串；Automator 应用的恶意逻辑应位于本二进制之外的 workflow 资源，本次字节取证无法触达。故静态可证边界仅止于「有效签名的 Automator 桩程序」，SG 静态层不成立，须按不透明封装重写证据。

**本地磁盘实测证据锚点**：
- 实际落盘为 79,856 字节 Mach-O（magic cffaedfe07000001），SHA-256 51678e33f687bea9f4930599c5483a1b0dba74dc9511a740855a20abe07bcfdb 与主载荷一致。
- 签名链实测为 Apple Certification Authority → Developer ID Certification Authority → Developer ID Application: Fatih Eroglu (3977268L2F)。
- bin_beh 仅命中 hxxp://crl[.]apple[.]com/root[.]crl、hxxp://ocsp[.]apple[.]com/ocsp-devid01、hxxp://www[.]apple[.]com/appleca 等证书链 URL 及 plist DTD，未见 osascript、ptpb[.]pw 或 Pastebin 字符串。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称静态命中 osascript 并经 ptpb[.]pw/jj9a 拉取二阶段，但 ground_truth 的 bin_beh 中不存在这些字符串，无法复核。
- MD 所列 Bundle ID com.apple.automator.Adobe Zii、LSUIElement=True 及包内路径 Adobe Zii.app 均未出现在 ground_truth 中。
- MD 将 SG 列入 solvable_layers，但该二进制仅含 Apple 证书链 URL、无恶意行为明文，SG 层不成立。
<!-- CLAUDE_AUDIT_END -->
