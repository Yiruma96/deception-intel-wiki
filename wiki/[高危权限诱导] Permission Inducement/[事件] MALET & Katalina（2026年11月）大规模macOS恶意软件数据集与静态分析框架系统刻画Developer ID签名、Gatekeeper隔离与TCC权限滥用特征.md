---
title: "[事件] MALET & Katalina（2026年11月）大规模macOS恶意软件数据集与静态分析框架系统刻画Developer ID签名、Gatekeeper隔离与TCC权限滥用特征"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-11"
hop: "Hop-131B"
ui_self_check: "2026年11月底发布的MALET & Katalina大规模macOS恶意软件基准数据集系统汇总了macOS 10.15以来Developer ID签名公证、Gatekeeper隔离属性、XProtect YARA与TCC摄像头/麦克风/隐私权限滥用静态画像。"
---

# [事件] MALET & Katalina（2026年11月）大规模macOS恶意软件数据集与静态分析框架系统刻画Developer ID签名、Gatekeeper隔离与TCC权限滥用特征

## 0. §四.4 界面诱骗一句话自检
> 2026年11月底发布的MALET & Katalina大规模macOS恶意软件基准数据集系统汇总了macOS 10.15以来Developer ID签名公证、Gatekeeper隔离属性、XProtect YARA与TCC摄像头/麦克风/隐私权限滥用静态画像。

## 1. 事件摘要与核心载体
2026年11月28日发布的学术基准研究《MALET & Katalina: A Large-Scale Dataset and Static Analysis of macOS Malware》构建了大规模macOS恶意软件公开研究数据集与自动化静态剖析流水线，围绕自macOS 10.15确立的四大原生安全防线——Developer ID代码签名与Apple公证、Gatekeeper互联网下载隔离属性校验、XProtect内置YARA规则库以及TCC（Transparency, Consent, and Control）摄像头/麦克风与敏感目录授权框架——量化刻画了在野macOS木马与窃密器在分发伪装、绕过公证与诱导TCC授权上的静态结构分布。

## 2. 端侧交互行为链（4 阶段）
1. 在野macOS恶意软件通过App Store外分发渠道向终端投递DMG/PKG或脚本伪装包 → 2. 面对Developer ID签名、Apple公证与Gatekeeper隔离检查，采用盗用证书、去隔离指令或无文件脚本规避静态拦截 → 3. 落地后针对TCC保护的摄像头、麦克风、桌面与钥匙串等高敏资源发起弹窗诱导或权限继承 → 4. 依托MALET & Katalina大规模静态画像特征可提前识别高危签名/权限声明组合

## 3. 权威披露核心信号与界面诱骗机制
> 2026年11月发布的MALET & Katalina大规模macOS基准研究围绕Developer ID公证、Gatekeeper隔离、XProtect与TCC四层防线系统刻画了macOS恶意软件静态画像。

## 4. 3B Agent 端侧防御与检测要点
端侧SG可对照MALET & Katalina静态特征基线，在安装前即针对异常Info.plist隐私描述文案（NSCameraUsageDescription等）、缺失公证与高危Entitlements组合输出前置拦截。

## 5. 权威一手信源
- [MALET & Katalina: A Large-Scale Dataset and Static Analysis of macOS Malware - ResearchGate](https://www.researchgate.net/publication/418317015_MALET_Katalina_A_Large-Scale_Dataset_and_Static_Analysis_of_macOS_Malware)
