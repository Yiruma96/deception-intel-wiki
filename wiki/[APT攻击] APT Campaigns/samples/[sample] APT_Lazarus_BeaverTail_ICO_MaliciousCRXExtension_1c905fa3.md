---
title: "[sample] APT_Lazarus_BeaverTail_ICO_MaliciousCRXExtension_1c905fa3（朝鲜Lazarus BeaverTail实样Shared with you ICO.zip.crx：479KB伪装ICO共享包的恶意Chrome扩展定向窃取Web3钱包与凭据）"
category: APT攻击
platform: CrossPlatform/CRX
family: Lazarus-BeaverTail
sha256: 1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25
archive_sha256: fdb1dc4a336bef559ea431bacdf1a7a42faf31bbf6d7cca9a2eb16fe88e27359
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1c905fa3a108f4c9\1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - malicious_chrome_crx_extension
  - web3_developer_interview_supply_chain
coercion_mechanisms:
  - shared_with_you_ico_project_lure
  - browser_extension_sideload_install_coercion
evasion_techniques:
  - double_extension_zip_crx_chrome_extension
  - cross_platform_browser_extension_evades_os_av
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
---

# [sample] APT_Lazarus_BeaverTail_ICO_MaliciousCRXExtension_1c905fa3（朝鲜Lazarus BeaverTail实样Shared with you ICO.zip.crx：479KB伪装ICO共享包的恶意Chrome扩展定向窃取Web3钱包与凭据）

> **一句话画像**：朝鲜 **Lazarus（Contagious Interview）** 标志性多端窃密行动 **`BeaverTail`** 实样 **`Shared with you ICO.zip.crx`**（479.4 KB）：跳出传统桌面可执行文件，采用跨平台 **Chrome 恶意扩展包（`.crx`）** 并通过 `.zip.crx` 双后缀伪装成共享 ICO 区块链项目资料包，诱骗 Web3 开发者在浏览器开发者模式加载后直接窃取 MetaMask/Phantom 钱包扩展存储、浏览器 Cookie 与明文密码。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `CrossPlatform/CRX` / `Lazarus-BeaverTail` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Shared with you ICO.zip.crx` / `2023-12-22` / `479,409` 字节 |
| 形态 / 签名链 / CodeSign ID | `Script/Archive` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `BeaverTail, Lazarus, zip` |
| 本地解包实体路径 | [1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1c905fa3a108f4c9/1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1c905fa3a108f4c9\1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25.zip`) |
| 本地加密归档包（密码 `infected`） | [1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25.zip`) |
| 挂载主事件档案 | [[[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **本库首份真实落盘朝鲜 APT 恶意浏览器扩展 `.crx` 实样**：补充了跨平台浏览器扩展这一脱离 OS 原生可执行格式的窃密攻击面——同一份 `.crx` 无需重编译即可同时攻陷 macOS 与 Windows 受害者。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`malicious_chrome_crx_extension, web3_developer_interview_supply_chain`
  - 诱导/胁迫机制：`shared_with_you_ico_project_lure, browser_extension_sideload_install_coercion`
  - 规避与对抗特征：`double_extension_zip_crx_chrome_extension, cross_platform_browser_extension_evades_os_av`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：审计所有非 Chrome Web Store 官方商店来源的 `.crx` 及解压扩展目录，重点拦阻同时申请 `<all_urls>`/`cookies`/`webRequest` 并访问主流钱包扩展数据的未签名扩展。
  - **HSDR（高敏行为识别）**：拦截浏览器侧载非商店扩展后向未知节点回传 Cookie 与钱包 Vault。
  - **page-tagger / 3B-Agent**：在假面试/合作对话引导开启浏览器开发者模式加载 `.crx` 时立即触发高危社交工程阻断。
