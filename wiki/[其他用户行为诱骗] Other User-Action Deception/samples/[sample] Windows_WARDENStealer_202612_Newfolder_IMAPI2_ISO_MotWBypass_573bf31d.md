---
title: "Windows 2026-12 WARDENStealer Newfolder.iso（1.95MB Windows IMAPI2 制作光盘镜像绕过 MotW 窃密实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Windows
family: "WARDENStealer"
sha256: 573bf31de338a66d4b7891eecfff642b12beba35e515498c84e56428cbc6e79a
first_seen: "2026-12-02"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\573bf31de338a66d\\573bf31de338a66d4b7891eecfff642b12beba35e515498c84e56428cbc6e79a.iso"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\573bf31de338a66d4b7891eecfff642b12beba35e515498c84e56428cbc6e79a.zip"
attack_surface: ["windows-iso-motw-bypass", "embedded-pe-delivery-chain"]
coercion_mechanisms: ["unverified-newfolder-archive-lure"]
evasion_techniques: ["windows-imapi2-iso-container", "motw-isolation-bypass", "bundled-runtime-dll-dependencies"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-12 WARDENStealer Newfolder.iso（1.95MB Windows IMAPI2 制作光盘镜像绕过 MotW 窃密实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `573bf31de338a66d4b7891eecfff642b12beba35e515498c84e56428cbc6e79a` |
| **原始交付文件名 / 归档** | `Newfolder.iso` |
| **归属家族 / 赛道** | `WARDENStealer` / **密码框诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-12-02`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,998,848` 字节 |
| **本地落盘路径（永久留存）** | [573bf31de338a66d4b7891eecfff642b12beba35e515498c84e56428cbc6e79a.iso](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/573bf31de338a66d/573bf31de338a66d4b7891eecfff642b12beba35e515498c84e56428cbc6e79a.iso) |
| **本地归档路径** | [573bf31de338a66d4b7891eecfff642b12beba35e515498c84e56428cbc6e79a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/573bf31de338a66d4b7891eecfff642b12beba35e515498c84e56428cbc6e79a.zip) |
| **父级事件档案** | [[[事件] Vidar Stealer 330MB膨胀ISO、TikTok盗版视频与Telegram死信箱C2]] |

## 2. 核心发现摘要

2026-12-02 最新捕获的新兴窃密家族 **`WARDENStealer`** 光盘镜像实样 `Newfolder.iso`（1.95 MB）。文件头显示其由 Windows 原生光盘镜像引擎 `IMAPI2 (1.0) ISO9660 FORMATTER` 封装（偏移 `0x8001` 现 `CD001`），内嵌 Windows PE 窃密体（`has_mz=True`），以高频中性共享文件夹名 `Newfolder.iso` 诱骗双击挂载，借虚拟光驱剥离 MotW 隔离属性后窃取浏览器凭据与钱包。

## 3. 逆向与静态结构实证

- 原生 IMAPI2 封装 + 内嵌 PE：头部显式包含 `IMAPI2 (1.0) ISO9660 FORMATTER` 与 `CD001`，内嵌标准 `MZ\x90\x00` 窃密可执行体。
- 中性文件名伪装：`Newfolder.iso` 模拟常见协作共享文件夹压缩包，降低收件人排查意愿。

## 4. 完整诱导与攻击链还原

经网盘/邮件分发 `Newfolder.iso` -> 双击挂载虚拟光驱并绕过 MotW 标记 -> 启动内嵌 `WARDENStealer` PE 收割浏览器密码、会话 Cookie 与加密钱包。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-ISO-MotW-Bypass`, `Windows-Credential-Stealer-Chain`
- **诱导心理机制**：`generic-newfolder-shared-archive-lure`
- **对抗逃逸特征**：`windows-imapi2-iso9660-container`, `motw-isolation-bypass`, `embedded-pe-stealer`
- **分层落地判定**：`SG` 递归解析 `.iso` 镜像内嵌 PE；`HSDR` 对由虚拟光驱直接启动的未签名可执行体在读取 Chrome/Edge `Login Data` 与 `Local State` 时即时阻断；`3B-Agent` 综合定性。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — ISO9660 目录清单、内嵌 PE 文件名与 Microsoft/DigiCert 证书链均在字节层可见，静态层可识别镜像投递与 MotW 绕过结构，故保留 SG；但内嵌 EXE 本体为不透明二进制，家族与窃密行为不可静态证实，静态边界须如实标注。
- **落盘二进制精确校验**：`SHA-256 = 573bf31de338a66d4b7891eecfff642b12beba35e515498c84e56428cbc6e79a` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/573bf31de338a66d/573bf31de338a66d4b7891eecfff642b12beba35e515498c84e56428cbc6e79a.iso)

**实证复核摘要**：本地实测为 1,998,848 字节 ISO9660 镜像，内含 `NEWFOL~1.EXE` 与 `MSI.DLL`、`MSVCP140/VCRUNTIME` 运行时 DLL，证书链为 Microsoft Windows Third Party Component CA 2013、Software Compatibility Publisher 与 DigiCert，和 Windows 原生 IMAPI2 制作镜像的特征一致，内置外链仅为 Microsoft PKI 的 CRL/CRT 地址。镜像容器结构与文件清单可静态核实，但内嵌 EXE 为不透明二进制，原报告所称 WARDENStealer 与凭据窃密行为无任何字节证据。该样本无密码框、登录框或覆盖层 UI，属 ISO 容器投递链，应重归类为静默投递子赛道，并诚实保留对其载荷行为的判断边界。

**本地磁盘实测证据锚点**：
- 实测 ISO 1,998,848 字节，前 8 字节全零，符合 ISO9660 系统区结构；解包清单含 `NEWFOL~1.EXE;1`、`MSI.DLL`、`MSVCP140.DLL`、`VCRUNTIME140*.dll` 及 `api-ms-win-crt-*` 运行时依赖。
- 证书链含 `Microsoft Windows Third Party Component CA 2013`、`Microsoft Windows Software Compatibility Publisher` 与 DigiCert，与 Windows 原生 IMAPI2 生成镜像的内嵌签名特征一致，支持 MD 的镜像制作方式判断。
- 镜像内唯一外链为 `hxxp://www[.]microsoft[.]com/pkiops/...` 等 Microsoft PKI CRL/CRT 地址，属 CA 基础设施，未发现 C2 或窃密回传地址。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 断言样本为 WARDENStealer 并具备凭据窃密链，但 ground_truth 仅给出 ISO 目录清单、内嵌 EXE/DLL 文件名与证书链；内嵌 EXE 属不透明二进制，无任何窃密行为的字节证据，家族与功能断言不可验证。
- 解包清单实际包含 `MSI.DLL`、`MSVCP140/VCRUNTIME140*` 与 `api-ms-win-crt-*` 等并列运行时依赖，MD 仅泛称 embedded-pe-stealer，未交代该 side-by-side 依赖布局及其潜在用途。
<!-- CLAUDE_AUDIT_END -->
