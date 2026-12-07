---
title: "Windows 2026-03 Latrodectus / Kongtuke 伪装 Updater Wizard 有效商业签名 WiX MSI（BELLAP LIMITED / SSL.com 实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Windows
family: "Latrodectus (IcedID / Kongtuke)"
sha256: 17014299f399f71d1d6bed136b8c624a366b222166e692522d14e2bba70bb79f
first_seen: "2026-03-13"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\17014299f399f71d\\17014299f399f71d1d6bed136b8c624a366b222166e692522d14e2bba70bb79f.msi"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\17014299f399f71d1d6bed136b8c624a366b222166e692522d14e2bba70bb79f.zip"
attack_surface: ["code-signed-msi", "commercial-cert-trust-abuse"]
coercion_mechanisms: ["valid-sslcom-signer-trust"]
evasion_techniques: ["sslcom-rsa4096-signing", "zero-printable-payload"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2026-03 Latrodectus / Kongtuke 伪装 Updater Wizard 有效商业签名 WiX MSI（BELLAP LIMITED / SSL.com 实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `17014299f399f71d1d6bed136b8c624a366b222166e692522d14e2bba70bb79f` |
| **原始交付文件名 / 归档** | `info_IR-99661418.msi` |
| **归属家族 / 赛道** | `Latrodectus (IcedID / Kongtuke)` / **高危权限诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-03-13`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,130,496` 字节 |
| **本地落盘路径（永久留存）** | [17014299f399f71d1d6bed136b8c624a366b222166e692522d14e2bba70bb79f.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/17014299f399f71d/17014299f399f71d1d6bed136b8c624a366b222166e692522d14e2bba70bb79f.msi) |
| **本地归档路径** | [17014299f399f71d1d6bed136b8c624a366b222166e692522d14e2bba70bb79f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/17014299f399f71d1d6bed136b8c624a366b222166e692522d14e2bba70bb79f.zip) |
| **父级事件档案** | [[[事件] Latrodectus加载器借版权投诉云链接投递初始访问木马]] |

## 2. 核心发现摘要

2026-03-13 捕获的 **`Latrodectus`（IcedID 继任者 / Kongtuke）** 商业代码签名 WiX MSI 实样 `info_IR-99661418.msi`（1.10 MB）。该样本持有由 **SSL.com RSA-4096 CA** 签发给英国空壳公司 **`BELLAP LIMITED`** 的真实商业代码签名（`cert.ssl.com` / `ocsp-certum.com`），产品名伪装为通用 `Updater Wizard`（`REBOOT=ReallySuppress`、`Manufacturer=User`），借 WiX 托管进程外动作 `zzzzInvokeManagedCustomActionOutOfProcW` 释放并加载 `Latrodectus` 初始访问后门。

## 3. 逆向与静态结构实证

- 空壳公司商业签名实证：签名主体为 **`BELLAP LIMITED`**（经 `SSLcom-SubCA-CodeSigning-RSA-4096-R1` 签发），而 MSI 元数据却敷衍填作 `Manufacturer = User`、`ProductName = Updater Wizard`、`Updater20Wizard.cab`，暴露典型空壳买证特征。
- 托管进程外自定义动作：通过 `zzzzInvokeManagedCustomActionOutOfProcW` + `CustomAction.config` 在独立宿主进程中执行恶意载荷，绕过对 `msiexec.exe` 直接派生 `cmd`/`powershell` 的简单父子进程规则。

## 4. 完整诱导与攻击链还原

经版权投诉链接、被黑站点 Kongtuke 注入或 ClickFix 投递带有效商业签名的 `info_IR-99661418.msi` -> 零未知发布者告警诱骗运行 -> 托管进程外 `CustomAction` 静默释放并启动 `Latrodectus` 驻留后门，为后续勒索软件打开企业内网通道。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Windows-Abused-CodeSigning-Cert`, `Windows-MSI-ManagedCustomAction`
- **诱导心理机制**：`fake-updater-wizard-lure`, `valid-commercial-cert-trust-abuse`
- **对抗逃逸特征**：`sslcom-rsa4096-commercial-signing-bellap`, `out-of-proc-managed-customaction`, `reboot-reallysuppress-silent-install`
- **分层落地判定**：`SG` 针对 `SSL.com` 新注册空壳主体 + `Manufacturer=User` 占位属性 + `Updater Wizard` 泛化名 + `InvokeManagedCustomActionOutOfProc` 组合直接高危预警；`HSDR` 监控托管 CustomAction 进程释放 DLL 并建立计划任务/注入 `rundll32`；`page-tagger` 与 `3B-Agent` 联动源站拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — printable_ratio=0.0 且无任何 UI 文本或诱导文案，SG 缺少可门控对象
- **落盘二进制精确校验**：`SHA-256 = 17014299f399f71d1d6bed136b8c624a366b222166e692522d14e2bba70bb79f` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/17014299f399f71d/17014299f399f71d1d6bed136b8c624a366b222166e692522d14e2bba70bb79f.msi)

**实证复核摘要**：样本为 SSL.com 商业签名的 OLE/MSI 容器，字节层仅证实证书链与封装结构，printable_ratio=0.0 构成不透明二进制边界；Latrodectus 载荷与伪造升级向导叙事在 ground_truth 内无法证实，相关可解层需下调。

**本地磁盘实测证据锚点**：
- OLE/MSI 容器 1,130,496 字节、printable_ratio=0.0，2,402 条二进制串仅见 SSL.com/Certum 证书链 URL（如 hxxp://crls[.]ssl[.]com/ssl[.]com-rsa-RootCA[.]crl），无行为明文
- sha256_actual=17014299f399f71d1d6bed136b8c624a366b222166e692522d14e2bba70bb79f 与 MD 记录一致

**自查纠偏记录（较旧版报告修正项）**：
- MD 将 SG 列入 solvable_layers，与 printable_ratio=0.0 的静态边界冲突
- MD 声称的 Updater Wizard 诱导与 ManagedCustomAction 在 ground_truth 中无对应明文串
<!-- CLAUDE_AUDIT_END -->
