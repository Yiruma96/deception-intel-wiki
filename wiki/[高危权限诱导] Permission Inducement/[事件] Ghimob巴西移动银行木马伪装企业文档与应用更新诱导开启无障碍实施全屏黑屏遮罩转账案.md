---
title: "[事件] Ghimob巴西移动银行木马伪装企业文档与应用更新诱导开启无障碍实施全屏黑屏遮罩转账案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "巴西与拉美"
date: "2020-11"
hop: "Hop-83B"
ui_self_check: "受害者在点击伪装企业合同在线文档或热门消息应用更新包后的系统设置跳转界面时，被在线文档组件需要开启辅助功能以正常渲染内容的提示话术欺骗，手动授予了无障碍服务权限。"
---

# [事件] Ghimob巴西移动银行木马伪装企业文档与应用更新诱导开启无障碍实施全屏黑屏遮罩转账案

## 0. §四.4 界面诱骗一句话自检
> 受害者在点击伪装企业合同在线文档或热门消息应用更新包后的系统设置跳转界面时，被在线文档组件需要开启辅助功能以正常渲染内容的提示话术欺骗，手动授予了无障碍服务权限。

## 1. 事件摘要与核心载体
巴西银行木马Ghimob伪装企业文档与应用更新包，诱导开启无障碍服务窃取锁屏图案，并投射全屏黑屏遮罩在后台静默操控网银与金融应用转账。

## 2. 端侧交互行为链（4 阶段）
1. 催款合同邮件与聊天链接向安卓终端投递伪装在线文档的下载器 → 2. 弹窗仿冒办公文档组件请求并跳转系统设置诱导开启无障碍服务 → 3. 记录手势锁屏图案备用于远程解锁并强行退回设置页面阻止卸载 → 4. 投射全屏黑色遮罩或网页蒙版掩护后台自动化操控金融应用盗转

## 3. 权威披露原话与界面诱骗信号
> If those previous checks are passed, the user is then presented with the default Android accessibility window, as the malware heavily relies on accessibility to work.

## 4. 3B Agent 端侧防御与检测要点
端侧安全引擎需检测全屏不透明遮罩层下无障碍服务后台模拟点击金融界面的背离行为，立即冻结交易并告警。

## 5. 权威一手信源
- [Ghimob: a Tetrade threat actor moves to infect mobile devices - Kaspersky Securelist](https://securelist.com/ghimob-tetrade-threat-mobile-devices/99228/)
