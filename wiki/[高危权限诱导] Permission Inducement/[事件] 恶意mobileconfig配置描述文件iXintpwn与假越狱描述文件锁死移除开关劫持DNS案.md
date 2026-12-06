---
title: "[事件] 恶意mobileconfig配置描述文件iXintpwn与假越狱描述文件锁死移除开关劫持DNS案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "日本与全球"
date: "2020-10"
hop: "Hop-96B"
ui_self_check: "苹果终端用户在网页点击“免费越狱工具checkra1n”或趣味插件下载提示，按引导进入系统设置连点安装`.mobileconfig`配置描述文件后，桌面瞬间铺满上百个无法长按删除的图标或全局DNS与代理被永久篡改。"
---

# [事件] 恶意mobileconfig配置描述文件iXintpwn与假越狱描述文件锁死移除开关劫持DNS案

## 0. §四.4 界面诱骗一句话自检
> 苹果终端用户在网页点击“免费越狱工具checkra1n”或趣味插件下载提示，按引导进入系统设置连点安装`.mobileconfig`配置描述文件后，桌面瞬间铺满上百个无法长按删除的图标或全局DNS与代理被永久篡改。

## 1. 事件摘要与核心载体
Kaspersky研究员Manabu Niseki与Suguru Ishimaru在Objective by the Sea（OBTS v3）大会发表《Mimic in Configuration》专题研究，系统剖析针对macOS与iOS在野泛滥的恶意配置描述文件（`.mobileconfig`，统称MIMIC攻击）：包括伪装成知名越狱工具`Fake checkra1n`的广告与DNS劫持描述文件，以及日本在野爆发的恶作剧/锁机描述文件`iXintpwn`；由于系统描述文件安装界面难以直观呈现底层XML字段危害，受害者按网页图文引导在系统设置点击“安装”并输入密码后，描述文件通过设置`<key>PayloadRemovalDisallowed</key><true/>`及WebClip的`<key>IsRemovable</key><false/>`锁死卸载按钮，或静默篡改全局DNS、VPN与根证书配置。

## 2. 端侧交互行为链（4 阶段）
1. 诱导落地页冒充热门越狱工具（如checkra1n）、免费去广告插件或趣味程序提示下载`.mobileconfig`配置文件 → 2. 网页配图指引用户跳转macOS/iOS“系统设置 → 已下载的描述文件”连续点击安装并输入锁屏或管理员密码确认 → 3. 系统解析执行XML载荷，一次性注入多达数百个设定`IsRemovable=false`的不可删除桌面WebClip或覆写全局DNS与代理服务器 → 4. 同步启用`PayloadRemovalDisallowed`禁止移除属性阻碍用户常规卸载，持续劫持浏览器流量导向钓鱼或广告欺诈站

## 3. 权威披露原话与界面诱骗信号
> Kaspersky在Objective by the Sea发表的实证报告揭示，Fake checkra1n与iXintpwn等在野恶意mobileconfig描述文件利用用户难以辨识配置详情的盲区诱导手动安装，通过开启PayloadRemovalDisallowed与IsRemovable=false锁死卸载权限并实施WebClip刷屏或全局DNS流量劫持。

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger + SG在端侧预解析下载目录中的`.mobileconfig` XML结构，凡非企业MDM合规域下发却包含`PayloadRemovalDisallowed=true`、自定义DNS/VPN代理或批量不可移除WebClip的描述文件，在用户打开系统设置安装前弹出高危红牌拦截。

## 5. 权威一手信源
- [Mimic in Configuration: Malicious macOS and iOS mobileconfig Profiles in the Wild (iXintpwn & Fake checkra1n) - Kaspersky OBTS v3](https://objectivebythesea.org/v3/talks/OBTS_v3_mNiseki_sIshimaru.pdf)
