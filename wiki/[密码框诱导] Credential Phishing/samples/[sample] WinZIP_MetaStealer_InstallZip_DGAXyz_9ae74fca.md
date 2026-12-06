---
title: "[sample] WinZIP_MetaStealer_InstallZip_DGAXyz_9ae74fca（MetaStealer通用安装压缩包install.zip实样：2.56MB关联随机.xyz域csyeywqwyikqaiim[.]xyz投递凭据窃密器）"
category: 密码框诱导
platform: Windows/Archive
family: MetaStealer
sha256: 9ae74fca4c5bfebfa72f2d13dc0a3e0919769f36fedd3242ecd754d2b2d4da16
archive_sha256: 1acd0fbc7496376bd8c51c73f5e031888dd465a3adb9e7fca45211af476f9fa5
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9ae74fca4c5bfebf\9ae74fca4c5bfebfa72f2d13dc0a3e0919769f36fedd3242ecd754d2b2d4da16.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\9ae74fca4c5bfebfa72f2d13dc0a3e0919769f36fedd3242ecd754d2b2d4da16.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - archive_stealer_delivery
  - dga_xyz_c2_exfiltration
coercion_mechanisms:
  - generic_install_zip_software_download_lure
evasion_techniques:
  - 2_56mb_compressed_stealer_archive
  - high_entropy_dga_xyz_c2_domain
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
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
