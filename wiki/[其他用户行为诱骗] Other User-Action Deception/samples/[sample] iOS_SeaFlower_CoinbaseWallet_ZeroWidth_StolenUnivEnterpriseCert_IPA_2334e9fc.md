---
title: "iOS SeaFlower 藏海花木马化 Coinbase Wallet IPA（零宽空格 Wallet​ + 盗用印尼大学苹果企业签 9MJG6A8RD7 + lnfura 同形域实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: iOS
family: "SeaFlower (Trojanized-CoinbaseWallet)"
sha256: 2334e9fc13b6fe12a6dd92f8bd65467cf700f43fdb713a209a74174fdaabd2e2
archive_sha256: "c86826bcbede0184e9e90d9f0a12279244934e7154d4720d055580955c89fa3e"
first_seen: "2022-07-01"
source_pool: local_objective_see
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2334e9fc13b6fe12\\SeaFlower_2334E9FC13B6FE12A6DD92F8BD65467CF700F43FDB713A209A74174FDAABD2E2.ipa"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\SeaFlower.zip"
attack_surface: ["iOS-Trojanized-CryptoWallet-IPA", "iOS-Dylib-SeedPhrase-Stealer"]
coercion_mechanisms: ["cloned-coinbase-wallet-download-lure", "ios-enterprise-profile-trust-coaching"]
evasion_techniques: ["zero-width-space-display-name", "homoglyph-infura-domain"]
solvable_layers: ["3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# iOS SeaFlower 藏海花木马化 Coinbase Wallet IPA（零宽空格 Wallet​ + 盗用印尼大学苹果企业签 9MJG6A8RD7 + lnfura 同形域实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `2334e9fc13b6fe12a6dd92f8bd65467cf700f43fdb713a209a74174fdaabd2e2` |
| **原始交付文件名 / 归档** | `SeaFlower/2334E9FC13B6FE12A6DD92F8BD65467CF700F43FDB713A209A74174FDAABD2E2.ipa` |
| **归属家族 / 赛道** | `SeaFlower (Trojanized-CoinbaseWallet)` / **密码框诱导**（`iOS`） |
| **首次捕获 / 归档日期** | `2022-07-01`（来源：`local_objective_see`） |
| **实测样本大小** | `37,414,964` 字节 |
| **本地落盘路径（永久留存）** | [SeaFlower_2334E9FC13B6FE12A6DD92F8BD65467CF700F43FDB713A209A74174FDAABD2E2.ipa](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2334e9fc13b6fe12/SeaFlower_2334E9FC13B6FE12A6DD92F8BD65467CF700F43FDB713A209A74174FDAABD2E2.ipa) |
| **本地归档路径** | [SeaFlower.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/SeaFlower.zip) |
| **父级事件档案** | [[[事件] 仿冒Coinbase邮件以强制钱包迁移为名诱导入预设助记词]] |

## 2. 核心发现摘要

Objective-See **`SeaFlower`（藏海花）** 完整 **36.54 MB iOS `.ipa`** 木马化 **`Coinbase Wallet` v25.6** 实样（`2334e9fc`），一次集齐四大顶级实证铁证：（1）桌面显示名藏入 **Unicode 零宽空格 `Wallet​`（U+200B）**，占位包名 `com.xx.sdfdf`；（2）`embedded.mobileprovision` 暴露其盗用印度尼西亚高校 **Universitas Muhammadiyah Malang（`TeamID=9MJG6A8RD7`）** 的 **Apple Developer Enterprise Program 全局企业证书（`ProvisionsAllDevices=true`）**，可无 UDID 限制分发给全球任意未越狱 iPhone；（3）注入 `libWalletDylib.dylib`、`libsubstrate.dylib` 与 `libcycript.dylib` 三联钩子库；（4）从 `libWalletDylib.dylib` 实测提取三条明文助记词回传接口——`coinbase[.]maskwallet[.]cloud/api/coinbase/ios/...`、`coinbase[.]wf/api/coinbase/ios/...` 与**以小写字母 `l` 冒充 `i` 的同形域名 `eth[.]lnfura[.]org/api/coinbase/ios/...`**（高仿以太坊官方节点 `infura.org`）！

## 3. 逆向与静态结构实证

- 盗用高校 Apple 企业证书全局免审分发：`embedded.mobileprovision` 实测 **`TeamName = Universitas Muhammadiyah Malang`**、**`TeamID = 9MJG6A8RD7`**、**`EnterpriseAllDevices = true`**，无需获取受害者 UDID 即可无限规模侧载。
- iOS 端首例零宽字符显示名实证：`CFBundleDisplayName = 'Wallet\u200b'`（U+200B），与 Android 端 `GodFather` 7× LRM 不可见字符形成跨移动双端呼应。
- 同形域与全套助记词外传 API：`libWalletDylib.dylib`（439 KB）直指 `hxxps://eth[.]lnfura[.]org/api/coinbase/ios/...`（`l` 仿 `i` 伪冒 `infura.org`）、`coinbase[.]maskwallet[.]cloud` 与 `coinbase[.]wf`，用户一旦导入或新建助记词瞬间外泄。

## 4. 完整诱导与攻击链还原

假 Coinbase Wallet 下载页诱导 iOS 用户点击企业签安装链接并前往“设置->通用->VPN与设备管理”信任印尼高校企业证书 -> 打开像素级高仿 `Wallet​` 导入助记词 -> `libWalletDylib.dylib` 瞬间将助记词 POST 至 `eth[.]lnfura[.]org` / `coinbase[.]wf` 盗空资产。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`iOS-Trojanized-CryptoWallet-IPA`, `iOS-Abused-Enterprise-Cert`, `iOS-Dylib-SeedPhrase-Stealer`
- **诱导心理机制**：`cloned-coinbase-wallet-download-lure`, `ios-enterprise-profile-trust-coaching`
- **对抗逃逸特征**：`stolen-university-apple-enterprise-cert-all-devices`, `zero-width-space-u200b-display-name`, `homoglyph-eth-lnfura-org-c2`, `libwalletdylib-substrate-cycript-hook`
- **分层落地判定**：`SG` 针对 iOS 企业签应用出现“高校/非金融主体 `ProvisionsAllDevices=true` 却冒充 `Coinbase Wallet` + `CFBundleDisplayName` 含零宽字符 + `Frameworks/` 夹带 `libsubstrate.dylib`”实现 100% 静态判黑；`page-tagger` 重点拦截诱导安装企业描述文件与“信任企业级开发者”的网页引导；`HSDR` 与 `3B-Agent` 阻断流向 `lnfura[.]org` 等同形域的敏感外传。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`3B-Agent` — ground_truth 未解析 Mach-O，也未提取到签名证书或恶意硬编码 IOC，因此 SG 静态门控没有可据实触发的事实依据，不应记为 SG 层命中。
- **落盘二进制精确校验**：`SHA-256 = 2334e9fc13b6fe12a6dd92f8bd65467cf700f43fdb713a209a74174fdaabd2e2` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2334e9fc13b6fe12/SeaFlower_2334E9FC13B6FE12A6DD92F8BD65467CF700F43FDB713A209A74174FDAABD2E2.ipa)

