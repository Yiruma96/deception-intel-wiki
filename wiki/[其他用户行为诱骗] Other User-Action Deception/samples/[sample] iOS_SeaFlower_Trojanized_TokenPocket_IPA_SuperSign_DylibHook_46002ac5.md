---
title: "iOS SeaFlower 藏海花木马化 TokenPocket 钱包 IPA（38MB 完整包 + 超级签 SuperSign GNY64NUGXC + libpocketDylib 助记词窃取实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: iOS
family: "SeaFlower (Trojanized-TokenPocket)"
sha256: 46002ac5a0caaa2617371bddbdbc7eca74cd9cb48878da0d3218a78d5be7a53a
archive_sha256: "c86826bcbede0184e9e90d9f0a12279244934e7154d4720d055580955c89fa3e"
first_seen: "2022-07-01"
source_pool: local_objective_see
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\46002ac5a0caaa26\\SeaFlower_46002AC5A0CAAA2617371BDDBDBC7ECA74CD9CB48878DA0D3218A78D5BE7A53A.ipa"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\SeaFlower.zip"
attack_surface: ["ios-sideload-wallet-bundle", "js-wallet-runtime"]
coercion_mechanisms: ["cloned-wallet-download-page", "sideload-trust-coaching"]
evasion_techniques: ["genuine-wallet-resource-clone", "re-signed-sideload"]
solvable_layers: ["page-tagger", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# iOS SeaFlower 藏海花木马化 TokenPocket 钱包 IPA（38MB 完整包 + 超级签 SuperSign GNY64NUGXC + libpocketDylib 助记词窃取实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `46002ac5a0caaa2617371bddbdbc7eca74cd9cb48878da0d3218a78d5be7a53a` |
| **原始交付文件名 / 归档** | `SeaFlower/46002AC5A0CAAA2617371BDDBDBC7ECA74CD9CB48878DA0D3218A78D5BE7A53A.ipa` |
| **归属家族 / 赛道** | `SeaFlower (Trojanized-TokenPocket)` / **密码框诱导**（`iOS`） |
| **首次捕获 / 归档日期** | `2022-07-01`（来源：`local_objective_see`） |
| **实测样本大小** | `38,930,399` 字节 |
| **本地落盘路径（永久留存）** | [SeaFlower_46002AC5A0CAAA2617371BDDBDBC7ECA74CD9CB48878DA0D3218A78D5BE7A53A.ipa](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/46002ac5a0caaa26/SeaFlower_46002AC5A0CAAA2617371BDDBDBC7ECA74CD9CB48878DA0D3218A78D5BE7A53A.ipa) |
| **本地归档路径** | [SeaFlower.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/SeaFlower.zip) |
| **父级事件档案** | [[[事件] 仿冒imToken与TokenPocket下载页分发篡改包窃取助记词]] |

## 2. 核心发现摘要

Objective-See 实收的 **`SeaFlower`（藏海花）** 完整 **38.02 MB iOS `.ipa`** 木马化加密钱包实样（`46002ac5`，全库首例完整 iOS `.ipa` 二进制剖析，内部含 1,501 个完整正版 `TokenPocket` v1.7.0 资源文件，`CFBundleIdentifier=tokenp.pocket`）。深度解剖 `Payload/pocket.app` 一次揭开两大核心铁证：（1）攻击者在 `Frameworks/` 中直接注入 **`libsubstrate.dylib`、`libcycript.dylib` 与恶意钩子库 `libpocketDylib.dylib`**，用于在受害者创建或导入助记词/私钥的瞬间静默外传；（2）`embedded.mobileprovision` 暴露其采用地下灰产 **iOS 超级签（SuperSign）** 体系签发——**`TeamName = hang Bai`、`TeamID = GNY64NUGXC`、`AppID = supersign1646302477217`**，借个人/超级签描述文件绕过 App Store 审核直接落地普通未越狱 iPhone！

## 3. 逆向与静态结构实证

- 地下 iOS 超级签（SuperSign）铁证：解析 `embedded.mobileprovision` 直接提取 **`TeamName = hang Bai`**、**`TeamID = GNY64NUGXC`**、**`AppID = supersign1646302477217`**（时间戳 `1646302477` 对应 2022-03），彻底证实黑产借自动化超级签平台按目标设备 UDID 动态重签并绕过 App Store 审核。
- 运行时 Dylib Hook 窃取助记词：在 1,501 个完整正版 TokenPocket 资源（`TPAppStore` v1.7.0）中精准植入 `Frameworks/libsubstrate.dylib`、`libcycript.dylib` 与自定义钩子 `libpocketDylib.dylib`，受害者体验与官方钱包 100% 一致，输入助记词即被无感盗走。
- 跨端加密钱包钓鱼实证补齐：与 Android 端假钱包 APK 及 macOS 端 `Ledger Live`/`Trezor Suite`/`CloudChat` 形成 **iOS + Android + macOS 三端木马化钱包完整实证矩阵**。

## 4. 完整诱导与攻击链还原

通过百度/Google 假官网或 Telegram 群诱导 iOS 用户安装描述文件获取 UDID -> 超级签后台自动用 `GNY64NUGXC` 重签带 `libpocketDylib.dylib` 的假 `TokenPocket.ipa` 下发安装 -> 受害者正常创建/导入助记词 -> 钩子动态库瞬间截取助记词与交易密码回传洗空链上资产。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`iOS-Trojanized-CryptoWallet-IPA`, `iOS-SuperSign-PersonalCert-Abuse`, `iOS-Dylib-SeedPhrase-Stealer`
- **诱导心理机制**：`cloned-tokenpocket-website-sideload`, `ios-trust-developer-profile-coaching`
- **对抗逃逸特征**：`ios-supersign-graymarket-resigning`, `substrate-cycript-dylib-injection`, `complete-1501-member-genuine-wallet-clone`
- **分层落地判定**：`SG` 针对 iOS 侧载 `.ipa` 检查 `embedded.mobileprovision` 含 `supersign*` AppID 或个人 `TeamID` 却冒充 `TokenPocket`/`MetaMask`/`imToken`，且 `Frameworks/` 非法夹带 `libsubstrate.dylib`/`libcycript.dylib` 直接 100% 判黑；`page-tagger` 识别网页端诱导下载 `.mobileconfig` 获取 UDID 与“设置->VPN与设备管理->信任开发者”的分步图文引导；`HSDR` 与 `3B-Agent` 联合阻断非 App Store 渠道的金融/钱包应用安装。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`page-tagger, 3B-Agent` — IPA 的包结构可枚举，内含明文 JS 与 HTML 资源；但 ground_truth 未列出 dylib、Framework 或证书条目，缺少恶意载荷的静态证据，因此不能盲目把该样本标记为 SG 可解。
- **落盘二进制精确校验**：`SHA-256 = 46002ac5a0caaa2617371bddbdbc7eca74cd9cb48878da0d3218a78d5be7a53a` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/46002ac5a0caaa26/SeaFlower_46002AC5A0CAAA2617371BDDBDBC7ECA74CD9CB48878DA0D3218A78D5BE7A53A.ipa)

