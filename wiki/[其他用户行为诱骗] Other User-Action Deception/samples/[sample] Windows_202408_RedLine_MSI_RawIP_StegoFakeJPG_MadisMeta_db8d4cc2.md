---
title: "Windows 2024-08 RedLine 凭据窃密 MSI（裸 IP 拉取伪装 JPG 图片载荷 Madis.jpg / Meta.jpg 实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "RedLine-StegoJPG-MSI"
sha256: db8d4cc2d61f71408623dc1aa242d874c754a6ba51e53b2514888016a0444fe0
first_seen: "2024-08-05"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\db8d4cc2d61f7140\\db8d4cc2d61f71408623dc1aa242d874c754a6ba51e53b2514888016a0444fe0.msi"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\db8d4cc2d61f71408623dc1aa242d874c754a6ba51e53b2514888016a0444fe0.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-MSI-Installer", "Bundled-NW.js-Desktop-Runtime"]
coercion_mechanisms: ["software-installer-execution"]
evasion_techniques: ["unsigned-installer-package", "benign-desktop-app-branding"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2024-08 RedLine 凭据窃密 MSI（裸 IP 拉取伪装 JPG 图片载荷 Madis.jpg / Meta.jpg 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `db8d4cc2d61f71408623dc1aa242d874c754a6ba51e53b2514888016a0444fe0` |
| **归档 SHA-256（MalwareBazaar）** | `db8d4cc2d61f71408623dc1aa242d874c754a6ba51e53b2514888016a0444fe0` |
| **原始文件名 / 类型** | `db8d4cc2d61f71408623dc1aa242d874c754a6ba51e53b2514888016a0444fe0` / `msi`（`3,449,344` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `RedLine-StegoJPG-MSI` |
| **首次捕获日期 / 情报标签** | `2024-08-05` / `msi, Redline, RedLineStealer, signed` |
| **本地解包实样路径** | [db8d4cc2d61f71408623dc1aa242d874c754a6ba51e53b2514888016a0444fe0.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/db8d4cc2d61f7140/db8d4cc2d61f71408623dc1aa242d874c754a6ba51e53b2514888016a0444fe0.msi) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\db8d4cc2d61f7140\db8d4cc2d61f71408623dc1aa242d874c754a6ba51e53b2514888016a0444fe0.msi`) |
| **本地原始加密归档路径** | [db8d4cc2d61f71408623dc1aa242d874c754a6ba51e53b2514888016a0444fe0.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/db8d4cc2d61f71408623dc1aa242d874c754a6ba51e53b2514888016a0444fe0.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\db8d4cc2d61f71408623dc1aa242d874c754a6ba51e53b2514888016a0444fe0.zip`) |
| **挂载父页面** | [[[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案]] |

## 2. 实样深度逆向摘要

2024-08-05 捕获的经典商业信息窃取器 **`RedLine Stealer`** 武器化 MSI 实样（`db8d4cc2`）。样本将二阶段加密载荷伪装成普通图片后缀托管在境外裸 IP 服务器上（**`hxxp://193[.]3[.]19[.]108/Madis[.]jpg`** 与 **`hxxp://193[.]3[.]19[.]108/Meta[.]jpg`**），通过 MSI 安装流程静默拉取并内存解密执行 `RedLine`，绕过针对 `.exe`/`.dll` 扩展名的边界代理过滤，批量盗取浏览器密码、Cookie、VPN 与加密货币钱包。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`msi` / `3,449,344` 字节
- **文件头魔数**：`0xd0cf11e0`
- **提取网络指标（已去活）**：`hxxp://193[.]3[.]19[.]108/Madis[.]jpg, hxxp://193[.]3[.]19[.]108/Meta[.]jpg, hxxp://cert[.]ssl[.]com/SSL[.]com-timeStamping-I-RSA-R1[.]cer0QU, hxxp://cert[.]ssl[.]com/SSLcom-SubCA-CodeSigning-RSA-4096-R1[.]cer0QU`
- 双假 JPG 图片载荷拉取实证：MSI 静态提取 `hxxp://193[.]3[.]19[.]108/Madis[.]jpg` 与 `hxxp://193[.]3[.]19[.]108/Meta[.]jpg` 裸 IP 明文外联。

## 4. 真实诱导与攻击链还原

由假破解软件下载站或恶意广告诱导运行 `.msi` -> 安装程序从裸 IP 下载伪装为 `.jpg` 的加密 `RedLine` 载荷 -> 内存解密席卷浏览器与加密钱包凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对未签名 MSI 硬编码访问公网裸 IP 明文 HTTP 拉取 `.jpg` 资源静态判黑；`HSDR` 在 `msiexec.exe` 发起非标准图片下载并内存注入窃密时强拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — MSI 明文流中仅见 Advanced Installer 表结构与 NW.js 运行时文件，无任何恶意行为字符串、可疑签名或可提取的静态特征可支撑 SG 层，故剔除。
- **落盘二进制精确校验**：`SHA-256 = db8d4cc2d61f71408623dc1aa242d874c754a6ba51e53b2514888016a0444fe0` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/db8d4cc2d61f7140/db8d4cc2d61f71408623dc1aa242d874c754a6ba51e53b2514888016a0444fe0.msi)

