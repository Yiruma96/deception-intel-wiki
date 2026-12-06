---
title: "[事件] HeadCalls韩国语音钓鱼木马仿冒消保院与普惠金融诱开无障碍强设双向呼叫转移并用HEADSETHOOK无权限强挂核实电话案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "韩国"
date: "2025-11"
hop: "Hop-103A"
ui_self_check: "韩国受害者访问高仿韩国消费者院或庶民金融振兴院网站下载安装应用并开启无障碍后，不仅打给警察局或银行的去电与机构打来的来电均被强制双向转接给骗子，即便未授予通话权限木马也能模拟耳机挂机键（HEADSETHOOK）瞬间掐断真实核实电话。"
---

# [事件] HeadCalls韩国语音钓鱼木马仿冒消保院与普惠金融诱开无障碍强设双向呼叫转移并用HEADSETHOOK无权限强挂核实电话案

## 0. §四.4 界面诱骗一句话自检
> 韩国受害者访问高仿韩国消费者院或庶民金融振兴院网站下载安装应用并开启无障碍后，不仅打给警察局或银行的去电与机构打来的来电均被强制双向转接给骗子，即便未授予通话权限木马也能模拟耳机挂机键（HEADSETHOOK）瞬间掐断真实核实电话。

## 1. 事件摘要与核心载体
S2W威胁情报中心TALON团队深度披露针对韩国本土移动金融用户的语音钓鱼双组件木马`HeadCalls Loader`与`HeadCalls`：诈骗集团搭建像素级仿冒韩国消费者院（Korea Consumer Agency）、庶民金融振兴院及多家持牌金融机构的网页诱导受害者侧载`HeadCalls Loader`；Loader首屏加载本地`asset/web/index.html`欺骗视图并诱导开启Android无障碍服务，随即零交互静默释放安装核心包`HeadCalls`、自动代点授予全套敏感权限；`HeadCalls`经Socket实时接收转发号码执行**双向强制呼叫转移**（受害者拨往公检法/银行或机构回拨均被劫持），且当部分机型通话控制权限未获批时，创新滥用模拟有线耳机按键事件`HEADSETHOOK`强行挂断真实通话并切入伪造来电界面。

## 2. 端侧交互行为链（4 阶段）
1. 架设高仿韩国消费者院、庶民金融振兴院与金融机构的移动钓鱼门户诱导下载`HeadCalls Loader` → 2. 首屏渲染内置WebView业务页面麻痹用户，诱导开启无障碍服务后后台静默安装子包`HeadCalls`并代点全部权限框 → 3. 通过Socket实时拉取诈骗坐席号码，配置强制双向呼叫转移劫持受害者与金融机构/调查机关的双向语音核验 → 4. 在通话管理权限受阻的降级场景下触发`KEYCODE_HEADSETHOOK`耳机挂断事件强行掐断真实电话并叠加虚假通话界面

## 3. 权威披露原话与界面诱骗信号
> S2W TALON技术报告指出，仿冒韩国消费者院等公共金融机构的HeadCalls Loader滥用无障碍服务免交互安装子包并审批权限，通过Socket下发号码实施收发双向强制呼叫转移，且在未获通话权限时利用HEADSETHOOK事件强行挂断真实通话。

## 4. 3B Agent 端侧防御与检测要点
在端侧page-tagger拦截仿冒公共消保与普惠金融机构的APK侧载页，并在HSDR层严密监控无障碍母包静默安装子APK、异常注入`KEYCODE_HEADSETHOOK`媒体挂断事件及动态配置双向呼叫转移的组合劫持行为。

## 5. 权威一手信源
- [Detailed Analysis of HeadCalls: Impersonation of Korean Public and Financial Institutions & HEADSETHOOK Call Hijacking - S2W TALON](https://s2w.inc/en/resources/962)
