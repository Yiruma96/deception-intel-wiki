---
title: "[事件] Zombinder暗网捆绑服务注入合法安卓应用借会话式插件更新绕过受限设置并骗取无障碍权限案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲与北美及澳洲"
date: "2023-12"
hop: "Hop-83B"
ui_self_check: "受害者在正常使用伪装官方渠道下载的离线地图或影音工具界面时，被当前应用需要安装缺失插件并按步骤开启设置开关的不可取消会话式弹窗话术欺骗，绕过安卓受限设置锁并手动授予了未知来源子包安装与无障碍服务高危权限。"
---

# [事件] Zombinder暗网捆绑服务注入合法安卓应用借会话式插件更新绕过受限设置并骗取无障碍权限案

## 0. §四.4 界面诱骗一句话自检
> 受害者在正常使用伪装官方渠道下载的离线地图或影音工具界面时，被当前应用需要安装缺失插件并按步骤开启设置开关的不可取消会话式弹窗话术欺骗，绕过安卓受限设置锁并手动授予了未知来源子包安装与无障碍服务高危权限。

## 1. 事件摘要与核心载体
暗网捆绑服务Zombinder将银行木马注入离线地图等合法安卓应用，运行时弹出缺失插件会话式安装提示绕过安卓受限设置锁，进而诱导开启无障碍权限接管网银。

## 2. 端侧交互行为链（4 阶段）
1. 恶意广告引流下载捆绑木马但功能完好的合法安卓应用 → 2. 运行中弹出不可取消的缺失插件安装提示并调用会话式包安装接口 → 3. 规避安卓受限设置门禁释放银行木马并诱导开启无障碍服务 → 4. 木马利用无障碍引擎实施键盘记录与覆盖层钓鱼接管网银账户

## 3. 权威披露原话与界面诱骗信号
> This app requires the plugin app to be installed. Please, confirm the installation by the following steps: press Settings -> enable the toggle button -> press Install

## 4. 3B Agent 端侧防御与检测要点
端侧检测智能体应审计第三方应用的会话式包安装行为，并对非商店来源子载荷申请无障碍服务实施阻断告警。

## 5. 权威一手信源
- [Zombinder: new obfuscation service used by Ermac, now distributed next to desktop stealers - Threat Fabric](https://www.threatfabric.com/blogs/zombinder-ermac-and-desktop-stealers)
