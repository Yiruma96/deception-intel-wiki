---
title: "[事件] Search Marquis与Search Baron捆绑假更新植入恶意macOS配置描述文件将个人浏览器锁为组织受管模式案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-03"
hop: "Hop-94B"
ui_self_check: "个人Mac用户误点伪装更新或捆绑安装包后，Chrome设置页顶部突然出现“由贵组织管理（Managed by your organization）”提示，主页与默认搜索引擎被锁死跳转Search Marquis或Search Baron且手动重置重启即复发。"
---

# [事件] Search Marquis与Search Baron捆绑假更新植入恶意macOS配置描述文件将个人浏览器锁为组织受管模式案

## 0. §四.4 界面诱骗一句话自检
> 个人Mac用户误点伪装更新或捆绑安装包后，Chrome设置页顶部突然出现“由贵组织管理（Managed by your organization）”提示，主页与默认搜索引擎被锁死跳转Search Marquis或Search Baron且手动重置重启即复发。

## 1. 事件摘要与核心载体
趋势科技与macOS安全清理研究揭示长期困扰Mac用户的顽固劫持家族Search Marquis（前身关联Search Baron）：通过虚假播放器升级或免费软件捆绑安装器诱导用户点击运行并批准授权后，不仅添加登录自启项与恶意扩展，更在macOS系统设置中植入恶意设备管理/配置描述文件（Configuration Profile），利用企业级MDM策略键值将个人电脑上的Chrome与Safari强行变为“由贵组织管理”状态，彻底灰化锁死主页与搜索引擎修改入口。

## 2. 端侧交互行为链（4 阶段）
1. 借虚假软件升级弹窗与第三方捆绑安装器诱导Mac用户下载运行并完成安装授权 → 2. 同步写入用户Login Items登录启动项、隐藏守护进程及浏览器扩展组件 → 3. 诱导或连带安装恶意macOS配置描述文件下发强制浏览器主页与搜索策略键值 → 4. 个人Chrome与Safari陷入“Managed by your organization”受管锁定状态，一切流量被强制劫持经Search Marquis中转

## 3. 权威披露原话与界面诱骗信号
> 安全响应指南指出，Search Marquis与Search Baron通过捆绑安装器在个人Mac植入未知配置描述文件与登录项，导致Chrome显示由组织管理（Managed by your organization）并在每次手动重置后强行恢复恶意搜索重定向。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG + HSDR层实时审计个人非加域Mac新增包含`com.google.Chrome`或`com.apple.Safari`主页/搜索锁定Payload的配置描述文件，向用户直接高亮受管劫持源头。

## 5. 权威一手信源
- [Search Marquis & Search Baron Cleanup on macOS: Managed by Your Organization Profile Hijack](https://unicornplatform.com/blog/search-marquis-cleanup-on-macos-in-2026/)
- [Trend Micro Help Center: Removing Search Marquis Malicious Profile Configurations on Mac](https://helpcenter.trendlife.com/en-us/article/tmka-11049)
