---
title: "[事件] 高仿7-Zip与Foxit阅读器官方下载站点诱导办公用户运行木马安装程序案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-02"
hop: "Hop-79B"
ui_self_check: "办公与个人装机用户在高仿7-Zip压缩工具及Foxit阅读器下载页面被高度逼真的官方版本号与下载按钮诱导下载执行植入后台恶意服务的捆绑安装包。"
---

# [事件] 高仿7-Zip与Foxit阅读器官方下载站点诱导办公用户运行木马安装程序案

## 0. §四.4 界面诱骗一句话自检
> 办公与个人装机用户在高仿7-Zip压缩工具及Foxit阅读器下载页面被高度逼真的官方版本号与下载按钮诱导下载执行植入后台恶意服务的捆绑安装包。

## 1. 事件摘要与核心载体
攻击者运营高仿7-Zip压缩软件与Foxit阅读器下载站点，展示真实版本信息欺骗办公人员点击下载附带吊销签名的木马化安装程序，在正常部署办公软件的同时静默写入系统级恶意代理与窃密组件。

## 2. 端侧交互行为链（4 阶段）
1. 通过教程外链与欺骗性站点展示高仿压缩及阅读工具官网界面 → 2. 按钮伪装指向官方源实则重定向下发捆绑木马安装包 → 3. 用户手动运行安装程序正常释放软件主界面降低警觉 → 4. 后台篡改防火墙规则并注册系统级持久化服务驻留设备

## 3. 权威披露原话与界面诱骗信号
> A trojanized installer masquerading as legitimate software

## 4. 3B Agent 端侧防御与检测要点
比对常用办公工具下载页面的展示品牌与真实文件分发源域名，拦截非官方签名安装程序向系统目录写入隐藏服务及篡改防火墙规则。

## 5. 权威一手信源
- [Malwarebytes - Fake 7-Zip downloads are turning home PCs into proxy nodes](https://www.malwarebytes.com/blog/threat-intel/2026/02/fake-7-zip-downloads-are-turning-home-pcs-into-proxy-nodes)
- [Malwarebytes - Deceptive download sites show a real link then send you somewhere else](https://www.malwarebytes.com/blog/threat-intel/2026/08/41-deceptive-download-sites-show-a-real-link-then-send-you-somewhere-else)
