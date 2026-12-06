---
title: "Windows 2026-12 FunStealer（首次入库家族）假声卡驱动 Set-up.msi（冒充 Behringer USB Audio + 三重防卸载锁定实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "FunStealer-FakeDriver-MSI"
sha256: "6ebbbb7b51841b50df561dc961dd91f05c4d0c5b5f1e1fbf48e58df026debc4f"
first_seen: "2026-12-04"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6ebbbb7b51841b50\6ebbbb7b51841b50df561dc961dd91f05c4d0c5b5f1e1fbf48e58df026debc4f.msi"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6ebbbb7b51841b50df561dc961dd91f05c4d0c5b5f1e1fbf48e58df026debc4f.zip"
parent_page: "[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案.md"
attack_surface: ["Windows-MSI-FakeDriver-Installer", "Windows-Browser-Credential-Theft"]
coercion_mechanisms: ["fake-behringer-usb-audio-driver-download-lure"]
evasion_techniques: ["arpsystemcomponent-arpnoremove-arpnomodify-triple-lock", "544mb-driver-size-camouflage"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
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
