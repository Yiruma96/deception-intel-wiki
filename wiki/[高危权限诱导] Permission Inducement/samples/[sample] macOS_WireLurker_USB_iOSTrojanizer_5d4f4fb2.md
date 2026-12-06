---
title: "[sample] macOS_WireLurker_USB_iOSTrojanizer_5d4f4fb2（Unit 42里程碑跨端木马WireLurker：驻留Mac监控USB连接并向越狱/非越狱iPhone植入企业签名木马）"
category: 高危权限诱导
platform: macOS
family: OSX.WireLurker
sha256: 5d4f4fb2a663f1f79fb96edcd832374304af877938747b5844daacf4beba2427
archive_sha256: 8b9183d16a1028664567bb24c2adc6e8516d7ca9a25a586a5b4b35451742654d
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5d4f4fb2a663f1f7\WireLurker"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\WireLurker (Machook).zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_to_ios_usb_supply_chain_trojan
  - ios_enterprise_provisioning_profile_abuse
coercion_mechanisms:
  - third_party_mac_app_store_repackaged_download
  - ios_trust_enterprise_developer_prompt
evasion_techniques:
  - 3_29mb_unsigned_macos_daemon_usb_watcher
  - automated_ipa_binary_replacement_over_usb
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] WireLurker木马化四百六十七款第三方商店Mac应用驻留监听USB并诱导iPhone点击信任企业描述文件案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
---

# [sample] macOS_WireLurker_USB_iOSTrojanizer_5d4f4fb2（Unit 42里程碑跨端木马WireLurker：驻留Mac监控USB连接并向越狱/非越狱iPhone植入企业签名木马）

> **一句话画像**：Palo Alto Unit 42 里程碑报告主角 `OSX.WireLurker (Machook)` 实样（3.29 MB）：经由第三方 Mac 商店 467 款木马化应用感染宿主并写入 `LaunchDaemons`，持续监听 USB 插入的 iOS 设备，在无需越狱的前提下滥用企业开发者描述文件强行安装木马化 iOS 应用诱导信任。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `5d4f4fb2a663f1f79fb96edcd832374304af877938747b5844daacf4beba2427` |
| 归档包 SHA-256 | `8b9183d16a1028664567bb24c2adc6e8516d7ca9a25a586a5b4b35451742654d` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.WireLurker` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `WireLurker (Machook)/WireLurker` / `3,293,420` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名` (`id=N/A`) |
| 静态高敏行为命中 | `launchd, wallet_browser` |
| 本地解包实体路径 | [WireLurker](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5d4f4fb2a663f1f7/WireLurker) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5d4f4fb2a663f1f7\WireLurker`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [WireLurker (Machook).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/WireLurker%20(Machook).zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\WireLurker (Machook).zip`) |
| 挂载主事件档案 | [[[事件] WireLurker木马化四百六十七款第三方商店Mac应用驻留监听USB并诱导iPhone点击信任企业描述文件案]] |

## 2. 实际攻击手法与静态逆向实证

- **跨桌面-移动端桥接感染实证**：证明桌面端无签名后台守护进程不仅危害本机，还可作为跳板绕过移动端应用商店审查体系直接向手机侧推恶意配置描述文件。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_to_ios_usb_supply_chain_trojan, ios_enterprise_provisioning_profile_abuse`
  - 诱导/胁迫机制：`third_party_mac_app_store_repackaged_download, ios_trust_enterprise_developer_prompt`
  - 规避与对抗特征：`3_29mb_unsigned_macos_daemon_usb_watcher, automated_ipa_binary_replacement_over_usb`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。
