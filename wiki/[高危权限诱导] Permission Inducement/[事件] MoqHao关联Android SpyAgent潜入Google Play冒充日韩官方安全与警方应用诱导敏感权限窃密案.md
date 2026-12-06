---
title: "[事件] MoqHao关联Android SpyAgent潜入Google Play冒充日韩官方安全与警方应用诱导敏感权限窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "日本与韩国"
date: "2019-08"
hop: "Hop-99A"
ui_self_check: "日韩用户在Google Play官方商店看到挂着本国通信安全机构或警察厅徽章的反诈防毒应用下载安装，按界面“全面排查手机隐患”提示批准通讯录、短信、存储与后台权限后，相册内助记词截图与验证短信被洗劫一空。"
---

# [事件] MoqHao关联Android SpyAgent潜入Google Play冒充日韩官方安全与警方应用诱导敏感权限窃密案

## 0. §四.4 界面诱骗一句话自检
> 日韩用户在Google Play官方商店看到挂着本国通信安全机构或警察厅徽章的反诈防毒应用下载安装，按界面“全面排查手机隐患”提示批准通讯录、短信、存储与后台权限后，相册内助记词截图与验证短信被洗劫一空。

## 1. 事件摘要与核心载体
McAfee移动研究团队（Chanung Pak）披露与Roaming Mantis（MoqHao）高度同源、成功突破审核上架Google Play官方应用商店并定向针对日本与韩国民众的间谍软件战役（检出名`Android/SpyAgent`）：不同于MoqHao以往仅靠钓鱼短信侧载，攻击者此次将恶意软件精心包装成多款假冒日本通信安全防护工具与韩国警察厅官方防诈骗查询应用直接上架Google Play；借助官方商店背书与逼真的警徽/安全扫描UI界面，受害者毫无戒备地按扫描向导批准短信读取、通讯录、设备信息与外部存储访问权限，使木马得以持续窃取2FA验证短信及手机本地隐私照片。

## 2. 端侧交互行为链（4 阶段）
1. 注册开发者账号将仿冒日本安全防护工具与韩国警察厅官方反诈客户端的恶意应用直接推上Google Play商店 → 2. 借助官方市场信任与权威执法安全机构徽章UI，诱导日韩用户下载打开执行“安全体检” → 3. 在体检引导流程中以排查风险名义顺畅诱骗用户点击允许短信、通讯录、通话状态与存储读写等高敏权限 → 4. 后台连接动态C2持续窃取银行与社交双因素短信验证码、通讯录关系网及本地敏感图像资产

## 3. 权威披露原话与界面诱骗信号
> McAfee Labs调查报告披露，与MoqHao同源的Android/SpyAgent成功潜入Google Play官方商店，通过伪装成日本安全防护应用与韩国警察厅官方应用欺骗用户信任，诱导授予短信、通讯录与存储等敏感权限实施定向数据窃取。

## 4. 3B Agent 端侧防御与检测要点
结合SG建立各国政府公检法与国家级反诈应用官方包名及开发者证书白名单库，凡应用名称或图标含警徽/官方安全机构字样但签名不在政务白名单内的应用（即便源自应用商店）一律触发高危李鬼告警。

## 5. 权威一手信源
- [MoqHao-Related Android/SpyAgent Targeting Japan and Korea via Fake Security & Police Apps on Google Play - McAfee Labs](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/moqhao-related-android-spyware-targeting-japan-and-korea-found-on-google-play/)
