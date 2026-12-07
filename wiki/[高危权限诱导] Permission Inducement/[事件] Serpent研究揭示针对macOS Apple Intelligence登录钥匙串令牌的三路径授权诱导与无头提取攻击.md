---
title: "[事件] Serpent研究揭示针对macOS Apple Intelligence登录钥匙串令牌的三路径授权诱导与无头提取攻击"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-04"
hop: "Hop-117B"
ui_self_check: "攻击者在macOS终端针对存储于login钥匙串的Apple Intelligence认证令牌（TGT/OTT），可借普通用户难以看懂系统钥匙串弹窗的心理直接诱点“始终允许”，或弹高仿密码框套取口令后经/usr/bin/security无头静默提取。"
---

# [事件] Serpent研究揭示针对macOS Apple Intelligence登录钥匙串令牌的三路径授权诱导与无头提取攻击

## 0. §四.4 界面诱骗一句话自检
> 攻击者在macOS终端针对存储于login钥匙串的Apple Intelligence认证令牌（TGT/OTT），可借普通用户难以看懂系统钥匙串弹窗的心理直接诱点“始终允许”，或弹高仿密码框套取口令后经/usr/bin/security无头静默提取。

## 1. 事件摘要与核心载体
学术论文《Too Private to Tell: Practical Token Theft Attacks on Apple Intelligence》（arXiv:2604.15637，2026年4月）提出针对Apple Intelligence认证流程的规模化令牌窃取攻击Serpent：研究定位Apple Intelligence核心令牌（TGT/OTT）存储于macOS登录钥匙串（login keychain），并系统实证了三条端侧授权突破路径——（1）“直接弹窗诱导（Just Ask in Plain）”：利用开发者可自定义App名称与普通用户看不懂专业服务名且社区攻略普遍建议输入开机密码点击“允许/始终允许”的习惯直接骗取钥匙串授权；（2）“高仿认证弹窗（Fake Prompt）”：效仿AMOS等在野窃密木马弹出看似无害的假密码框套取钥匙串口令，随即调用/usr/bin/security无头静默导出令牌；（3）结合钥匙串绕过漏洞实现零感知后台提取。

## 2. 端侧交互行为链（4 阶段）
1. 恶意程序以看似良性的自定义应用名落地macOS终端并定位login钥匙串中的Apple Intelligence令牌 → 2. 选择直接触发系统钥匙串授权弹窗利用用户习惯点击“始终允许”，或弹出高仿无害密码框骗取登录口令 → 3. 骗密后在后台调用/usr/bin/security无头命令行静默解锁并提取TGT/OTT认证令牌 → 4. 借窃得令牌冒充受害者访问Apple Intelligence关联隐私服务并具备跨Apple生态大规模复用能力

## 3. 权威披露核心信号与界面诱骗机制
> Serpent实证macOS钥匙串弹窗晦涩度易诱使用户点击“始终允许”，而高仿密码框配合/usr/bin/security无头提取则可稳定窃取login钥匙串中的Apple Intelligence令牌。

## 4. 3B Agent 端侧防御与检测要点
由HSDR与3B Agent在系统钥匙串弹窗涉及Apple Intelligence等高敏系统服务名时提供通俗风险解读并拦截“始终允许”误点，同时监控非授权进程调用/usr/bin/security批量导出钥匙串令牌。

## 5. 权威一手信源
- [Too Private to Tell: Practical Token Theft Attacks on Apple Intelligence - arXiv:2604.15637](https://arxiv.org/html/2604.15637v1)
