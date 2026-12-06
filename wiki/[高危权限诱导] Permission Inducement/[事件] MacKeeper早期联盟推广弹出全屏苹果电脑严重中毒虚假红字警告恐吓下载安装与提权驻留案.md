---
title: "[事件] MacKeeper早期联盟推广弹出全屏苹果电脑严重中毒虚假红字警告恐吓下载安装与提权驻留案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2016-08"
hop: "Hop-86B"
ui_self_check: "受害者浏览网页时突然弹出高仿苹果安全中心全屏红字警告声称检测到多处木马病毒，受恐吓下载安装向导输入系统密码后后台常驻反复弹出虚构风险付费提示。"
---

# [事件] MacKeeper早期联盟推广弹出全屏苹果电脑严重中毒虚假红字警告恐吓下载安装与提权驻留案

## 0. §四.4 界面诱骗一句话自检
> 受害者浏览网页时突然弹出高仿苹果安全中心全屏红字警告声称检测到多处木马病毒，受恐吓下载安装向导输入系统密码后后台常驻反复弹出虚构风险付费提示。

## 1. 事件摘要与核心载体
Malwarebytes等安全机构长期追踪PUP.MacKeeper早期联盟推广恐吓式营销（Scareware）战役：恶意广告将普通Mac用户重定向至仿冒Apple官方安全警告网页，弹出“您的Mac已感染3个病毒需立即清理”倒计时告警，恐吓用户下载安装包并在Installer向导输入管理员密码驻留多个后台守护组件，随后反复弹出虚构系统危急告警诱导高价订阅且极难彻底卸载（曾引发美国集体诉讼和解）。

## 2. 端侧交互行为链（4 阶段）
1. 网页联盟广告重定向弹出高仿Apple官方风格的检测到严重病毒感染全屏红字恐吓弹窗 → 2. 恐吓非技术用户点击立即修复按钮自动下载安装包并在Installer界面输入管理员密码授权 → 3. 向系统写入多个常驻后台助手进程与浏览器插件监控系统状态且阻碍常规拖拽卸载 → 4. 界面周期性弹出虚构高危系统异常与隐私泄露红字警告施压用户绑定信用卡购买付费清理服务

## 3. 权威披露原话与界面诱骗信号
> PUP.MacKeeper uses aggressive scareware advertising to get installed on Mac systems, plastering websites with fake virus-alert popups that told ordinary Mac users their computers were infected to frighten people into installing and buying.

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger实时识别拦截网页端仿冒Apple官方安全告警的Scareware恐吓弹窗，并对恐吓引流落地的捆绑清理安装器弹出端侧风险提示。

## 5. 权威一手信源
- [PUP.MacKeeper Malwarebytes Threat Detection Alert](https://www.malwarebytes.com/blog/detections/pup-mackeeper)
- [MacKeeper Scareware History and Class-Action Settlement Analysis](https://www.theodorehq.com/shiny/blog/is-mackeeper-scam)
