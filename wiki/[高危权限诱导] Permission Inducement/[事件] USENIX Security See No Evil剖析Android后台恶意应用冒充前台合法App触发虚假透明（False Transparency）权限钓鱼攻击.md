---
title: "[事件] USENIX Security See No Evil剖析Android后台恶意应用冒充前台合法App触发虚假透明（False Transparency）权限钓鱼攻击"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-08"
hop: "Hop-125A"
ui_self_check: "用户正在正常使用微信、相机或地图等前台合法应用时，后台潜伏的恶意应用趁机弹出真实Android系统运行时权限请求窗，利用用户“以为是当前前台App在要权限”的错觉骗取敏感授权。"
---

# [事件] USENIX Security See No Evil剖析Android后台恶意应用冒充前台合法App触发虚假透明（False Transparency）权限钓鱼攻击

## 0. §四.4 界面诱骗一句话自检
> 用户正在正常使用微信、相机或地图等前台合法应用时，后台潜伏的恶意应用趁机弹出真实Android系统运行时权限请求窗，利用用户“以为是当前前台App在要权限”的错觉骗取敏感授权。

## 1. 事件摘要与核心载体
USENIX Security发表经典权限钓鱼研究《See No Evil: Phishing for Permissions with False Transparency》：指出Android运行时权限模型的核心前提是“用户能借当前前台应用上下文做出知情授权决策”，但这一隐含假设可被后台恶意应用轻易打破——攻击者在后台监测受害者打开需要相机、定位或通讯录的合法高频应用（如社交/导航App）瞬间，借机弹出归属于恶意应用自身的真实系统权限弹窗（即“虚假透明”攻击）；由于系统弹窗外观完全合法且出现时机与前台App业务高度契合，受害者极易误信为前台合法应用请求而顺手点“允许”，使后台恶意程序无声收割敏感运行时权限。

## 2. 端侧交互行为链（4 阶段）
1. 恶意应用安装后不急于在自身界面索要高危权限，转入后台静默监测前台运行应用 → 2. 捕捉到用户打开社交、导航或拍照等天然需要定位/相机/通讯录的合法前台应用时机 → 3. 瞬间从后台发起真实Android系统运行时权限请求弹窗，造成“当前前台App正在索权”的虚假透明错觉 → 4. 受害者未细核弹窗内细小应用名称即惯性点击“允许”，将高危权限拱手让给后台木马

## 3. 权威披露核心信号与界面诱骗机制
> 虚假透明（False Transparency）攻击打破Android运行时权限的上下文信任假设，令后台恶意应用得以借合法前台应用时机弹出真实系统授权窗实施权限钓鱼。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应拦截非当前前台顶层应用从后台凭空拉起系统运行时权限请求弹窗的跨上下文越权触发行为，并在弹窗显著位置高亮比对索权包名与当前前台App是否一致。

## 5. 权威一手信源
- [See No Evil: Phishing for Permissions with False Transparency - USENIX Security](https://www.usenix.org/conference/usenixsecurity20/presentation/tuncay)
