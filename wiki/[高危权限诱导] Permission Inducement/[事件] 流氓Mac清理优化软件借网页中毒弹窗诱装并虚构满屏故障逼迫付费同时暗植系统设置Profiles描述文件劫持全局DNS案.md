---
title: "[事件] 流氓Mac清理优化软件借网页中毒弹窗诱装并虚构满屏故障逼迫付费同时暗植系统设置Profiles描述文件劫持全局DNS案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球个人Mac用户"
date: "2026-07"
hop: "Hop-102B"
ui_self_check: "Mac用户被网页弹出的“您的Mac已感染病毒”虚假告警吓住下载安装所谓Mac清理大师后，软件不仅扫出数百项捏造的严重故障逼迫购买Pro授权，还在登录项自启并引导向系统设置“VPN与设备管理/描述文件”植入恶意配置描述文件，从DNS底层持续重定向全机网页。"
---

# [事件] 流氓Mac清理优化软件借网页中毒弹窗诱装并虚构满屏故障逼迫付费同时暗植系统设置Profiles描述文件劫持全局DNS案

## 0. §四.4 界面诱骗一句话自检
> Mac用户被网页弹出的“您的Mac已感染病毒”虚假告警吓住下载安装所谓Mac清理大师后，软件不仅扫出数百项捏造的严重故障逼迫购买Pro授权，还在登录项自启并引导向系统设置“VPN与设备管理/描述文件”植入恶意配置描述文件，从DNS底层持续重定向全机网页。

## 1. 事件摘要与核心载体
2026年macOS恶意软件与间谍程序清除实务研究系统总结了集“网页恐吓弹窗 + 虚假清理付费敲诈 + 系统配置描述文件（Configuration Profile）底层劫持”于一体的复合型端侧诱骗闭环：受害者在浏览网页时遭遇伪造macOS安全中心的病毒感染弹窗，点击链接下载安装流氓“Mac Cleaner / Optimizer”；程序运行后一方面展示大量凭空捏造的缓存垃圾与木马告警施压用户付费解锁Pro版，另一方面将自身写入`Login Items & Extensions`开机自启，并进一步诱导用户在`System Settings > Privacy & Security > Profiles`（或`General > VPN & Device Management`）中添加本来仅供企业IT部门管理公司设备的配置描述文件——借系统级策略在DNS层全局重定向流量并篡改Safari/Chrome主页，令绝大多数从不检查描述文件面板的普通用户反复清浏览器也无法根除劫持。

## 2. 端侧交互行为链（4 阶段）
1. 利用恶意广告或弹窗在浏览器伪造“您的Mac感染严重病毒需立即清理”警告，诱导下载安装假冒Mac清理优化工具 → 2. 运行虚假全盘扫描动画抛出海量编造的系统风险条目制造恐慌，诱导付费购买所谓Pro专业版并注册`Login Items`登录自启 → 3. 同步植入伪装搜索助手/PDF下载的浏览器扩展，并引导用户在系统设置`Profiles / VPN & Device Management`批准导入恶意配置描述文件 → 4. 利用企业级配置描述文件接管系统级DNS解析与浏览器默认搜索引擎/新标签页，即使卸载清理软件本身仍保持全机流量劫持

## 3. 权威披露原话与界面诱骗信号
> 2026年Mac恶意软件处置指南指出，由虚假中毒弹窗诱导安装的流氓Mac清理工具不仅利用捏造的扫描结果施压用户购买Pro授权，更常在系统设置Profiles（VPN与设备管理）中植入本用于企业IT管控的配置描述文件，从系统级DNS与浏览器策略层实施隐蔽持久的流量重定向。

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger拦截网页端伪造macOS病毒扫描告警弹窗与第三方下载门户捆绑的伪清理工具，并在端侧3B Agent健康体检中主动巡检提示个人非托管Mac在`VPN & Device Management`面板出现的未知DNS重定向与浏览器策略描述文件。

## 5. 权威一手信源
- [How to Remove Scareware Cleaners and Unauthorized System Settings Configuration Profiles on Mac (2026 Guide) - IT Cares](https://itcares.ca/en/blog/remove-malware-spyware-mac-guide.html)
