---
title: "[sample] macOS_CookieMiner_MITMRootCA_ede85868（CookieMiner整套载荷：提权植mitmproxy根证书+Wi-Fi代理劫持+Little Snitch检测+挖矿窃Cookie）"
category: 密码框诱导
platform: macOS
family: CookieMiner
sha256: ede858683267c61e710e367993f5e589fcb4b4b57b09d023a67ea63084c54a05
archive_sha256: 1dd6f7c642abdea07a086055cca5317e405d4cffa68d75a2ce2a1ed7a517b790
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ede858683267c61e\xmrig2"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CookieMiner.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_osascript_admin_privesc
  - macos_root_ca_and_proxy_mitm
  - macos_keychain_and_cookie_theft
coercion_mechanisms:
  - osascript_administrator_privileges_prompt
  - crypto_helper_app_masquerade
evasion_techniques:
  - little_snitch_process_detection_in_base64_python
  - rogue_root_ca_system_keychain_trust
  - fake_apple_launchagent_label
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] macOS假浏览器更新DMG借LockedIcon与CSIdentity本地口令校验API绕过dscl监控窃取钥匙串与钱包.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
---

# [sample] macOS_CookieMiner_MITMRootCA_ede85868（CookieMiner整套载荷：提权植mitmproxy根证书+Wi-Fi代理劫持+Little Snitch检测+挖矿窃Cookie）

> **一句话画像**：Unit 42 披露的 `CookieMiner` 完整攻击包实样（`xmrig2` 402 KB + `uploadminer.sh` + 双伪装 `plist`）：经 `osascript ... with administrator privileges` 诱骗管理员授权，篡改 Wi-Fi HTTP/HTTPS 全局代理至 `46[.]226[.]108[.]171:8080`、向 `System.keychain` 植入 `mitmproxy` 根证书 `verysecurecert.pem`，并借 Base64 Python 探测 `Little Snitch` 防火墙，一边窃取浏览器交易所 Cookie 与钥匙串 `passwords.txt`，一边伪装 `com.apple.rig2.plist` 挖矿。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `ede858683267c61e710e367993f5e589fcb4b4b57b09d023a67ea63084c54a05` |
| 归档包 SHA-256 | `1dd6f7c642abdea07a086055cca5317e405d4cffa68d75a2ce2a1ed7a517b790` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `CookieMiner` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `CookieMiner/xmrig2` / `402,812` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名` (`id=N/A`) |
| 静态高敏行为命中 | `auth_exec_privs, browser_or_wallet_theft, dns_or_proxy_hijack, keychain_theft, launchd_persist, osascript, remote_stage_fetch, root_cert_install` |
| 本地解包实体路径 | [xmrig2](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ede858683267c61e/xmrig2) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ede858683267c61e\xmrig2`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [CookieMiner.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/CookieMiner.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CookieMiner.zip`) |
| 挂载主事件档案 | [[[事件] macOS假浏览器更新DMG借LockedIcon与CSIdentity本地口令校验API绕过dscl监控窃取钥匙串与钱包]] |

## 2. 实际攻击手法与静态逆向实证

- **四位一体实测证据链**：`uploadminer.sh` 明文可见 `networksetup -setsecurewebproxy "Wi-Fi"`、`security add-trusted-cert -d -r trustRoot` 与 `Keychains/System.keychain verysecurecert.pem`；`com.proxy.initialize.plist` 解码出 `ps -ef | grep Little\ Snitch` 反防火墙探测；`com.apple.rig2.plist` 指向 `/Users/Shared/xmrig2`。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_osascript_admin_privesc, macos_root_ca_and_proxy_mitm, macos_keychain_and_cookie_theft`
  - 诱导/胁迫机制：`osascript_administrator_privileges_prompt, crypto_helper_app_masquerade`
  - 规避与对抗特征：`little_snitch_process_detection_in_base64_python, rogue_root_ca_system_keychain_trust, fake_apple_launchagent_label`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。
