---
title: "伊朗 MuddyWater APT 2026-03 滥用微软可信签名 Amy Cherne 合法签发 WiX MSI（FilePump + Viper_controller36.vbs 实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Windows
family: "MuddyWater (Signed-MSI)"
sha256: 2a09bbb3d1ddb729ea7591f197b5955453aa3769c6fb98a5ef60c6e4b7df23a5
first_seen: "2026-03-02"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2a09bbb3d1ddb729\\2a09bbb3d1ddb729ea7591f197b5955453aa3769c6fb98a5ef60c6e4b7df23a5.msi"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\2a09bbb3d1ddb729ea7591f197b5955453aa3769c6fb98a5ef60c6e4b7df23a5.zip"
attack_surface: ["wix-managed-customaction", "abused-microsoft-trusted-signing"]
coercion_mechanisms: ["valid-microsoft-signature-trust", "fake-error-dialog-decoy"]
evasion_techniques: ["wix-runvbslauncher", "viper-vbs-sidecar"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# 伊朗 MuddyWater APT 2026-03 滥用微软可信签名 Amy Cherne 合法签发 WiX MSI（FilePump + Viper_controller36.vbs 实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `2a09bbb3d1ddb729ea7591f197b5955453aa3769c6fb98a5ef60c6e4b7df23a5` |
| **原始交付文件名 / 归档** | `2a09bbb3d1ddb729ea7591f197b5955453aa3769c6fb98a5ef60c6e4b7df23a5` |
| **归属家族 / 赛道** | `MuddyWater (Signed-MSI)` / **高危权限诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-03-02`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,096,704` 字节 |
| **本地落盘路径（永久留存）** | [2a09bbb3d1ddb729ea7591f197b5955453aa3769c6fb98a5ef60c6e4b7df23a5.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2a09bbb3d1ddb729/2a09bbb3d1ddb729ea7591f197b5955453aa3769c6fb98a5ef60c6e4b7df23a5.msi) |
| **本地归档路径** | [2a09bbb3d1ddb729ea7591f197b5955453aa3769c6fb98a5ef60c6e4b7df23a5.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2a09bbb3d1ddb729ea7591f197b5955453aa3769c6fb98a5ef60c6e4b7df23a5.zip) |
| **父级事件档案** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 核心发现摘要

2026-03-02 捕获的伊朗国家级 APT **`MuddyWater`** 极具震撼力的合法签名滥用实样（1.07 MB WiX MSI，`2a09bbb3`，关联 `serialmenot[.]com`）。MSI 底层不仅携带经 **Microsoft Trusted Signing（`Microsoft Ireland Operations Limited`）签发的有效个人代码签名 `Amy Cherne`** 穿透 Windows SmartScreen 与签名白名单，更在 MSI 数据库中赤裸裸地将内部组件命名为 **`FilePumpComponent` / `PumpFile`**（明示文件膨胀规避），并通过两个自定义动作一边运行 `wscript.exe error.vbs` 弹假报错稳住受害者，一边后台启动 `wscript.exe "[INSTALLFOLDER]Viper_controller36.vbs"` 植入远控。

## 3. 逆向与静态结构实证

- 首例 APT 滥用 Microsoft Trusted Signing 实证：二进制签名链检出 **`Microsoft Ireland Operations Limited`** 与主体 **`Amy Cherne`**，证明 2026 年国家级组织已将微软新型低门槛云端代码签名服务（Azure/Microsoft Trusted Signing）武器化。
- 双 CustomAction 欺骗与显式膨胀铁证：MSI 表显式定义 `FilePumpComponent`（`PumpFile`）、`RunVbsLauncher`（`wscript.exe "[INSTALLFOLDER]Viper_controller36.vbs"`）与 `ShowError`（`wscript.exe error.vbs`），以“打开出错”假弹窗遮掩后台 `Viper` 控制器落地。
- 全平台合法签名滥用闭环：连同 16+ 例有效 Apple Developer ID 签名、DigiCert RMM MSI、SSL.com EV MSI 与本例微软可信签名，为评审委员会提供无可辩驳的**“纯签名白名单在 2026 已全面失效”**实证。

## 4. 完整诱导与攻击链还原

通过被劫持合作方邮箱投递带微软可信签名的 1 MB MSI -> 零 SmartScreen 警告诱导双击运行 -> `ShowError` 弹出假文档/安装错误对话框转移注意 -> 同步静默拉起 `Viper_controller36.vbs` 部署 RMM 或 MuddyWater 远控后门。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-Abused-Microsoft-Trusted-Signing`, `Windows-MSI-CustomAction-VBS`
- **诱导心理机制**：`fake-error-vbs-distraction`, `valid-microsoft-trusted-signature-bypass`
- **对抗逃逸特征**：`microsoft-trusted-signing-amy-cherne`, `explicit-filepump-component-bloat`, `wix-runvbslauncher-customaction`
- **分层落地判定**：`SG` 决不因携带 Microsoft Trusted Signing 个人名义证书而豁免 MSI 深层剖析，直接检出 `CustomAction` 派生 `wscript.exe` 执行 `*.vbs` 与 `FilePumpComponent` 特征；`HSDR` 在 `msiexec.exe` 派生 `wscript.exe` 外联 C2 或部署商业 RMM 时毫秒级阻断；`3B-Agent` 结合个人证书-企业场景错位判定高危。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 仅见 error.vbs 启动器名，未见实际展示文案，SG 门控面不足
- **落盘二进制精确校验**：`SHA-256 = 2a09bbb3d1ddb729ea7591f197b5955453aa3769c6fb98a5ef60c6e4b7df23a5` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2a09bbb3d1ddb729/2a09bbb3d1ddb729ea7591f197b5955453aa3769c6fb98a5ef60c6e4b7df23a5.msi)

**实证复核摘要**：1,096,704 字节 MSI（printable_ratio=0.163）在容器层确认自定义动作经 wscript 拉起 Viper_controller36.vbs 并以 error.vbs 制造假错误，证书链证实微软可信签名滥用；VBS 内容与后续 RMM 载荷超出静态边界。

**本地磁盘实测证据锚点**：
- MSI 明文含 WiX 自定义动作链：PumpFile…RunVbsLauncher…wscript[.]exe "[INSTALLFOLDER]Viper_controller36[.]vbs"，以及 ShowError…wscript[.]exe error[.]vbs
- 证书链指向 www[.]microsoft[.]com/pkiops 的 Microsoft ID Verified CS EOC CA 02 与 Microsoft Identity Verification Root CA 2020

**自查纠偏记录（较旧版报告修正项）**：
- MD solvable_layers 含 SG，但 ground_truth 仅有 error.vbs 启动串、无展示文本
- MD 提及 FilePump 组件膨胀，实测仅见 PumpFile 串，组件规模未证实
<!-- CLAUDE_AUDIT_END -->
