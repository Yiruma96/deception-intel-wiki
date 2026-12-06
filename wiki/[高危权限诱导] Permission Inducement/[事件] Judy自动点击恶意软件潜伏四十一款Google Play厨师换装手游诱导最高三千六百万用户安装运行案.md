---
title: "[事件] Judy自动点击恶意软件潜伏四十一款Google Play厨师换装手游诱导最高三千六百万用户安装运行案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2017-05"
hop: "Hop-89B"
ui_self_check: "受害者从Google Play下载长期高分在线的Chef Judy系列烹饪换装休闲游戏正常打开游玩时，游戏桥头堡组件静默拉取JavaScript载荷在隐藏网页视图中利用本机身份疯狂模拟点击广告。"
---

# [事件] Judy自动点击恶意软件潜伏四十一款Google Play厨师换装手游诱导最高三千六百万用户安装运行案

## 0. §四.4 界面诱骗一句话自检
> 受害者从Google Play下载长期高分在线的Chef Judy系列烹饪换装休闲游戏正常打开游玩时，游戏桥头堡组件静默拉取JavaScript载荷在隐藏网页视图中利用本机身份疯狂模拟点击广告。

## 1. 事件摘要与核心载体
Check Point披露Google Play史上波及范围最广的恶意活动之一Judy（累计下载量介于850万至3650万次）：41款冠以“Chef Judy”品牌的烹饪与时尚休闲手游以完全无害的桥头堡代码上架潜伏数年，玩家下载安装启动游戏后，客户端静默向C2服务器注册监听器动态拉取包含User-Agent伪装与自动点击JavaScript的二阶段载荷，在隐藏WebView中高频加载网页横幅模拟真人点击套取巨额广告费。

## 2. 端侧交互行为链（4 阶段）
1. 以41款画风精美的Chef Judy系列烹饪换装游戏作为无害桥头堡长期上架Google Play → 2. 数千万玩家从官方商店放心下载并启动正常休闲手游界面触发后台广播接收器注册 → 3. 客户端连接C2动态拉取非商店包内置的JavaScript点击载荷绕过Google Bouncer静态审查 → 4. 在后台不可见WebView中伪造浏览器标识持续加载目标网页自动定位横幅实施点击欺诈

## 3. 权威披露原话与界面诱骗信号
> Found across 41 Chef Judy games on Google Play reaching up to 36.5 million downloads, Judy uses a benign bridgehead app to bypass Bouncer before silently pulling C2 payloads that load URLs in a hidden WebView and auto-click advertisements.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR监测休闲手游在运行期从外部服务器动态拉取JavaScript控制脚本并在零尺寸不可见WebView中高频合成dispatchTouchEvent点击事件的行为。

## 5. 权威一手信源
- [The Judy Malware: Possibly the Largest Malware Campaign Found on Google Play](https://research.checkpoint.com/2017/judy-malware-possibly-largest-malware-campaign-found-google-play/)
