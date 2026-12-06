---
title: "[事件] Cisco Talos揭秘仿冒Checkra1n越狱官网诱装.mobileconfig在主屏生成伪应用图标并诱骗连续七天点击变现案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2019-10"
hop: "Hop-112B"
ui_self_check: "高仿知名越狱工具Checkra1n网站点击下载后弹出安装.mobileconfig描述文件提示，安装后主屏出现酷似真App的Checkra1n图标，点开竟要求受害者连续玩内置网页游戏7天才能完成“解锁”。"
---

# [事件] Cisco Talos揭秘仿冒Checkra1n越狱官网诱装.mobileconfig在主屏生成伪应用图标并诱骗连续七天点击变现案

## 0. §四.4 界面诱骗一句话自检
> 高仿知名越狱工具Checkra1n网站点击下载后弹出安装.mobileconfig描述文件提示，安装后主屏出现酷似真App的Checkra1n图标，点开竟要求受害者连续玩内置网页游戏7天才能完成“解锁”。

## 1. 事件摘要与核心载体
PCMag 援引 Cisco Talos 安全研究员调查，披露了早期将苹果 `.mobileconfig` 描述文件与主屏 Web Clip 伪装运用到极致的经典欺诈模板——仿冒知名硬件级越狱项目 `Checkra1n`。攻击者抢在正版工具发布热度期上线高仿官网，受害者点击下载链接后被诱导安装伪装成移动应用的 **`.mobileconfig` 配置描述文件**；安装完成瞬间，苹果设备主屏（SpringBoard）上即出现一个与原生 App 毫无二致的 `Checkra1n` 图标，实则是一个硬编码指向攻击者控制域名的全屏网页书签；点开后伪造越狱进度条并编造荒诞话术称**“请畅玩以下互动页面满 7 天以确保越狱解锁完成”**，借此源源不断地诱导受害者产生高频广告互动点击、刷取推广佣金并伺机跳转二次凭据钓鱼。

## 2. 端侧交互行为链（4 阶段）
1. **L0 蹭热点高仿知名越狱项目Checkra1n官网**：针对热搜越狱关键词搭建高度逼真的假冒下载站。
2. **L1 点击下载触发.mobileconfig描述文件安装诱导**：用“安装越狱引导配置文件”话术说服用户在系统设置中批准该 `.mobileconfig`。
3. **L2 主屏生成全屏Checkra1n伪应用书签图标**：借助描述文件 Web Clip 能力在 SpringBoard 桌面放置无浏览器地址栏的仿原生图标。
4. **L4 编造“连续互动7天完成解锁”话术收割点击与广告费**：以拖延式任务话术持续驱动受害者点击内置推广页与游戏链接变现，并可随时在云端切换为钓鱼登录表单。

## 3. 权威披露原话与界面诱骗信号
> Cisco Talos 拆解显示，这类假 Checkra1n 骗局借 .mobileconfig 在主屏植入伪装成原生 App 的网页书签图标，并以“连续玩满七天才能完成解锁”的社工话术把受害者变成持续创收的点击机器。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：解析 `.mobileconfig` 中 `FullScreen=true` 且 `IsRemovable=false` 的 `WebClip` 载荷，识别冒用知名工具品牌图标的伪原生书签配置。
- **page-tagger（页面打标）**：对任何声称需要通过 Safari 安装配置描述文件并在网页内连续签到/试玩数天才能解锁系统功能的站点判定为欺诈页面。
- **HSDR + 3B Agent**：提示用户主屏长按无法正常显现 App Store 来源的图标多为 `.mobileconfig` 生成的 Web Clip，引导前往 `设置 -> 通用 -> VPN与设备管理` 一键彻底移除。

## 5. 权威一手信源
- [Scammer Uses Fake Checkra1n Jailbreak Site to Push Malicious .mobileconfig SpringBoard Web Clip - PCMag / Cisco Talos](https://www.pcmag.com/news/scammer-uses-fake-iphone-jailbreak-for-fraud-scheme)
