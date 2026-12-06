---
title: "[事件] ExobotCompact银行木马伪装系统更新与清理工具诱导激活设备管理器及通知拦截劫持欧洲网银案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲"
date: "2022-04"
hop: "Hop-83B"
ui_self_check: "受害者在启动伪装系统安全更新、录屏或清理加速工具的配置界面时，被启用系统级安全防护与性能优化服务的分阶段延迟弹窗话术诱导，手动授予了无障碍服务、设备管理器激活及短信推送通知拦截高危权限。"
---

# [事件] ExobotCompact银行木马伪装系统更新与清理工具诱导激活设备管理器及通知拦截劫持欧洲网银案

## 0. §四.4 界面诱骗一句话自检
> 受害者在启动伪装系统安全更新、录屏或清理加速工具的配置界面时，被启用系统级安全防护与性能优化服务的分阶段延迟弹窗话术诱导，手动授予了无障碍服务、设备管理器激活及短信推送通知拦截高危权限。

## 1. 事件摘要与核心载体
银行木马ExobotCompact伪装系统更新与实用工具，诱导受害者激活设备管理器、无障碍与通知拦截权限，配合黑屏静默投屏劫持欧洲多家移动网银账户。

## 2. 端侧交互行为链（4 阶段）
1. 借助伪造浏览器更新落地页与商店清理投递器分发恶意安卓应用 → 2. 启动后诱导开启无障碍服务并按预设延迟请求设备管理器权限 → 3. 自动关闭系统内置防护并开启指定金融应用的短信与推送通知屏蔽 → 4. 调低屏幕亮度开启黑屏静默屏幕流投射实施端上移动网银盗转

## 3. 权威披露原话与界面诱骗信号
> Some of the configurations, like “minimize_delay” or “get_device_admin_delay” are unique and we have not seen it in other malware except ExobotCompact.

## 4. 3B Agent 端侧防御与检测要点
端侧防御机制需联动审计设备管理器激活、通知屏蔽与零亮度黑屏投屏并发行为，及时阻断隐蔽端上欺诈会话。

## 5. 权威一手信源
- [Look out for Octo's tentacles! A new on-device fraud Android Banking Trojan with a rich legacy - Threat Fabric](https://www.threatfabric.com/blogs/octo-new-odf-banking-trojan)

### 实测在野样本逆向剖析（直接挂载）
- [Exobot (`com.darklittler` / `21a68223`) — 仿奥地利BAWAG PSK银行安全组件+先电池白名单后强弹无障碍与拒权循环实测逆向](samples/[sample]%20Exobot_BAWAG_PSK_com.darklittler_21a68223.md)
