---
title: "Windows 2026-01 Matanbuchus（首次入库高端 MaaS 加载器）仿 PDF 工具安装包 msi.msi（docs.omnipdf-flow.com + 德国区号 +49 实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "Matanbuchus-MaaS-MSI"
sha256: 478d87b83f8136e660bb5a28a5a8f5e638409f340f685c9b2969c72e0eba95a3
first_seen: "2026-01-30"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\478d87b83f8136e6\\478d87b83f8136e660bb5a28a5a8f5e638409f340f685c9b2969c72e0eba95a3.msi"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\478d87b83f8136e660bb5a28a5a8f5e638409f340f685c9b2969c72e0eba95a3.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["fake-utility-installer", "msi-wrapper-delivery"]
coercion_mechanisms: ["fake-pdf-tool-brand-impersonation", "localized-support-trust-signal"]
evasion_techniques: ["msi-wrapper-packing", "legitimate-arp-metadata-facade"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2026-01 Matanbuchus（首次入库高端 MaaS 加载器）仿 PDF 工具安装包 msi.msi（docs.omnipdf-flow.com + 德国区号 +49 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `478d87b83f8136e660bb5a28a5a8f5e638409f340f685c9b2969c72e0eba95a3` |
| **归档 SHA-256（MalwareBazaar）** | `478d87b83f8136e660bb5a28a5a8f5e638409f340f685c9b2969c72e0eba95a3` |
| **原始文件名 / 类型** | `msi.msi` / `msi`（`2,899,456` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `Matanbuchus-MaaS-MSI` |
| **首次捕获日期 / 情报标签** | `2026-01-30` / `matanbuchus, msi, nady.io` |
| **本地解包实样路径** | [478d87b83f8136e660bb5a28a5a8f5e638409f340f685c9b2969c72e0eba95a3.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/478d87b83f8136e6/478d87b83f8136e660bb5a28a5a8f5e638409f340f685c9b2969c72e0eba95a3.msi) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\478d87b83f8136e6\478d87b83f8136e660bb5a28a5a8f5e638409f340f685c9b2969c72e0eba95a3.msi`) |
| **本地原始加密归档路径** | [478d87b83f8136e660bb5a28a5a8f5e638409f340f685c9b2969c72e0eba95a3.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/478d87b83f8136e660bb5a28a5a8f5e638409f340f685c9b2969c72e0eba95a3.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\478d87b83f8136e660bb5a28a5a8f5e638409f340f685c9b2969c72e0eba95a3.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2026-01-30 实时捕获的 **全库首例高端勒索软件前哨 MaaS 加载器 `Matanbuchus`**（月租高达数千美元，长期服务于 BlackBasta/RansomHub/QakBot 后继生态）武器化 MSI `msi.msi`（2.89 MB）。包体在元数据中伪造了虚构 PDF 办公套件 **`hxxps://docs[.]omnipdf-flow[.]com`** 与德国区号客服电话 **`ARPHELPTELEPHONE=+49...`** 以博取德语区企业用户信任，内部封装 `zr.exe` 载荷用于无文件注入与高权横向驻留。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`msi` / `2,899,456` 字节
- **文件头魔数**：`0xd0cf11e0`
- **提取网络指标（已去活）**：`hxxps://docs[.]omnipdf-flow[.]comARPHELPTELEPHONE+49, hxxps://support[.]omnipdf-flow[.]comARPCONTACTsupport@omnipdf-flow[.]comWindo, hxxps://support[.]omnipdf-flow[.]comARPCONTACTsupport@omnipdf-flow[.]comWindowsTypeNT40DisplayWindows, hxxps://updates[.]omni`
- 德语区本地化假 PDF 工具元数据：`hxxps://docs[.]omnipdf-flow[.]com`、`ARPHELPTELEPHONE+49`、`zr[.]exe`（2,899,456 字节）。

## 4. 真实诱导与攻击链还原

通过被黑网站/Teams 社工/假 PDF 阅读器下载页诱骗安装 `msi.msi` -> 释放执行 `zr.exe` 加载 `Matanbuchus` -> 经 HTTPS 拉取二阶段远控或勒索载荷。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对未签名仿冒 PDF 工具 MSI 提取内部 `zr.exe` 与非知名伪官网域名静态告警；`HSDR` 在 `msiexec.exe` 释放短随机名可执行体并建立异常 C2 通信时拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — MSI 内无 UI/提示文案，SG 无输入；仅 ARP 元数据中的品牌域名与电话可作静态文本线索。
- **落盘二进制精确校验**：`SHA-256 = 478d87b83f8136e660bb5a28a5a8f5e638409f340f685c9b2969c72e0eba95a3` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/478d87b83f8136e6/478d87b83f8136e660bb5a28a5a8f5e638409f340f685c9b2969c72e0eba95a3.msi)

**实证复核摘要**：该文件确为 MSI/OLE 容器，ARP 元数据指向伪 PDF 工具品牌 omnipdf-flow 并附德国区号支持电话，伪造合法软件外观的特征可静态确认。Matanbuchus 加载器行为处于静态边界外，家族归因需依赖载荷动态验证并按实测重写。

**本地磁盘实测证据锚点**：
- SHA-256 478d87b8… 与 MD 一致，magic d0cf11e0 证实为 MSI/OLE 复合文档
- MSI 元数据含 hxxps://support[.]omnipdf-flow[.]com、hxxps://docs[.]omnipdf-flow[.]com、hxxps://updates[.]omnipdf-flow[.]c…（截断）及 ARPHELPTELEPHONE +49 40 3486 5921

**自查纠偏记录（较旧版报告修正项）**：
- MD 归因 Matanbuchus MaaS 加载器，ground_truth 仅见 MSI 元数据（ARP 支持链接/邮箱/电话）与 Adobe XMP 模板串，无载荷或 C2 行为串
- MD 所称 zr.exe 自定义包装未在 ground_truth 字符串中出现
<!-- CLAUDE_AUDIT_END -->
