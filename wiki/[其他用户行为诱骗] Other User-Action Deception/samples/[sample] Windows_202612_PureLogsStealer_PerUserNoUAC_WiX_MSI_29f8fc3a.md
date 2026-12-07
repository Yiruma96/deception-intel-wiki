---
title: "Windows 2026-12 PureLogsStealer 零 UAC 单用户静默安装 MSI（ALLUSERS=2 + MSIINSTALLPERUSER=1 落地 LocalAppData 实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "PureLogsStealer-MSI"
sha256: 29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca
first_seen: "2026-12-03"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\29f8fc3a8ee34ff7\\29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca.msi"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-MSI-PerUser-Install", "Embedded-EXE-Dropper"]
coercion_mechanisms: ["standalone-installer-disguise", "zero-uac-user-install"]
evasion_techniques: ["msiinstallperuser-uac-bypass", "msifastinstall-silent-install", "unsigned-msi-no-authenticode"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-12 PureLogsStealer 零 UAC 单用户静默安装 MSI（ALLUSERS=2 + MSIINSTALLPERUSER=1 落地 LocalAppData 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca` |
| **归档 SHA-256（MalwareBazaar）** | `29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca` |
| **原始文件名 / 类型** | `Fpmls_standalone.msi` / `msi`（`399,872` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `PureLogsStealer-MSI` |
| **首次捕获日期 / 情报标签** | `2026-12-03` / `msi, PureLogsStealer` |
| **本地解包实样路径** | [29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/29f8fc3a8ee34ff7/29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca.msi) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\29f8fc3a8ee34ff7\29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca.msi`) |
| **本地原始加密归档路径** | [29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca.zip`) |
| **挂载父页面** | [[[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案]] |

## 2. 实样深度逆向摘要

2026-12-03 实时捕获的 399 KB **`PureLogsStealer` 零 UAC 提示 WiX MSI**（`Fpmls_standalone.msi`）。攻击者特意在 MSI `Property` 表中配置 **`ALLUSERS=2` + `MSIINSTALLPERUSER=1` + `MSIFASTINSTALL=7`**，使安装包无需管理员权限、**完全不弹出 Windows UAC 提权框**即可将伪装启动器 `fpmlsApp_79ce.exe` 与加密窃密体 `fpmlsdata95.dat` 静默写入 `%LocalAppData%\fpmlsapp` 并触发浏览器凭据与加密钱包搜刮。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`msi` / `399,872` 字节
- 零 UAC 单用户安装属性铁证：`Property` 表检出 `ALLUSERS=2`、`MSIINSTALLPERUSER=1`、`INSTALLFOLDER -> LocalAppDataFolderpmlsapp`、`Manufacturer=Fpmls`。
- EXE+DAT 载荷分离：内置 `fpmlsApp_79ce.exe` 与独立加密数据文件 `fpmlsdata95.dat` 绕过单文件 PE 特征查杀。

## 4. 真实诱导与攻击链还原

借工具软件或业务文档诱导双击 `.msi` -> 利用 `MSIINSTALLPERUSER=1` 静默跳过 UAC -> 在 `%LocalAppData%\fpmlsapp` 释放启动器与加密 `.dat` -> 解密运行 `PureLogsStealer` 盗取浏览器保存密码与 Cookie。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对未签名且 `MSIINSTALLPERUSER=1` + 随机短伪造 `Manufacturer` + 同目录释放 `.exe`+`.dat` 的 MSI 静态判黑；`HSDR` 在 `msiexec.exe` 向 `%LocalAppData%` 落地未签名 EXE 并读取 Chromium `Login Data` 时阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — MSI 的 OLE 复合文档结构与 WiX 字符串表为明文（含内嵌模块名与 ALLUSERS/MSIINSTALLPERUSER 属性），SG 可在包结构层判定，但 CAB 内嵌 exe 主体未解包呈现，不得据包名臆断载荷行为。
- **落盘二进制精确校验**：`SHA-256 = 29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/29f8fc3a8ee34ff7/29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca.msi)

**实证复核摘要**：该样本为 399,872 B 的 Windows Installer 包，OLE 结构完整、无数字签名，其 WiX 表内明确携带 `ALLUSERS=2` 与 `MSIINSTALLPERUSER=1` 组合，配合 `MSIFASTINSTALL=7`，在安装语义上等同于零 UAC 的单用户静默落地，并内嵌 `fpmlsApp_79ce[.]exe` 等可执行模块名。字节层不存在任何假密码弹窗、网页登录框或浏览器覆盖层痕迹，`has_pwd_input` 为 false，故其真实性质是借安装包外壳投递窃密载荷的静默投递器，而非 UI 层密码框诱导。需要诚实说明静态边界：CAB 内的 exe 主体未被解包展开，家族标签 PureLogsStealer 在字节中仅有 `fpmls` 前缀可间接支撑，具体窃密行为无法在本轮 ground_truth 内验证。

**本地磁盘实测证据锚点**：
- MSI OLE 魔数 `d0cf11e0a1b11ae1` 实测，文件 399,872 B，实际 SHA-256 与文件名 29f8fc3a...9753ca 一致。
- WiX 表字符串明文含 `ALLUSERS=2`、`MSIINSTALLPERUSER=1`、`MSIFASTINSTALL=7`，指向单用户免提权静默安装路径。
- 内嵌模块名 `fpmlsApp_79ce[.]exe`、`AppModule7q77snr6[.]exe` 以明文出现；`bin_certs` 为空数组，实测无 Authenticode 签名。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称 'external-dat-encrypted-payload-split'（外部 .dat 分片加密载荷），ground_truth 的 bin_beh 中不存在任何 .dat 条目，该技术点无可验证字节支撑。
- 原 MD 将归档 SHA-256 与解包实样 SHA-256 列为同一值，ground_truth 仅实测了 .msi 本体，归档 zip 未被核验。
- 原 MD 的 'wix-localappdata-staging' 落地路径在 ground_truth 中无任何 LocalAppData 字符串出现，属推断而非实测。
<!-- CLAUDE_AUDIT_END -->