**实证复核摘要**：本地字节证实该文件为 OLE 复合文档格式的 Windows MSI 安装包，其明文数据库流呈现 Advanced Installer 引导逻辑与 NW.js 桌面应用运行时的典型文件布局，产品标识为 EXXXO LIFE，且未携带任何代码签名证书。原报告关于裸 IP 经 HTTP 拉取伪装 JPG 载荷及 RedLine 窃密行为的核心论述，在 ground_truth 中均无对应字节或字符串支撑，属于无法验证的推断。需诚实说明静态边界：MSI 的实际载荷通常封装于 CAB 流中，本次 ground_truth 未提供解包后的 CAB 内容，故既不能确认也无法排除内嵌恶意载荷；当前仅可判定其为不透明安装器容器，应剔除 SG 层并重写证据链。

**本地磁盘实测证据锚点**：
- 磁盘实测 SHA-256 为 db8d4cc2d61f71408623dc1aa242d874c754a6ba51e53b2514888016a0444fe0，大小 3,449,344 字节，magic 为 d0cf11e0a1b11ae1（OLE 复合文档，即 MSI 安装包）。
- bin_beh 仅见 Advanced Installer 引导结构（AI_BOOTSTRAPPER、AI_INSTALLPERUSER、SHORTCUTDIR、ARPPRODUCTICON）与 NW.js 运行时组件（nw[.]dll、node[.]dll、ffmpeg[.]dll、libEGL[.]dll、libGLESv2[.]dll、vk_swiftshader[.]dll、d3dcompiler_47[.]dll），产品名为 EXXXO LIFE。
- bin_certs 为空，无签名证书；ground_truth 中不存在 hxxp 外链、裸 IP、Madis[.]jpg / Meta[.]jpg 或 RedLine 相关字样。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称通过裸 IP 经 HTTP 拉取伪装 JPG 载荷 Madis.jpg / Meta.jpg，但 ground_truth 的 bin_beh 全量字符串中不存在任何 URL、裸 IP、JPG 文件名或下载行为证据。
- 原 MD 情报标签标注 signed，但实测 bin_certs 为空数组，未提取到任何代码签名证书，签名状态无法证实。
- 原 MD 宣称 RedLine 凭据窃密行为，但实测字符串仅为 Advanced Installer 安装表（AI_BOOTSTRAPPER、AI_INSTALLPERUSER、ARPPRODUCTICON）与 NW.js/Chromium 运行时（nw[.]dll、node[.]dll、ffmpeg[.]dll、libEGL[.]dll、vk_swiftshader[.]dll），无 RedLine 或窃密相关字符串。
- 原 MD 的 solvable_layers 含 SG，但本地字节中无任何可支撑 SG 的恶意静态特征。
- 原 MD 的 parent_page 指向 Lumma Stealer 事件，family 却标为 RedLine-StegoJPG-MSI，情报归属自相矛盾。
<!-- CLAUDE_AUDIT_END -->
