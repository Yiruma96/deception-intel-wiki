---
title: "Windows 2026-09 PureRAT / PureHVNC 隐藏桌面远控 3.11MB WiX v4 MSI 实样（LWXTSWIR.msi）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Windows
family: "PureRAT / PureHVNC"
sha256: 7df05f3aec6abeac060a5874c8ca9d29addef49f6344c81d12feb40bfa7bedff
first_seen: "2026-09-01"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\7df05f3aec6abeac\\7df05f3aec6abeac060a5874c8ca9d29addef49f6344c81d12feb40bfa7bedff.msi"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\7df05f3aec6abeac060a5874c8ca9d29addef49f6344c81d12feb40bfa7bedff.zip"
attack_surface: ["Windows-MSI-Loader", "Windows-HVNC-RemoteControl"]
coercion_mechanisms: ["msi-installer-execution-lure"]
evasion_techniques: ["wix-v4-msi-packing", "customaction-hidden-payload-deploy"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2026-09 PureRAT / PureHVNC 隐藏桌面远控 3.11MB WiX v4 MSI 实样（LWXTSWIR.msi）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `7df05f3aec6abeac060a5874c8ca9d29addef49f6344c81d12feb40bfa7bedff` |
| **原始交付文件名 / 归档** | `LWXTSWIR.msi` |
| **归属家族 / 赛道** | `PureRAT / PureHVNC` / **高危权限诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-09-01`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `3,190,784` 字节 |
| **本地落盘路径（永久留存）** | [7df05f3aec6abeac060a5874c8ca9d29addef49f6344c81d12feb40bfa7bedff.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/7df05f3aec6abeac/7df05f3aec6abeac060a5874c8ca9d29addef49f6344c81d12feb40bfa7bedff.msi) |
| **本地归档路径** | [7df05f3aec6abeac060a5874c8ca9d29addef49f6344c81d12feb40bfa7bedff.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/7df05f3aec6abeac060a5874c8ca9d29addef49f6344c81d12feb40bfa7bedff.zip) |
| **父级事件档案** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 核心发现摘要

2026-09-01 捕获的隐蔽虚拟桌面远控 **`PureHVNC` / `PureRAT`** 3.11 MB WiX Toolset v4.0 MSI 安装器 `LWXTSWIR.msi`（`7df05f3a`）。该商业化远控家族专为在受害者无感知的隐藏 Windows 桌面（Hidden VNC）中直接操作已登录浏览器与银行会话而设计，通过随机化 8 位大写文件名与 WiX v4 `CustomAction` 封装实现落地驻留。

## 3. 逆向与静态结构实证

- 现代 WiX v4 打包架构：二进制检出 `WiX Toolset (4.0.0.0)`、`CustomAction` 与 `CivilianFeature` 占位组件名，体量 3,190 KB 以规避迷你加载器体量规则。
- HVNC 隐蔽接管威胁：`PureHVNC` 通过 `CreateDesktop` 在后台独立桌面操作受害者真实 Chrome/Edge 会话，绕过异地登录风控与 MFA。

## 4. 完整诱导与攻击链还原

经 ClickFix、假更新或钓鱼链接投递 `LWXTSWIR.msi` -> 触发 WiX `CustomAction` 静默释放并注入 `PureHVNC/PureRAT` -> 在隐藏桌面直接复用受害者本地浏览器 Cookie 操作企业后台或网银。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-MSI-CustomAction-Loader`, `Windows-Hidden-VNC-RemoteControl`
- **诱导心理机制**：`msi-installer-execution-lure`
- **对抗逃逸特征**：`wix-v4-3.11mb-msi-packing`, `customaction-hidden-hvnc-deploy`
- **分层落地判定**：`SG` 识别无商业签名的随机名 WiX v4 MSI 含异常 `CustomAction`；`HSDR` 在非系统/非远程协助进程调用 `CreateDesktop` 创建隐藏桌面并启动无头浏览器复制用户 Profile 时毫秒级熔断；`3B-Agent` 综合定性。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — MSI 为不透明 CFB 复合文档（printable_ratio=0.0、interesting_strings 为空），无任何明文行为串或 URL，不能盲标 SG 可解决。
- **落盘二进制精确校验**：`SHA-256 = 7df05f3aec6abeac060a5874c8ca9d29addef49f6344c81d12feb40bfa7bedff` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7df05f3aec6abeac/7df05f3aec6abeac060a5874c8ca9d29addef49f6344c81d12feb40bfa7bedff.msi)

**实证复核摘要**：该 MSI 经实测为不透明复合文档，仅能确认容器类型与体积，内嵌载荷、CustomAction 行为与 HVNC 能力均属 MD 叙述层面。静态边界为 opaque_binary_behavior_only，SG 类证据不可在此样本上成立。

**本地磁盘实测证据锚点**：
- 文件 3,190,784 字节，magic_hex=d0cf11e0a1b11ae1 为 OLE/CFB 复合文档（MSI），字符串计数 1291 但无一条被判定为可读行为串
- ground_truth 中 urls、a11y_and_perm_hits、ui_pwd_hits 均为空，静态可提取的投递/联络信息为零

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth printable_ratio=0.0、interesting_strings 为空，MD 所述 CustomAction 链与 HVNC 部署路径无法由字节实证
- MD 的 solvable_layers 含 SG，但样本属不透明二进制，按静态边界不应标注 SG
- flag PACKED_OR_ZERO_DEX 系 APK 解析器对 MSI 的误挂，对本样本无实际含义
<!-- CLAUDE_AUDIT_END -->
