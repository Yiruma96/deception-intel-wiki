---
title: "[事件] APKPure逾半数代理风险应用暗嵌商业住宅代理SDK的3365款安卓样本静态图核归因研究"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-04"
hop: "Hop-114A"
ui_self_check: "用户从第三方应用市场下载日常免费工具或代理类APK并同意基础联网权限后，应用内嵌的商业代理SDK即在后台将手机静默转化为第三方流量转发节点。"
---

# [事件] APKPure逾半数代理风险应用暗嵌商业住宅代理SDK的3365款安卓样本静态图核归因研究

## 0. §四.4 界面诱骗一句话自检
> 用户从第三方应用市场下载日常免费工具或代理类APK并同意基础联网权限后，应用内嵌的商业代理SDK即在后台将手机静默转化为第三方流量转发节点。

## 1. 事件摘要与核心载体
学术论文《Static Attribution of Android Residential Proxy Malware Using Graph Kernels》构建了覆盖四大商业住宅代理网络、共3,365款Android代理应用（Proxyware）的标注语料库，采用控制流图与函数调用图的Weisfeiler-Lehman图核融合二进制能力特征实现宏平均F1达0.985的家族静态归因并自动生成可解释YARA规则；实证调查进一步发现，在扩展数据集中仍有51.4%仍在APKPure等第三方市场公开分发的APK包含嵌入式代理SDK代码，且23个开发者账号跨多款应用持续打包代理组件，反映出代理商与开发者间常态化的灰产变现分成链。

## 2. 端侧交互行为链（4 阶段）
1. 开发者在常规免费工具或VPN类APK中秘密集成商业住宅代理SDK并上架第三方市场 → 2. 用户下载安装应用并在不透明的隐私条款或默认联网授权下启动使用 → 3. 内嵌代理SDK在后台绕过用户感知建立远端隧道并中继未知第三方网络请求 → 4. 终端被持续用于广告欺诈、凭据滥用或地理限制绕过且常规卸载前难以察觉

## 3. 权威披露核心信号与界面诱骗机制
> 对3,365款Android代理应用语料库的静态图核归因显示，APKPure上仍有51.4%的同类样本暗藏商业住宅代理SDK，且多名开发者跨应用批量复现该变现模式。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG静态扫描阶段引入控制流图/函数调用图特征与自动YARA规则库，对非声明代理用途却内嵌商业RESIP SDK的第三方市场APK在安装前触发风险拦截。

## 5. 权威一手信源
- [Static Attribution of Android Residential Proxy Malware Using Graph Kernels - arXiv:2604.27302](https://arxiv.org/abs/2604.27302)
