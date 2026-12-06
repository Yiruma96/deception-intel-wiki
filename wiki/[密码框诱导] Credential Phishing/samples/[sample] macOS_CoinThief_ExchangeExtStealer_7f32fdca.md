---
title: "[sample] macOS_CoinThief_ExchangeExtStealer_7f32fdca（OSX.CoinThief比特币窃密木马：注入恶意浏览器扩展劫持交易所登录表单与钱包）"
category: 密码框诱导
platform: macOS
family: CoinThief
sha256: 7f32fdcaefee42f93590f9490ab735ac9dfeb22a951ff06d721145baf563d53b
archive_sha256: 01dcad8ac313a9c19f417ef4256ffad42bd4750d66df70fab207ab191611e5ef
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7f32fdcaefee42f9\CoinThief"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CoinThief.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_browser_extension_injection
  - crypto_exchange_credential_hijack
coercion_mechanisms:
  - trojanized_mac_utility_lure
evasion_techniques:
  - safari_chrome_extension_form_grabbing
  - silent_background_credential_theft
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Firefox与App Store曝数十款高仿Rabby OKX与假加密钱包扩展窃取助记词.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
---

# [sample] macOS_CoinThief_ExchangeExtStealer_7f32fdca（OSX.CoinThief比特币窃密木马：注入恶意浏览器扩展劫持交易所登录表单与钱包）

> **一句话画像**：macOS 首款专门针对加密货币用户的经典窃密木马 `OSX.CoinThief`（x86_64，66.5 KB）：借盗版/破解工具诱骗运行后，向 Safari/Chrome 植入恶意浏览器扩展劫持 Mt.Gox/BTC-e 等交易所网页登录凭据与本地钱包数据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `7f32fdcaefee42f93590f9490ab735ac9dfeb22a951ff06d721145baf563d53b` |
| 归档包 SHA-256 | `01dcad8ac313a9c19f417ef4256ffad42bd4750d66df70fab207ab191611e5ef` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `CoinThief` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `CoinThief/CoinThief` / `66,508` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名` (`id=N/A`) |
| 静态高敏行为命中 | `browser_or_wallet_theft` |
| 本地解包实体路径 | [CoinThief](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7f32fdcaefee42f9/CoinThief) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7f32fdcaefee42f9\CoinThief`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [CoinThief.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/CoinThief.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CoinThief.zip`) |
| 挂载主事件档案 | [[[事件] Firefox与App Store曝数十款高仿Rabby OKX与假加密钱包扩展窃取助记词]] |

## 2. 实际攻击手法与静态逆向实证

- **扩展注入型凭据劫持实证**：Mach-O 无有效开发者签名，命中 `browser_or_wallet_theft` 目标路径，印证“本地二进制注入浏览器扩展 -> 拦截合法网站密码框”无需伪造钓鱼域名即可窃密。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_browser_extension_injection, crypto_exchange_credential_hijack`
  - 诱导/胁迫机制：`trojanized_mac_utility_lure`
  - 规避与对抗特征：`safari_chrome_extension_form_grabbing, silent_background_credential_theft`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。
