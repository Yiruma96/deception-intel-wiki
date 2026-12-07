---
title: "Windows 2026-12 RemcosRAT 联邦快递运单 1.38 MB .cmd（彝/藏/阿文多语变量混淆 + 尾部伪造 -----END X509 CRL----- 实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "RemcosRAT-FakeCRL-CMD"
sha256: 9c358f6e5a75523d5f87392341cc7384f961155ee0fac46edbcb96fdeccba858
first_seen: "2026-12-03"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9c358f6e5a75523d\\9c358f6e5a75523d5f87392341cc7384f961155ee0fac46edbcb96fdeccba858.cmd"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\9c358f6e5a75523d5f87392341cc7384f961155ee0fac46edbcb96fdeccba858.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["windows-cmd-crypter", "rat-delivery-chain"]
coercion_mechanisms: ["fedex-airwaybill-lure"]
evasion_techniques: ["utf8-bom-header-trick", "forged-x509-crl-footer"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-12 RemcosRAT 联邦快递运单 1.38 MB .cmd（彝/藏/阿文多语变量混淆 + 尾部伪造 -----END X509 CRL----- 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `9c358f6e5a75523d5f87392341cc7384f961155ee0fac46edbcb96fdeccba858` |
| **归档 SHA-256（MalwareBazaar）** | `9c358f6e5a75523d5f87392341cc7384f961155ee0fac46edbcb96fdeccba858` |
| **原始文件名 / 类型** | `FedEx-AWB-62110211.cmd` / `cmd`（`1,379,157` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `RemcosRAT-FakeCRL-CMD` |
| **首次捕获日期 / 情报标签** | `2026-12-03` / `cmd, RemcosRAT` |
| **本地解包实样路径** | [9c358f6e5a75523d5f87392341cc7384f961155ee0fac46edbcb96fdeccba858.cmd](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/9c358f6e5a75523d/9c358f6e5a75523d5f87392341cc7384f961155ee0fac46edbcb96fdeccba858.cmd) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9c358f6e5a75523d\9c358f6e5a75523d5f87392341cc7384f961155ee0fac46edbcb96fdeccba858.cmd`) |
| **本地原始加密归档路径** | [9c358f6e5a75523d5f87392341cc7384f961155ee0fac46edbcb96fdeccba858.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/9c358f6e5a75523d5f87392341cc7384f961155ee0fac46edbcb96fdeccba858.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9c358f6e5a75523d5f87392341cc7384f961155ee0fac46edbcb96fdeccba858.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2026-12-03 实时捕获的 1.38 MB 联邦快递航空运单诱饵 **`FedEx-AWB-62110211.cmd`**（`RemcosRAT`，同日另见孪生 `rscan.cmd`）。样本将三重前沿批处理对抗手法合而为一：（1）文件头插入 `FF FE` 伪 BOM 欺骗文本编码解析；（2）利用**彝文+藏文+阿拉伯文多文字体系混合命名环境变量 `set "ꔇཧة=..."`**，并用海量天文/星座/韩文/藏文未定义变量（`%Ψ♑Ꭼ...%` 在 `cmd.exe` 中自动展开为空串）割裂真实指令；（3）尾部更伪造标准 PEM 证书吊销列表尾注 **`-----END X509 CRL-----`** 以迷惑二进制/文本分类器！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`cmd` / `1,379,157` 字节
- **文件头魔数**：`0xc3bfc3be`
- 多文字变量 + 未定义 Unicode 宏消解 + 伪 X.509 CRL 尾注：`ÿþ&@cls&@set "ꔇཧة=I716RvOH..."` + 尾部 `AAA...== -----END X509 CRL-----`（1,379,157 字节）。

## 4. 真实诱导与攻击链还原

以联邦快递运单通知 `FedEx-AWB-62110211.cmd` 诱导双击 -> `cmd.exe` 自动丢弃海量未定义多文字变量拼出真实解码器 -> 内存解密启动 `RemcosRAT` 全面控制终端。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `.cmd`/`.bat` 出现非 ASCII 多文字体系变量名 + 超长 `%<生僻Unicode>%` 空宏膨胀 + 伪 `END X509 CRL` 直接 100% 静态判黑；`HSDR` 阻断 `cmd.exe` 派生 PowerShell 或注入远控。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：实测可打印率仅 0.12 且无明文行为串，正文为不透明高熵载荷，按静态边界铁律不得盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = 9c358f6e5a75523d5f87392341cc7384f961155ee0fac46edbcb96fdeccba858` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9c358f6e5a75523d/9c358f6e5a75523d5f87392341cc7384f961155ee0fac46edbcb96fdeccba858.cmd)

**实证复核摘要**：经实测，该 1.38 MB Windows .cmd 样本整体为高熵不透明载荷：哈希与 MD 吻合，文件头部采用 UTF-8 编码的 BOM 来伪装 BOM，并对批处理头做了混淆，但约 88% 的内容不可打印，家族归因（RemcosRAT / FedEx 运单诱饵）依赖 MD 与来源池，而非字节级验证。按照静态边界，不宜将其标注为 SG，且样本没有任何权限诱导界面或提权机制，建议将其改判至投递器/加载器子轨道。

**本地磁盘实测证据锚点**：
- 实测 SHA-256 与 MD 记载一致；magic_hex 为 UTF-8 编码的 `ÿþ`（c3 bf c3 be）伪装 UTF-16LE BOM，其后的字节依次为 `&@cl`、`&@dset` 等批处理片段，与 MD 所称的 UTF-8 BOM 混淆 CMD 头相符。
- 可打印率 0.12、binary_string_count=20603，抽样字符串均为高熵 base64 载荷片段，没有出现 powershell、http 等明文行为串，也没有出现 URL、域名（无需 defang 处理项）。

**自查纠偏记录（较旧版报告修正项）**：
- 文件名标注 138MB，实测 size=1379157 字节（约 1.38 MB 十进制），量级差约 100 倍。
- MD 列出的 solvable_layers 包含 SG，并称采用了多语变量混淆；但实测可打印率仅 0.12，抽样字符串均为高熵 base64 片段，在静态层面无法支撑 SG 判断。
<!-- CLAUDE_AUDIT_END -->
