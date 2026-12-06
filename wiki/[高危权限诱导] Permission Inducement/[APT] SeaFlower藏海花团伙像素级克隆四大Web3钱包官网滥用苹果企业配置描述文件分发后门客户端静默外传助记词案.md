---
title: "[APT] SeaFlower藏海花团伙像素级克隆四大Web3钱包官网滥用苹果企业配置描述文件分发后门客户端静默外传助记词案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "亚太与全球中文搜索引擎Web3用户"
date: "2022-06"
hop: "Hop-104B"
ui_self_check: "Web3用户在中文搜索引擎点击高仿MetaMask、imToken、TokenPocket或Coinbase Wallet官网下载安装客户端并按提示在系统设置信任企业配置描述文件（Provisioning Profile）后，创建或导入钱包瞬间助记词与余额即被植入React Native字节码与Obj-C底层钩子的后门发往高仿Infura域名。"
---

# [APT] SeaFlower藏海花团伙像素级克隆四大Web3钱包官网滥用苹果企业配置描述文件分发后门客户端静默外传助记词案

## 0. §四.4 界面诱骗一句话自检
> Web3用户在中文搜索引擎点击高仿MetaMask、imToken、TokenPocket或Coinbase Wallet官网下载安装客户端并按提示在系统设置信任企业配置描述文件（Provisioning Profile）后，创建或导入钱包瞬间助记词与余额即被植入React Native字节码与Obj-C底层钩子的后门发往高仿Infura域名。

## 1. 事件摘要与核心载体
Confiant安全研究员Taha Karim在Objective-See揭露技术复杂度仅次于朝鲜Lazarus集团的高阶Web3供应链与重打包攻击集群`SeaFlower`（藏海花）：攻击者针对中文搜索引擎优化架设像素级复刻的`MetaMask`、`Coinbase Wallet`、`TokenPocket`与`imToken`（如`appim[.]xyz`）克隆官网，配套搭建完整的苹果**企业签名与配置描述文件（Provisioning Profiles）分发基础设施**诱导iOS/macOS及Android用户绕过官方商店侧载并手动信任企业级证书；重打包客户端在界面交互上与正版钱包完全无异，但在底层同时植入“后门中的后门”——既篡改React Native `main.jsbundle`中的`_initFromMnemonic`/`writeFile`逻辑，又挂钩Objective-C原生方法`dataWithContentsOfFile:options:error`解密RSA隐藏模块，将受害者输入的助记词经HTTPS悄悄发往高仿基础设施域名`trx.lnfura[.]org`或`metanask[.]cc`。

## 2. 端侧交互行为链（4 阶段）
1. 通过搜索引擎投毒将Web3用户引流至像素级克隆的MetaMask、imToken、TokenPocket与Coinbase Wallet假官网 → 2. 利用自建苹果Provisioning Profile配置描述文件与企业签名基础设施诱导苹果端用户手动信任证书安装（同步提供Android重打包APK） → 3. 用户在外观功能100%正常的假钱包界面输入或生成12/24词助记词，触发`main.jsbundle`与Obj-C双层嵌入式后门钩子 → 4. 恶意模块解密隐藏上传函数，将明文助记词、钱包地址与资产余额经HTTPS静默外传至高仿节点域名`trx.lnfura[.]org`等待集中收割

## 3. 权威披露原话与界面诱骗信号
> Objective-See与Confiant联合披露，SeaFlower（藏海花）集群架设克隆官网与配套苹果Provisioning Profiles签名分发设施，向iOS与Android用户投递植入React Native与Objective-C双层后门的MetaMask、imToken、TokenPocket及Coinbase Wallet客户端以窃取助记词。

## 4. 3B Agent 端侧防御与检测要点
在page-tagger层严格核验四大头部Web3钱包官方域名并识别利用企业Provisioning Profile（`itms-services://`）在App Store外分发数字货币钱包的高危欺诈页，端侧SG同步校验Web3应用内`main.jsbundle`哈希完整性与同形异义词C2域名（`lnfura`、`metanask`）。

## 5. 权威一手信源
- [SeaFlower: Provisioning Profiles & Dual-Layer Backdoors Targeting Web3 Wallets - Objective-See](https://objective-see.org/blog/blog_0x6F.html)
- [How SeaFlower Installs Backdoors in iOS and Android Web3 Wallets to Exfiltrate Seed Phrases - Confiant](https://blog.confiant.com/p/how-seaflower-installs-backdoors)
