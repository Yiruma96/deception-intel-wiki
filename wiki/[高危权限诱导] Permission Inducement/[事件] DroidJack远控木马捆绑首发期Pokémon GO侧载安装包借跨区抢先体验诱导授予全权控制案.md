---
title: "[事件] DroidJack远控木马捆绑首发期Pokémon GO侧载安装包借跨区抢先体验诱导授予全权控制案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2016-07"
hop: "Hop-87B"
ui_self_check: "游戏玩家在热门增强现实手游尚未本国上架时按网页侧载教程勾选允许未知来源，安装捆绑木马的Pokémon GO应用并一次性点击批准短信、录音、相机与网络全套权限。"
---

# [事件] DroidJack远控木马捆绑首发期Pokémon GO侧载安装包借跨区抢先体验诱导授予全权控制案

## 0. §四.4 界面诱骗一句话自检
> 游戏玩家在热门增强现实手游尚未本国上架时按网页侧载教程勾选允许未知来源，安装捆绑木马的Pokémon GO应用并一次性点击批准短信、录音、相机与网络全套权限。

## 1. 事件摘要与核心载体
Proofpoint披露在Pokémon GO首发72小时内，攻击者针对尚未开放下载地区的玩家心理，将商业级安卓远控木马DroidJack（又名SandroRAT）重打包注入正版游戏安装包分发；玩家按各网站流传的侧载教程关闭未知来源拦截并启动游戏时，在前台完全正常游玩AR抓宠界面的掩护下，一次性批准木马注入的短信读写、通话监听、摄像头录屏与后台自启全控权限。

## 2. 端侧交互行为链（4 阶段）
1. 利用现象级手游分地区上架时间差在第三方仓库投放捆绑DroidJack的重打包游戏包 → 2. 玩家参照网页侧载教程进入系统安全设置勾选允许安装未知来源应用完成装包 → 3. 首次启动在安装与运行界面诱导玩家点击同意远超正常游戏所需的短信录音与通话权限 → 4. 前台正常渲染原版Pokémon GO游戏画面而后台开启SandroRAT全功能远程监听操控

## 3. 权威披露原话与界面诱骗信号
> Proofpoint researchers discovered an infected Android version of the newly released mobile game Pokemon GO modified to include the malicious remote access tool DroidJack, also known as SandroRAT, giving an attacker full control over a victim's phone.

## 4. 3B Agent 端侧防御与检测要点
通过SG对比同名热门游戏应用包与官方签名证书及权限清单差异，对捆绑net.droidjack控制组件并越权申请通话短信监听的重打包安装器实施强阻断。

## 5. 权威一手信源
- [DroidJack Uses Side-Load: Backdoored Pokemon GO Android App Found](https://www.proofpoint.com/us/threat-insight/post/droidjack-uses-side-load-backdoored-pokemon-go-android-app)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_DroidJack_AgenziaEntrate_ItalianTaxGov_24Perm_21d178e0|Android DroidJack 仿意大利税务局 AgenziaEntrate（net.droidjack.server + 24 权限 SDK 17 实样）]]（`21d178e0688a`，`Android`，永久落盘验证）
