---
title: "[sample] APT_DPRK_EvilEgg_CoinTickerSigned_4daba6f3（朝鲜关联CoinTicker/EvilEgg：有效签名Andrej Sevostopol+真Bitfinex行情掩护+LSUIElement隐身植入双后门）"
category: APT攻击
platform: macOS
family: CoinTicker-EvilEgg-DPRK
sha256: 4daba6f3c36ccadd4fee75a545d74c4d911361c918cf3462981a802439166fcb
archive_sha256: 4dca70d5f8aa0a884f26f5d4ba74181c1fedff2e946251989ff2e4a257d7a60c
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4daba6f3c36ccadd\libswiftFoundation.dylib"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\EvilEgg.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - apt_trojanized_crypto_price_ticker
  - macos_signed_dual_backdoor_loader
coercion_mechanisms:
  - functional_bitfinex_crypto_menubar_ticker_lure
evasion_techniques:
  - valid_apple_developer_id_andrej_sevostopol
  - lsuielement_true_real_api_bitfinex_decoy
  - appleservices_info_knock_c2
solvable_layers:
  - SG
  - HSDR
parent_event: "[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
---

# [sample] APT_DPRK_EvilEgg_CoinTickerSigned_4daba6f3（朝鲜关联CoinTicker/EvilEgg：有效签名Andrej Sevostopol+真Bitfinex行情掩护+LSUIElement隐身植入双后门）

> **一句话画像**：朝鲜关联加密行业定向渗透实样 `CoinTicker / EvilEgg`（`com.coins.CoinTicker`，2.84 MB，`LSUIElement=True`）：持有有效苹果签名 **`Developer ID Application: Andrej Sevostopol (49LJX6DH22)`**，在菜单栏调用真实 `api.bitfinex.com/v1/pubticker/` 展示实时币价麻痹目标，后台静默回连伪苹果域名 **`appleservices[.]info/knock.php`** 下载植入 EggShell/EvilOSX 远控并配置 LaunchAgents 持久化。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `4daba6f3c36ccadd4fee75a545d74c4d911361c918cf3462981a802439166fcb` |
| 归档包 SHA-256 | `4dca70d5f8aa0a884f26f5d4ba74181c1fedff2e946251989ff2e4a257d7a60c` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS` / `CoinTicker-EvilEgg-DPRK` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `EvilEgg/CoinTicker.app/Contents/Frameworks/libswiftFoundation.dylib` / `2,844,560` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `Developer ID Application: Andrej Sevostopol (49LJX6DH22)` (`id=com.coins.CoinTicker`) |
| Bundle ID / 名称 / 隐身标记 | `com.coins.CoinTicker` / `CoinTicker` / `LSUIElement=True` |
| 静态高敏行为命中 | `launchd, remote_fetch, wallet_browser` |
| 本地解包实体路径 | [libswiftFoundation.dylib](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4daba6f3c36ccadd/libswiftFoundation.dylib) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4daba6f3c36ccadd\libswiftFoundation.dylib`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [EvilEgg.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/EvilEgg.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\EvilEgg.zip`) |
| 挂载主事件档案 | [[[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）]] |

## 2. 实际攻击手法与静态逆向实证

- **真功能掩护 + 仿苹果 C2 域名实证**：与 `HiddenRisk` 共同证明朝鲜 APT 在 macOS 加密行业持续采用“有效 Developer ID 签名 + 完整可用前台业务 + 后台静默拉取后门”范式。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_trojanized_crypto_price_ticker, macos_signed_dual_backdoor_loader`
  - 诱导/胁迫机制：`functional_bitfinex_crypto_menubar_ticker_lure`
  - 规避与对抗特征：`valid_apple_developer_id_andrej_sevostopol, lsuielement_true_real_api_bitfinex_decoy, appleservices_info_knock_c2`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。
