---
title: "[事件] SearchMarquis与SearchBaron借假插件更新向导植入macOS配置描述文件灰化锁死浏览器主页案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-04"
hop: "Hop-86B"
ui_self_check: "受害者运行伪造Flash更新向导后，系统设置新增未知配置描述文件且Safari与Chrome主页和默认搜索引擎选项呈灰化企业受管锁死状态。"
---

# [事件] SearchMarquis与SearchBaron借假插件更新向导植入macOS配置描述文件灰化锁死浏览器主页案

## 0. §四.4 界面诱骗一句话自检
> 受害者运行伪造Flash更新向导后，系统设置新增未知配置描述文件且Safari与Chrome主页和默认搜索引擎选项呈灰化企业受管锁死状态。

## 1. 事件摘要与核心载体
SearchMarquis与SearchBaron浏览器劫持家族利用网页假插件过期弹窗诱导macOS用户运行捆绑安装向导，在释放清理工具掩护的同时向系统注册恶意Configuration Profile配置描述文件；该描述文件滥用企业IT管理策略将Safari与Chrome起始页和搜索引擎强制锁定至推广中转站，导致浏览器常规设置界面呈灰化不可更改状态。

## 2. 端侧交互行为链（4 阶段）
1. 网页弹出媒体插件版本过期提示诱导用户下载并打开仿冒升级安装向导 → 2. 安装流程释放表面正常的清理工具掩护并在后台导入系统配置描述文件 → 3. 恶意配置描述文件利用企业受管设备策略强制指定Safari与Chrome主页及搜索地址 → 4. 浏览器设置面板被组织管理策略灰化锁死无法手动恢复并持续劫持搜索流量变现

## 3. 权威披露原话与界面诱骗信号
> It turns out that this is caused by a configuration profile installed on the system by the adware. This also prevents the user from changing that behavior in the browser's settings.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR监控非企业MDM受管个人Mac终端异常新增Configuration Profile事件，拦截擅自灰化锁定浏览器主页与搜索策略的恶意描述文件。

## 5. 权威一手信源
- [New Crossrider variant installs configuration profiles on Macs](https://www.malwarebytes.com/blog/news/2018/04/new-crossrider-variant-installs-configuration-profiles-on-macs)
- [How to Remove Search Marquis Browser Hijacker on Mac](https://helpcenter.trendlife.com/en-us/article/tmka-11049)
