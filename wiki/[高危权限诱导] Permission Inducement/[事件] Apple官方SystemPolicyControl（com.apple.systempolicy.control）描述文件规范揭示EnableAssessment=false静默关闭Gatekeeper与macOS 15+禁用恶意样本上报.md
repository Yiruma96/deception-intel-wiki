---
title: "[事件] Apple官方SystemPolicyControl（com.apple.systempolicy.control）描述文件规范揭示EnableAssessment=false静默关闭Gatekeeper与macOS 15+禁用恶意样本上报"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-136B"
ui_self_check: "Apple官方MDM规范明确com.apple.systempolicy.control描述文件支持手动安装（Allow manual install: macOS），配置EnableAssessment=false即可直接关闭Gatekeeper，macOS 15+还新增EnableXProtectMalwareUpload=false抑制恶意软件上报提示。"
---

# [事件] Apple官方SystemPolicyControl（com.apple.systempolicy.control）描述文件规范揭示EnableAssessment=false静默关闭Gatekeeper与macOS 15+禁用恶意样本上报

## 0. §四.4 界面诱骗一句话自检
> Apple官方MDM规范明确com.apple.systempolicy.control描述文件支持手动安装（Allow manual install: macOS），配置EnableAssessment=false即可直接关闭Gatekeeper，macOS 15+还新增EnableXProtectMalwareUpload=false抑制恶意软件上报提示。

## 1. 事件摘要与核心载体
Apple Developer官方设备管理规范《SystemPolicyControl》（PayloadType: com.apple.systempolicy.control）完整披露了通过.mobileconfig配置描述文件直接操控macOS Gatekeeper与XProtect策略的底层键值：其中EnableAssessment设为false将彻底关闭Gatekeeper应用启动评估检查，AllowIdentifiedDevelopers控制是否仅限App Store或包含已识别开发者，且自macOS 15起新增EnableXProtectMalwareUpload键（设为false可阻止Gatekeeper在拦截恶意软件时向用户弹出上传样本至Apple的提示）；更关键的是该Payload标注“Allow manual install: macOS”，意味着攻击者一旦诱骗用户手动双击并确认安装恶意.mobileconfig，即可绕开命令行限制直接从策略层瓦解Gatekeeper防线。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者将包含PayloadType为com.apple.systempolicy.control且EnableAssessment=false的XML配置打包为伪装“系统证书/网络加速”的.mobileconfig文件 → 2. 诱导macOS用户双击下载的描述文件并前往“系统设置→隐私与安全性→描述文件”输入管理员密码手动安装 → 3. 描述文件生效后从策略层静默关闭Gatekeeper评估（并在macOS 15+同步设置EnableXProtectMalwareUpload=false压制告警上报） → 4. 后续投递的任意未签名、未公证恶意载荷均可零弹窗直接运行

## 3. 权威披露核心信号与界面诱骗机制
> Apple官方SystemPolicyControl规范明确com.apple.systempolicy.control支持手动安装且EnableAssessment=false可直接关闭Gatekeeper，macOS 15+还可关闭XProtect样本上报提示。

## 4. 3B Agent 端侧防御与检测要点
端侧SG与3B Agent在用户下载或尝试安装任何外部.mobileconfig文件时必须静态解析其XML键值，一旦检出com.apple.systempolicy.control且EnableAssessment为false立即弹出最高级别阻断警示。

## 5. 权威一手信源
- [SystemPolicyControl (com.apple.systempolicy.control) - Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/systempolicycontrol)
