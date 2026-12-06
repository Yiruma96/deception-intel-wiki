---
title: "Windows 2024-08 RedLine 凭据窃密 MSI（裸 IP 拉取伪装 JPG 图片载荷 Madis.jpg / Meta.jpg 实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "RedLine-StegoJPG-MSI"
sha256: "db8d4cc2d61f71408623dc1aa242d874c754a6ba51e53b2514888016a0444fe0"
first_seen: "2024-08-05"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\db8d4cc2d61f7140\db8d4cc2d61f71408623dc1aa242d874c754a6ba51e53b2514888016a0444fe0.msi"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\db8d4cc2d61f71408623dc1aa242d874c754a6ba51e53b2514888016a0444fe0.zip"
parent_page: "[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案.md"
attack_surface: ["Windows-MSI-Stealer-Downloader", "Steganographic-FakeImage-Payload"]
coercion_mechanisms: ["software-msi-installer-execution"]
evasion_techniques: ["raw-ip-http-fake-jpg-payload-extension", "dual-stage-image-masqueraded-download"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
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
