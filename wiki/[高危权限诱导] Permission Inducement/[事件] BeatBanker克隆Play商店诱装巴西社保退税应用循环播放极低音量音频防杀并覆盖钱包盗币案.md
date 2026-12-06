---
title: "[事件] BeatBanker克隆Play商店诱装巴西社保退税应用循环播放极低音量音频防杀并覆盖钱包盗币案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "巴西"
date: "2026-03"
hop: "Hop-98A"
ui_self_check: "巴西市民在像素级仿冒Google Play商店的网页下载“INSS社保退税”应用并按提示放行无障碍与后台权限后，手机被一段人耳几乎听不见的循环音频死死挂在后台无法被系统省电策略清理，且打开币安转USDT时收款地址被覆盖层偷偷掉包。"
---

# [事件] BeatBanker克隆Play商店诱装巴西社保退税应用循环播放极低音量音频防杀并覆盖钱包盗币案

## 0. §四.4 界面诱骗一句话自检
> 巴西市民在像素级仿冒Google Play商店的网页下载“INSS社保退税”应用并按提示放行无障碍与后台权限后，手机被一段人耳几乎听不见的循环音频死死挂在后台无法被系统省电策略清理，且打开币安转USDT时收款地址被覆盖层偷偷掉包。

## 1. 事件摘要与核心载体
Kaspersky GReAT于2026年3月披露双栖融合门罗币挖矿与设备接管盗刷（后期直接投递BTMOB远控）的巴西安卓木马战役BeatBanker：攻击者搭建1:1复刻Google Play商店界面的钓鱼域名（如`cupomgratisfood[.]shop`），上架伪装巴西国家社会保障局官方应用的“INSS Reembolso”退税诱饵；受害者侧载并授予权限后，为突破现代Android严苛的后台进程冻结与省电查杀机制，木马独辟蹊径在后台无限循环播放一段几乎无声的音频流，使系统将其判定为“用户正在活跃收听的媒体播放服务”而豁免清理；潜伏期间实时监控电池温度调节挖矿算力，并在用户打开Binance或Trust Wallet发起USDT转账时投射高仿覆盖页暗中替换目标钱包地址。

## 2. 端侧交互行为链（4 阶段）
1. 部署外观与Google Play商店完全一致的假冒站点，以社保退税申领名义诱导巴西用户下载安装“INSS Reembolso”木马包 → 2. 伪装系统级Google Play组件诱导授予无障碍与悬浮覆盖权限，后期批次同步静默拉起BTMOB远控载荷 → 3. 后台启动媒体播放器无限循环播放人耳不可闻的极低音量音频文件，借媒体活跃态欺骗Android系统省电调度免遭后台强杀 → 4. 监测机身亮屏与电池温升动态启停挖矿，并在侦测到币安或Trust Wallet发起USDT汇款时覆盖界面篡改收款地址

## 3. 权威披露原话与界面诱骗信号
> Kaspersky于2026年3月发布的分析报告指出，BeatBanker通过高仿Google Play网站分发伪装巴西社保机构的INSS Reembolso应用，利用循环播放几乎不可听见的音频文件阻止系统终止其后台进程，并对Binance和Trust Wallet投射覆盖页偷偷替换USDT收款地址。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR层检测非影音类侧载应用长期持有`AudioTrack/MediaPlayer`播放近零振幅（静音/极低分贝）音频流以骗取前台媒体保活的异常驻留手法，并拦截其在加密钱包前台触发覆盖层。

## 5. 权威一手信源
- [BeatBanker: Fake Play Store INSS App Looping Inaudible Audio for Persistence & Crypto Overlays - Securelist](https://securelist.com/beatbanker-miner-and-banker/119121/)
