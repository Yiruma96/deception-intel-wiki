---
title: "macOS InstallCap（持有真实 Apple Mac Developer 证书 4HZ2C7YSFQ 伪装破解版 Little Snitch/Paragon NTFS 实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "macOS"
family: "InstallCap"
sha256: "73db41f31814c1a73548d0f1eefe03aaa789f09dc9a40279d64cca2dfb0e9817"
archive_sha256: "618757634dbcb373b672a2f507011c9f4b195dac7f2b6238196cd511246507b7"
first_seen: "2021-03-01"
source_pool: "local_objective_see"
parent_event: "[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案.md"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\73db41f31814c1a7\InstallCap_Little_Snitch_501__Pre-Cracked_For_Mac_CrackzSoft.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\InstallCap.zip"
attack_surface: ["macOS-Abused-Apple-Developer-Cert", "macOS-Cracked-Software-Trojan", "macOS-Accessibility-Keychain-Abuse"]
coercion_mechanisms: ["cracked-little-snitch-paragon-ntfs-lure", "valid-apple-signature-trust-abuse"]
evasion_techniques: ["valid-apple-mac-developer-cert", "xamarin-mono-48mb-runtime-bloat", "bundled-installer-camouflage"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# macOS InstallCap（持有真实 Apple Mac Developer 证书 4HZ2C7YSFQ 伪装破解版 Little Snitch/Paragon NTFS 实样）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `73db41f31814c1a73548d0f1eefe03aaa789f09dc9a40279d64cca2dfb0e9817` |
| **原始交付文件名 / 归档** | `InstallCap.zip` |
| **归属家族 / 赛道** | `InstallCap` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2021-03-01`（来源：`local_objective_see`） |
| **实测样本大小** | `49,881,417` 字节 |
| **本地落盘路径（永久留存）** | [InstallCap_Little_Snitch_501__Pre-Cracked_For_Mac_CrackzSoft.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/73db41f31814c1a7/InstallCap_Little_Snitch_501__Pre-Cracked_For_Mac_CrackzSoft.zip) |
| **本地归档路径** | [InstallCap.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/InstallCap.zip) |
| **父级事件档案** | [[[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案]] |

## 2. 核心发现摘要

Objective-See 实收的大型 macOS 伪装破解安装包家族 **`InstallCap`**（48.71 MB Xamarin/Mono 运行时封装体，归档内附 `Little_Snitch_501__Pre-Cracked_For_Mac_CrackzSoft.zip` 与 `Paragon_NTFS_v160609_Mac_OSX.zip`）。最关键的实证发现是该样本携带**真实有效的 Apple 签名证书 `Mac Developer: Johan Wennberg (4HZ2C7YSFQ)`**（直连 `ocsp[.]apple[.]com/ocsp-wwdr010` 苹果全球开发者链），内部同时命中 `keychain`、`wallet`、`initWithUser:password:persistence:` 与无障碍描述接口，成为本库实证的第 16+ 例滥用苹果正规开发者签名绕过 Gatekeeper 的样本。

## 3. 逆向与静态结构实证

- 有效苹果开发者证书滥用：二进制内提取完整签名身份 **`Mac Developer: Johan Wennberg (4HZ2C7YSFQ)`** 及 Apple WWDR 链，借正版开发者凭证降低用户与 Gatekeeper 阻断阻力。
- 热门付费 Mac 工具破解诱饵：精准瞄准 Mac 极客高频搜寻的防火墙工具 `Little Snitch 5.0.1` 与磁盘驱动 `Paragon NTFS` 盗版安装包。
- 重型跨平台运行时伪装：以 48.7 MB Xamarin/Mono 运行时稀释恶意载荷比例，静态仍命中 `keychain`、`wallet`、`initWithUser:password:persistence:` 等凭据持久化接口。

## 4. 完整诱导与攻击链还原

盗版破解站分发带有效苹果开发者签名的 `Little Snitch` / `Paragon NTFS` 安装包 -> 绕过或弱化 Gatekeeper 拦截 -> 诱导输入管理员密码完成安装 -> 在后台窃取钥匙串、钱包并植入持久广告/远控模块。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-Abused-Apple-Developer-Cert`, `macOS-Cracked-Software-Trojan`, `macOS-Accessibility-Keychain-Abuse`
- **诱导心理机制**：`cracked-little-snitch-paragon-ntfs-lure`, `valid-apple-signature-trust-abuse`
- **对抗逃逸特征**：`valid-apple-mac-developer-cert`, `xamarin-mono-48mb-runtime-bloat`, `bundled-installer-camouflage`
- **分层落地判定**：`SG` 针对“盗版破解文件名/下载源 + 个人 `Mac Developer` 证书却冒充知名商业软件 `Little Snitch`/`Paragon`”实施证书主体-品牌一致性核验；`HSDR` 拦截个人签名安装包在安装期读取钥匙串与加密钱包目录；`page-tagger` 与 `3B-Agent` 联合识别假安装向导弹窗。