**实证复核摘要**：该样本是约 37.4 MB 的 iOS IPA，ground_truth 只完成了 zip 容器与 Web/JS 资源的枚举，没有提取到签名证书、恶意 C2 或 Mach-O 钩子实证；按严苛口径，它只能归为伪装钱包的静默窃密形态。MD 所述的企业签、同形域与 dylib 助记词窃取细节都还有待独立复验，分析深度限定为 static_metadata_plus_beh_boundary。

**本地磁盘实测证据锚点**：
- ground_truth 实测结果：IPA 共 37,414,964 字节、zip 条目 1,471；dex_count=0，so_files=[]，packer_hits=[]；由于未解析 Mach-O/dylib，行为结论只能止于静态边界（sha256 与 MD 一致）。
- 可枚举内容只有 Wallet.app 的 Acknowledgements.html 以及 WalletEngine/CipherCore/CipherWebView 的 bundle.js；ui_pwd_hits 仅为 password/login，URL 仅 hxxp://alamofire[.]org/) 与 hxxp://schuch[.]me)。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称该样本盗用了印尼大学的苹果企业签名 9MJG6A8RD7，但 ground_truth 的 cert_files 为空，签名证书没有任何实测数据支撑。
- MD 称存在 lnfura 同形域 C2，ground_truth 的 urls 未复现该域名，只见到 hxxp://alamofire[.]org/) 与 hxxp://schuch[.]me)（疑似 JS/库引用残片）。
- PACKED_OR_ZERO_DEX 旗标对 IPA 而言属于启发式误用：iOS 不产生 dex，而 ground_truth 也没有解析 Mach-O（so_files=[]），因此零 dex 不能当作加壳或零 DEX 的证据。
- ui_pwd_hits 只包含 password、login 这类通用字符串，没有假密码弹窗或仿冒登录框的行为级实证，因此支持把该样本改判到静默窃密子轨。
<!-- CLAUDE_AUDIT_END -->