**实证复核摘要**：这是一个 38.9 MB、1501 条目的 iOS 钱包 IPA，包结构与资源克隆特征与 MD 所述一致，但实测未检出 MD 声称的注入 dylib 与超级签证书，因此只能在包结构与明文资源边界内作出判定。该样本属于木马化钱包静默窃取，未见假密码弹窗等 UI 证据，归类应下调为 silent_infostealer_dropper。

**本地磁盘实测证据锚点**：
- 实测为 38.9 MB 的 IPA，共 1501 个条目，sha256 与 MD 一致，dex/so 计数均为 0（iOS 包无 dex，属正常）；包内随附 jingtum-lib.js、eosjs-api.min.js、polkadot.js 等钱包库资源
- ui_pwd_hits 仅命中 password、signin、credential；URL 集合为 feross[.]org、stackoverflow[.]com 等库源码注释地址，未见真实窃密回传端点

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称存在 libpocketDylib 注入与超级签证书，但实测的 so_files、cert_files、manifest_permissions 全部为空，未见任何 dylib 或签名产物条目
- MD 声称拦截助记词窃取，但实测只命中通用的 password、signin、credential 词，URL 全部是 JS 库源码注释中的地址，没有出现真实 C2 域名或窃密实现
<!-- CLAUDE_AUDIT_END -->
