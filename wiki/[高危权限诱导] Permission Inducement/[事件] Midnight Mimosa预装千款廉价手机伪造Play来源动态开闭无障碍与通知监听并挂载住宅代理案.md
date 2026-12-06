---
title: "[事件] Midnight Mimosa预装千款廉价手机伪造Play来源动态开闭无障碍与通知监听并挂载住宅代理案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球逾百五十国"
date: "2026-10"
hop: "Hop-100A"
ui_self_check: "消费者购买开机即用的廉价多品牌安卓手机后从未手动侧载过可疑软件，但固件内置伪装系统组件的木马在装包瞬间临时停用Google Play商店规避扫描，并自动反复短时开启又关闭无障碍与通知监听权限，暗中跑隐藏广告点击及住宅代理。"
---

# [事件] Midnight Mimosa预装千款廉价手机伪造Play来源动态开闭无障碍与通知监听并挂载住宅代理案

## 0. §四.4 界面诱骗一句话自检
> 消费者购买开机即用的廉价多品牌安卓手机后从未手动侧载过可疑软件，但固件内置伪装系统组件的木马在装包瞬间临时停用Google Play商店规避扫描，并自动反复短时开启又关闭无障碍与通知监听权限，暗中跑隐藏广告点击及住宅代理。

## 1. 事件摘要与核心载体
Bitdefender Labs于2026年10月揭露波及全球150余国数千台联发科平台廉价安卓手机的出厂固件供应链预装战役`Midnight Mimosa`：恶意组件以`com.android.system.lite`、`com.android.sys.prot`与`com.android.sys.gmsprot`等轮换名称持有平台级系统签名预置在系统分区，并伪造自身由Google Play安装的来源标记；为对抗安全检测，该核心不仅在下发安装二级恶意包前短暂禁用Google Play Store应用（装完立即恢复）以绕过Play Protect实时扫描，还采取罕见的“脉冲式权限闪烁”策略——在后台自动周期性授予自身AccessibilityService无障碍、Notification Access通知访问与短信读写权限并在片刻后撤销以缩短暴露窗口，按需加载隐藏窗口广告欺诈与商业住宅代理节点。

## 2. 端侧交互行为链（4 阶段）
1. 借廉价白牌手机出厂固件预置持有平台签名的伪系统组件，伪造Google Play安装来源欺骗常规安全审计 → 2. 接收云端指令静默下发二级载荷前先行停用Google Play Store进程，待载荷运行后再重新启用以规避Play Protect查杀 → 3. 自动反复短时自授并随后撤销无障碍、通知监听与短信读写三大高危权限，保持随用随开的按需接管能力 → 4. 在后台不可见窗口自动化模拟点击刷取广告收益，并静默部署住宅代理模块将机主家庭网络出租转发第三方流量

## 3. 权威披露原话与界面诱骗信号
> Bitdefender Labs于2026年10月报告指出，预装于廉价安卓手机固件的Midnight Mimosa（com.android.system.lite等）伪装来自Google Play，在静默装包前短暂禁用Play商店躲避Play Protect，并自动反复授予又撤销无障碍、通知访问与短信权限，暗中运行隐藏窗口广告欺诈与住宅代理。

## 4. 3B Agent 端侧防御与检测要点
端侧3B Agent与企业MTD需建立系统分区预装包基线核验：凡包名冠以`com.android.sys*`却连接外部动态C2、频繁触发`pm disable/enable com.android.vending`或出现无障碍/通知监听状态高频自动翻转者，立即触发供应链后门最高级告警。

## 5. 权威一手信源
- [The Phone Was Compromised Before the User Turned It On: The Rise of Midnight Mimosa - Bitdefender Labs](https://www.bitdefender.com/en-us/blog/labs/midnight-mimosa-malware)
- [Thousands of Low-Cost Android Phones Shipped with Platform-Signed Midnight Mimosa Proxy & Ad Fraud Malware - Privacy Guides](https://www.privacyguides.org/news/2026/10/20/thousand-of-android-phones-shipped-with-malware/)
