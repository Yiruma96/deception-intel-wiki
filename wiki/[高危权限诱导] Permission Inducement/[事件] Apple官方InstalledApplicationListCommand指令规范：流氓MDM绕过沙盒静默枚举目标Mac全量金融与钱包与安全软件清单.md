---
title: "[事件] Apple官方InstalledApplicationListCommand指令规范：流氓MDM绕过沙盒静默枚举目标Mac全量金融与钱包与安全软件清单"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-151B"
ui_self_check: "Apple开发者官方文档InstalledApplicationListCommand明确MDM服务端可随时向macOS 10.7+与iOS 5.0+拉取整机已安装应用完整列表及指定Bundle Identifier精确查询，构成流氓MDM免触发TCC弹窗精准侦察网银、钱包与EDR的隐蔽通道。"
---

# [事件] Apple官方InstalledApplicationListCommand指令规范：流氓MDM绕过沙盒静默枚举目标Mac全量金融与钱包与安全软件清单

## 0. §四.4 界面诱骗一句话自检
> Apple开发者官方文档InstalledApplicationListCommand明确MDM服务端可随时向macOS 10.7+与iOS 5.0+拉取整机已安装应用完整列表及指定Bundle Identifier精确查询，构成流氓MDM免触发TCC弹窗精准侦察网银、钱包与EDR的隐蔽通道。

## 1. 事件摘要与核心载体
Apple Developer官方《InstalledApplicationListCommand.Command》允许MDM服务端向受管macOS与iOS设备一键查询全部已安装应用的Bundle Identifier、版本号与大小，或通过Identifiers数组精准探测特定目标应用是否安装。不同于普通应用在沙盒或隐私策略下探测他包受限，流氓MDM在诱骗目标注册后，可完全静默地通过InstalledApplicationListCommand摸清受害者Mac上的加密货币桌面钱包（Ledger Live/Exodus/MetaMask）、网银助手、密码管理器（1Password/Bitwarden）及EDR安全软件清单，进而按图索骥精准投递定制钓鱼弹窗或二阶段窃密载荷。

## 2. 端侧交互行为链（4 阶段）
1. 受害者被诱骗安装伪装为办公配置或加速器的流氓MDM描述文件 → 2. 攻击者后台立即下发InstalledApplicationListCommand，全程无界面提示地回传受害者Mac完整已装应用清单 → 3. 攻击者依据清单识别出目标装有特定加密货币钱包或企业VPN客户端，针对性推送高仿更新弹窗或专用窃密载荷 → 4. 端侧防线需在MDM描述文件安装前即告知其包含“查询全部已安装应用与设备信息”隐私侦察权并阻断非信任MDM

## 3. 权威披露核心信号与界面诱骗机制
> InstalledApplicationListCommand使流氓MDM得以零交互静默枚举受害者Mac全量钱包、网银与安全软件清单，为精准定向投毒提供侦察坐标。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应在阻断未知MDM描述文件时显式揭示其AccessRights包含的应用清单查询与隐私侦察权限，防止个人设备信息静默外泄。

## 5. 权威一手信源
- [InstalledApplicationListCommand.Command | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/installedapplicationlistcommand/command-data.dictionary)
