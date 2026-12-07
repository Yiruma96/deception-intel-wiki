---
title: "Windows 2026-12 FunStealer（首次入库家族）假声卡驱动 Set-up.msi（冒充 Behringer USB Audio + 三重防卸载锁定实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "FunStealer-FakeDriver-MSI"
sha256: 6ebbbb7b51841b50df561dc961dd91f05c4d0c5b5f1e1fbf48e58df026debc4f
first_seen: "2026-12-04"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6ebbbb7b51841b50\\6ebbbb7b51841b50df561dc961dd91f05c4d0c5b5f1e1fbf48e58df026debc4f.msi"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\6ebbbb7b51841b50df561dc961dd91f05c4d0c5b5f1e1fbf48e58df026debc4f.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-MSI-FakeDriver-Installer", "In-Memory-Execution-VirtualAlloc"]
coercion_mechanisms: ["fake-behringer-usb-audio-driver-lure"]
evasion_techniques: ["arpsystemcomponent-arpnoremove-arpnomodify-triple-lock", "unsigned-brand-impersonation", "virtualalloc-direct-memory-execution"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-12 FunStealer（首次入库家族）假声卡驱动 Set-up.msi（冒充 Behringer USB Audio + 三重防卸载锁定实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `6ebbbb7b51841b50df561dc961dd91f05c4d0c5b5f1e1fbf48e58df026debc4f` |
| **归档 SHA-256（MalwareBazaar）** | `6ebbbb7b51841b50df561dc961dd91f05c4d0c5b5f1e1fbf48e58df026debc4f` |
| **原始文件名 / 类型** | `Set-up.msi` / `msi`（`5,443,584` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `FunStealer-FakeDriver-MSI` |
| **首次捕获日期 / 情报标签** | `2026-12-04` / `FunStealer, msi, stealer` |
| **本地解包实样路径** | [6ebbbb7b51841b50df561dc961dd91f05c4d0c5b5f1e1fbf48e58df026debc4f.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/6ebbbb7b51841b50/6ebbbb7b51841b50df561dc961dd91f05c4d0c5b5f1e1fbf48e58df026debc4f.msi) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6ebbbb7b51841b50\6ebbbb7b51841b50df561dc961dd91f05c4d0c5b5f1e1fbf48e58df026debc4f.msi`) |
| **本地原始加密归档路径** | [6ebbbb7b51841b50df561dc961dd91f05c4d0c5b5f1e1fbf48e58df026debc4f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/6ebbbb7b51841b50df561dc961dd91f05c4d0c5b5f1e1fbf48e58df026debc4f.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6ebbbb7b51841b50df561dc961dd91f05c4d0c5b5f1e1fbf48e58df026debc4f.zip`) |
| **挂载父页面** | [[[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案]] |

## 2. 实样深度逆向摘要

2026-12-04 实时捕获的 **全库首例 `FunStealer`** 5.44 MB 假硬件驱动安装包 **`Set-up.msi`**（`6ebbbb7b`）。样本精准冒充音频制作圈知名品牌德国百灵达的 **`ProductName=USB Audio Driver`**（**`Manufacturer=Behringer International GmbH`**，版本 `1.2.0`），同时在 MSI 属性表中叠加开启 **`ARPSYSTEMCOMPONENT` + `ARPNOREMOVE` + `ARPNOMODIFY` 三重控制面板隐藏与防卸载锁**，令中招用户无法在“应用和功能”中发现或卸载，后台静默窃取浏览器与加密凭据。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`msi` / `5,443,584` 字节
- 硬件驱动冒充 + 三重防卸载锁铁证：`ProductName = USB Audio Driver`、`Manufacturer = Behringer International GmbH`、同时设置 `ARPSYSTEMCOMPONENT` + `ARPNOREMOVE` + `ARPNOMODIFY`。

## 4. 真实诱导与攻击链还原

经 SEO 投毒的假声卡驱动下载站诱骗音乐/直播用户下载 `Set-up.msi` -> 安装后借三重 ARP 属性隐匿自身 -> 后台运行 `FunStealer` 盗取浏览器 Cookie、社交账号与钱包凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对无 Behringer 官方代码签名却声明 `Behringer International GmbH` 且叠加 `ARPSYSTEMCOMPONENT`+`ARPNOREMOVE` 的 MSI 静态定黑；`HSDR` 拦截假驱动安装程序读取浏览器凭据库。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — MSI 为可解析 CFB 容器，伪造品牌元数据、三重 ARP 防卸载属性与 VirtualAlloc/DLL 导入均可静态提取，非加密不透明二进制；但内部流未全量枚举，SG 可用而验证深度受限。
- **落盘二进制精确校验**：`SHA-256 = 6ebbbb7b51841b50df561dc961dd91f05c4d0c5b5f1e1fbf48e58df026debc4f` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6ebbbb7b51841b50/6ebbbb7b51841b50df561dc961dd91f05c4d0c5b5f1e1fbf48e58df026debc4f.msi)

**实证复核摘要**：该 5.4 MB 无签名 MSI 将产品元数据伪装为『Behringer International GmbH』的『USB Audio Driver』，并设置 ARPSYSTEMCOMPONENT/ARPNOREMOVE/ARPNOMODIFY 三重防卸载属性，字符串中的 VirtualAlloc 提示自定义动作具备内存执行能力。但 ground_truth 仅为元数据与字符串级取证，内部流、自定义动作与外联地址均未枚举，浏览器凭据窃取行为与 FunStealer 家族归属无法在字节层坐实。样本无任何假密码弹窗 UI，应诚实改判为静默窃密投递器子赛道，并保留行为边界说明。

**本地磁盘实测证据锚点**：
- OLE/CFB 复合文档（magic d0cf11e0a1b11ae1），体积 5,443,584 B，bin_certs 为空，即无数字签名。
- 产品元数据含 ProductName『USB Audio Driver』与 Manufacturer『Behringer International GmbH』，并同时出现 ARPSYSTEMCOMPONENT、ARPNOREMOVE、ARPNOMODIFY 防卸载/防修改属性。
- 字符串含 VirtualAlloc 及 KERNEL32/USER32/GDI32/ADVAPI32/ole32/SHLWAPI/VERSION 导入，提示自定义动作具备内存执行能力。

**自查纠偏记录（较旧版报告修正项）**：
- MD 的『544mb-driver-size-camouflage』与实测 5,443,584 B（约 5.4 MB）相差两个数量级，疑为笔误，体积伪装应为 5 MB 级而非 544 MB。
- 『Windows-Browser-Credential-Theft』行为与 FunStealer 家族在 ground_truth 中无对应字节：未提供流表全量、自定义动作清单、外联 URL 或浏览器凭据路径，无法验证。
- bin_certs 为空（无数字签名），MD 节选未显式标注签名状态，属取证披露缺失。
<!-- CLAUDE_AUDIT_END -->
