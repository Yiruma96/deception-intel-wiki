---
title: "[sample] macOS_CoinMiner_FakeAdobeACC_fabe0b41（macOS挖矿窃权样本CoinMiner：ad-hoc签名冒用com.adobe.acc.installer欺骗安全审计）"
category: 高危权限诱导
platform: macOS
family: OSX.CoinMiner
sha256: fabe0b41fb5bce6bda8812197ffd74571fc9e8a5a51767bcceef37458e809c5c
archive_sha256: d3822e317c383afde363394eaf98527cb520985903713f5ac705a9197495e3da
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\fabe0b41fb5bce6b\com.adobe.acc.localhost"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CoinMiner.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_fake_adobe_creative_cloud_installer
coercion_mechanisms:
  - fake_adobe_creative_cloud_updater_lure
evasion_techniques:
  - adhoc_forged_com_adobe_acc_installer_id
  - open_source_miner_repackaging
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] OSX DarthMiner伪装热门设计软件破解补丁诱导提权安装流氓根证书与挖矿模块案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
---

# [sample] macOS_CoinMiner_FakeAdobeACC_fabe0b41（macOS挖矿窃权样本CoinMiner：ad-hoc签名冒用com.adobe.acc.installer欺骗安全审计）

> **一句话画像**：Trend Micro 披露的 1.08 MB macOS 恶意挖矿样本 `CoinMiner`：采用临时（ad-hoc）签名却把 `codesign_id` 伪造为 Adobe Creative Cloud 官方安装器标识 **`com.adobe.acc.installer`**，误导管理员与粗糙白名单工具将其当成正规 Adobe 组件放行。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `fabe0b41fb5bce6bda8812197ffd74571fc9e8a5a51767bcceef37458e809c5c` |
| 归档包 SHA-256 | `d3822e317c383afde363394eaf98527cb520985903713f5ac705a9197495e3da` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.CoinMiner` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `CoinMiner/com.adobe.acc.localhost` / `1,083,052` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `Ad-Hoc 临时签名` (`id=com.adobe.acc.installer`) |
| 本地解包实体路径 | [com.adobe.acc.localhost](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/fabe0b41fb5bce6b/com.adobe.acc.localhost) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\fabe0b41fb5bce6b\com.adobe.acc.localhost`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [CoinMiner.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/CoinMiner.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CoinMiner.zip`) |
| 挂载主事件档案 | [[[事件] OSX DarthMiner伪装热门设计软件破解补丁诱导提权安装流氓根证书与挖矿模块案]] |

## 2. 实际攻击手法与静态逆向实证

- **临时签名冒用大厂 Bundle ID 实证**：无 Adobe 证书链却声明 `com.adobe.acc.installer`，属于 `SG` 签名真伪规则可零误报拦截的典型模式。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_adobe_creative_cloud_installer`
  - 诱导/胁迫机制：`fake_adobe_creative_cloud_updater_lure`
  - 规避与对抗特征：`adhoc_forged_com_adobe_acc_installer_id, open_source_miner_repackaging`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。
