---
title: "[sample] WinZIP_MetaStealer_InstallZip_DGAXyz_9ae74fca（MetaStealer通用安装压缩包install.zip实样：2.56MB关联随机.xyz域csyeywqwyikqaiim[.]xyz投递凭据窃密器）"
category: 密码框诱导
platform: Windows
family: MetaStealer
sha256: 9ae74fca4c5bfebfa72f2d13dc0a3e0919769f36fedd3242ecd754d2b2d4da16
archive_sha256: 1acd0fbc7496376bd8c51c73f5e031888dd465a3adb9e7fca45211af476f9fa5
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9ae74fca4c5bfebf\\9ae74fca4c5bfebfa72f2d13dc0a3e0919769f36fedd3242ecd754d2b2d4da16.zip"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\9ae74fca4c5bfebfa72f2d13dc0a3e0919769f36fedd3242ecd754d2b2d4da16.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["trojanized_chrome_msi_installer", "preinstall_shell_command_injection"]
coercion_mechanisms: ["fake_software_installer_lure"]
evasion_techniques: ["wix_burn_bundle_wrapping", "msi_ole_container_concealment"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] WinZIP_MetaStealer_InstallZip_DGAXyz_9ae74fca（MetaStealer通用安装压缩包install.zip实样：2.56MB关联随机.xyz域csyeywqwyikqaiim[.]xyz投递凭据窃密器）

> **一句话画像**：`MetaStealer` 经典批量分发归档实样 **`install.zip`**（2.56 MB，关联高熵随机域名 `csyeywqwyikqaiim[.]xyz` 与基础设施 `45[.]95[.]203[.]6` / `95[.]214[.]11[.]198`）：以通用安装文件名配合搜索广告与钓鱼邮件投递，面向 Windows 终端收割浏览器保存密码、Cookie 与加密钱包扩展。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `9ae74fca4c5bfebfa72f2d13dc0a3e0919769f36fedd3242ecd754d2b2d4da16` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Windows/Archive` / `MetaStealer` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `install.zip` / `2023-07-05` / `2,560,365` 字节 |
| 形态 / 签名链 / CodeSign ID | `Script/Archive` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `45-95-203-6, 95-214-11-198, csyeywqwyikqaiim-xyz, MetaStealer, zip` |
| 本地解包实体路径 | [9ae74fca4c5bfebfa72f2d13dc0a3e0919769f36fedd3242ecd754d2b2d4da16.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9ae74fca4c5bfebf/9ae74fca4c5bfebfa72f2d13dc0a3e0919769f36fedd3242ecd754d2b2d4da16.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9ae74fca4c5bfebf\9ae74fca4c5bfebfa72f2d13dc0a3e0919769f36fedd3242ecd754d2b2d4da16.zip`) |
| 本地加密归档包（密码 `infected`） | [9ae74fca4c5bfebfa72f2d13dc0a3e0919769f36fedd3242ecd754d2b2d4da16.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/9ae74fca4c5bfebfa72f2d13dc0a3e0919769f36fedd3242ecd754d2b2d4da16.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\9ae74fca4c5bfebfa72f2d13dc0a3e0919769f36fedd3242ecd754d2b2d4da16.zip`) |
| 挂载主事件档案 | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实际攻击手法与静态逆向实证

- **高熵随机 `.xyz` 廉价域基础设施实证**：与 Wave 33 `sslip[.]io`、Wave 30 `trycloudflare[.]com` 共同对比黑产三类低成本外传通道。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`archive_stealer_delivery, dga_xyz_c2_exfiltration`
  - 诱导/胁迫机制：`generic_install_zip_software_download_lure`
  - 规避与对抗特征：`2_56mb_compressed_stealer_archive, high_entropy_dga_xyz_c2_domain`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：识别下载自高熵 `.xyz` 新域名的未签名 `install.zip` 内嵌窃密体。
  - **HSDR（高敏行为识别）**：实时阻断解压运行体批量访问浏览器数据库并向 `45[.]95[.]203[.]6` / `.xyz` 外传。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — MSI 为 OLE 复合文档，明文可检出 WiX Burn 引导属性、cmd[.]exe 预安装命令与 Chrome 伪装产品串，静态 SG 可覆盖；但内嵌 wrapped 载荷未解出，深度止于容器与行为边界。
- **落盘二进制精确校验**：`SHA-256 = 9ae74fca4c5bfebfa72f2d13dc0a3e0919769f36fedd3242ecd754d2b2d4da16` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9ae74fca4c5bfebf/9ae74fca4c5bfebfa72f2d13dc0a3e0919769f36fedd3242ecd754d2b2d4da16.zip)

**实证复核摘要**：本地字节仅证实该样本为 2,560,365 字节 ZIP，唯一成员为 3.17 MB 的 data[.]msi（OLE 复合文档）。MSI 明文含 WiX Burn 引导属性、cmd[.]exe 预安装参数与 Google Chrome 114 产品串，提示被篡改或包裹的安装器投递链，但内嵌 wrapped 载荷未解出，窃密行为无法静态确证。MD 所载 MetaStealer 家族、DGA 域名 csyeywqwyikqaiim[.]xyz 与 C2 IP 在本地字节中均不存在，属不可验证的外溢 IOC。该样本无假密码框或登录框 UI，应按静默信息窃取器投递子类改判，静态结论止于容器与行为边界。

**本地磁盘实测证据锚点**：
- 本地实样为 2,560,365 字节 ZIP（magic 504b0304），仅含单一成员 data[.]msi（3,178,496 字节，magic d0cf11e0，OLE 复合文档），未见脚本或可执行明文。
- data[.]msi 字符串表中并存 WiX Burn 引导属性 BZ[.]RUN_BEFORE_INSTALL_PARAMETERS 与 C:\Windows\System32\cmd[.]exe 及 nt[.]pdf & exit 片段，另有 Google Chrome 114[.]0[.]5735[.]198 产品串与 VirtualAlloc、CreateProcessW 原生 API 名。
- data[.]msi 中唯一提取到的 URL 为 hxxps://dlr[.]sd[.]gov/realestate/forms/purchase_agreeme（合法政府站点 PDF 路径片段），全量字节中未检出任何 .xyz 域名或 45[.]95[.]203[.]6 / 95[.]214[.]11[.]198 等 C2 IP。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题与画像称关联 DGA 随机域名 csyeywqwyikqaiim[.]xyz 及基础设施 45[.]95[.]203[.]6 / 95[.]214[.]11[.]198，但 ground_truth 的 data[.]msi 字符串中均不存在，唯一 URL 为合法政府站点 dlr[.]sd[.]gov 的 PDF 路径片段，属无法本地验证的外溢 IOC。
- MD 同时给出 sha256=9ae74fca… 与 archive_sha256=1acd0fbc…，而本地实测 ZIP 的 SHA-256 即 9ae74fca…，archive_sha256 字段无实测支撑且与实样自相矛盾。
- MD 平台写 Windows/Archive，但 source_pool 标注 MalwareBazaar_MacLocal（macOS 样本池），自动化标记亦为 E8-PLATFORM-NONSTANDARD；macOS 家族名 MetaStealer 与本地实测 Windows Chrome MSI 之间存在平台张力，无法自洽。
- MD 将形态写为 'Script/Archive'，但本地解包结果仅含 MSI 容器，未解出任何脚本；内嵌 wrapped 载荷（疑似窃密器）未被提取，所谓浏览器凭据窃取行为不可静态验证。
<!-- CLAUDE_AUDIT_END -->
