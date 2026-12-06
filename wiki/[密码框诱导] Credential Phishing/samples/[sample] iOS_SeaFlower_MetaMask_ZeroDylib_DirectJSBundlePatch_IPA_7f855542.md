---
title: "iOS SeaFlower 藏海花木马化 MetaMask v3.0.1 IPA（零注入动态库 + 直接篡改 19.98MB main.jsbundle 源码级后门 + 个人超级签实样）"
type: sample_analysis
track: "密码框诱导"
platform: "iOS"
family: "SeaFlower (Trojanized-MetaMask)"
sha256: "7f8555421a9bc1f6522976d0b9f5cba27de3f9d148e663db4a942b353f5b5418"
archive_sha256: "c86826bcbede0184e9e90d9f0a12279244934e7154d4720d055580955c89fa3e"
first_seen: "2022-07-01"
source_pool: "local_objective_see"
parent_event: "[事件] 仿冒imToken与TokenPocket下载页分发篡改包窃取助记词.md"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7f8555421a9bc1f6\SeaFlower_7F8555421A9BC1F6522976D0B9F5CBA27DE3F9D148E663DB4A942B353F5B5418.ipa"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\SeaFlower.zip"
attack_surface: ["iOS-Trojanized-CryptoWallet-IPA", "iOS-SuperSign-PersonalCert-Abuse", "iOS-ReactNative-JSBundle-Backdoor"]
coercion_mechanisms: ["cloned-metamask-ios-download-lure", "ios-supersign-profile-onboarding"]
evasion_techniques: ["zero-injected-dylib-stealth", "direct-19mb-main-jsbundle-source-patch", "exact-official-bundle-id-io-metamask", "personal-supersign-mhh82bqc38"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# iOS SeaFlower 藏海花木马化 MetaMask v3.0.1 IPA（零注入动态库 + 直接篡改 19.98MB main.jsbundle 源码级后门 + 个人超级签实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `7f8555421a9bc1f6522976d0b9f5cba27de3f9d148e663db4a942b353f5b5418` |
| **原始交付文件名 / 归档** | `SeaFlower/7F8555421A9BC1F6522976D0B9F5CBA27DE3F9D148E663DB4A942B353F5B5418.ipa` |
| **归属家族 / 赛道** | `SeaFlower (Trojanized-MetaMask)` / **密码框诱导**（`iOS`） |
| **首次捕获 / 归档日期** | `2022-07-01`（来源：`local_objective_see`） |
| **实测样本大小** | `13,063,639` 字节 |
| **本地落盘路径（永久留存）** | [SeaFlower_7F8555421A9BC1F6522976D0B9F5CBA27DE3F9D148E663DB4A942B353F5B5418.ipa](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/7f8555421a9bc1f6/SeaFlower_7F8555421A9BC1F6522976D0B9F5CBA27DE3F9D148E663DB4A942B353F5B5418.ipa) |
| **本地归档路径** | [SeaFlower.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/SeaFlower.zip) |
| **父级事件档案** | [[[事件] 仿冒imToken与TokenPocket下载页分发篡改包窃取助记词]] |

## 2. 核心发现摘要

Objective-See **`SeaFlower`（藏海花）** 第三款完整 iOS `.ipa` 实样——12.76 MB 木马化 **`MetaMask` v3.0.1**（`7f855542`）。与前两款（`TokenPocket` `46002ac5` 与 `Coinbase Wallet` `2334e9fc`）依赖外挂 `libsubstrate.dylib`/`lib*Dylib.dylib` 钩子截然不同，本样本**零外挂动态库（`dylibs=[]`）**且完整沿用官方 `CFBundleIdentifier = io.metamask.MetaMask`，改为**直接反编译篡改 19.98 MB React Native 核心逻辑文件 `Payload/MetaMask.app/main.jsbundle`**（实测直接命中 `mnemonic`、`seedPhrase`、`privateKey`、`keystore`、`importWallet` 与 `backdoor` 标识符），再通过个人开发者 **`TeamName = qi ma`、`TeamID = MHH82BQC38`、`AppID = amAFKNZ3`** 超级签重打包分发！

## 3. 逆向与静态结构实证

- 零 Dylib 高隐蔽源码级篡改：`Frameworks/` 中完全不出现 `libsubstrate.dylib` 或 `libcycript.dylib`（绕过仅查外挂越狱注入库的检测器），转而将窃密逻辑直接编入 19.98 MB 的 `main.jsbundle` React Native 业务包。
- 三样本全覆盖 SeaFlower 技术光谱：对比 `TokenPocket`（SuperSign + `libpocketDylib`）、`Coinbase Wallet`（盗用印尼高校企业签 + `Wallet\u200b` + `libWalletDylib`）与本例 `MetaMask`（个人签 `MHH82BQC38` + 官方 BundleID + 零 Dylib 直改 `main.jsbundle`），完整呈现 iOS 木马化钱包的两大签名逃逸与两大代码篡改流派。

## 4. 完整诱导与攻击链还原

仿冒 MetaMask 下载页通过描述文件收集受害者 iPhone UDID -> 用个人开发者 `MHH82BQC38` 自动签名下发篡改 `main.jsbundle` 的假 MetaMask -> 用户输入 12 词助记词或导入私钥瞬间被内置 JS 逻辑外传盗币。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`iOS-Trojanized-CryptoWallet-IPA`, `iOS-SuperSign-PersonalCert-Abuse`, `iOS-ReactNative-JSBundle-Backdoor`
- **诱导心理机制**：`cloned-metamask-ios-download-lure`, `ios-supersign-profile-onboarding`
- **对抗逃逸特征**：`zero-injected-dylib-stealth`, `direct-19mb-main-jsbundle-source-patch`, `exact-official-bundle-id-io-metamask`, `personal-supersign-mhh82bqc38`
- **分层落地判定**：`SG` 针对声明官方包名 `io.metamask.MetaMask` 却非 ConsenSys 官方签发（而是个人 `TeamName = qi ma`）的 `.ipa` 一票否决（彻底免疫零 Dylib 源码直改）；`page-tagger` 与 `3B-Agent` 重点拦截诱导 iOS 安装 UDID 描述文件的假钱包官网。
