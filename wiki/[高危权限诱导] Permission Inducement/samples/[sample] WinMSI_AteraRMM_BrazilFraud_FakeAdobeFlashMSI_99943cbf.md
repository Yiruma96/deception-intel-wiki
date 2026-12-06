---
title: "[sample] WinMSI_AteraRMM_BrazilFraud_FakeAdobeFlashMSI_99943cbf（巴西金融欺诈武器化Atera MSI实样Adobeflash.msi：冒充Adobe Flash安装包静默部署合法AteraAgent接管网银）"
category: 高危权限诱导
platform: Windows/MSI
family: Atera-RMM-Fraud
sha256: 99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06
archive_sha256: 8b8aa8464964e5db0ac26b6dc5bd3cd9adc6cf2e5b54854e5f24b178b74a0593
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\99943cbf5119b457\99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06.msi"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_signed_rmm_msi_abuse
  - fake_flash_plugin_banking_fraud
coercion_mechanisms:
  - fake_adobe_flash_msi_brazilian_fraud_lure
evasion_techniques:
  - signed_atera_agent_masqueraded_as_adobeflash_msi
  - 2_99mb_wix_customaction_silent_rmm
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] Luna Moth针对律所发送假Zoho与MasterClass续费账单诱回拨装Atera远控勒索.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
---

# [sample] WinMSI_AteraRMM_BrazilFraud_FakeAdobeFlashMSI_99943cbf（巴西金融欺诈武器化Atera MSI实样Adobeflash.msi：冒充Adobe Flash安装包静默部署合法AteraAgent接管网银）

> **一句话画像**：瞄准巴西（`BR`）金融欺诈场景的 **`AteraAgent` 伪装实样 `Adobeflash.msi`**（2.99 MB，`tags=['Atera','BR','fraud','msi','rmm']`）：将正版签名的商业 IT 运维安装包直接改名为 **`Adobeflash.msi`** 诱导受害者双击更新浏览器插件，实则静默安装 `AteraAgent.exe` 令诈骗分子直接操作受害者已登录网银的真机桌面（彻底绕过风控指纹与异地登录告警）。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/MSI` / `Atera-RMM-Fraud` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Adobeflash.msi` / `2024-11-05` / `2,994,176` 字节 |
| 文件形态 / 静态特征命中 | `msi` / `atera, rundll32, customaction, wix` |
| 本地解包实体路径 | [99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06.msi](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/99943cbf5119b457/99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06.msi) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\99943cbf5119b457\99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06.msi`) |
| 本地加密归档包（密码 `infected`） | [99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06.zip`) |
| 挂载主事件档案 | [[[事件] Luna Moth针对律所发送假Zoho与MasterClass续费账单诱回拨装Atera远控勒索]] |

## 2. 实际攻击手法与静态逆向实证

- **“文件名 `Adobeflash.msi` vs 内部产品 `AteraAgent`”极端名实冲突**：即便安装包本身签名合法，其外部交付名与 MSI 内部 `ProductName / AteraAgent.exe` 完全背离，成为 100% 零误报的静态抓手。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_signed_rmm_msi_abuse, fake_flash_plugin_banking_fraud`
  - 诱导/胁迫机制：`fake_adobe_flash_msi_brazilian_fraud_lure`
  - 规避与对抗特征：`signed_atera_agent_masqueraded_as_adobeflash_msi, 2_99mb_wix_customaction_silent_rmm`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：比对外部文件名（`Adobeflash.msi`）与 MSI 内部真实产品名（`AteraAgent`），凡“商业 RMM 安装包冒充浏览器插件/财务文档名”直接零误报阻断。
  - **HSDR（高敏行为识别）**：拦截假 Flash 安装器后台拉起 `AteraAgent` 远控服务。
  - **3B-Agent**：在网银/客服诱导下载 `Adobeflash.msi` 瞬间阻断。
