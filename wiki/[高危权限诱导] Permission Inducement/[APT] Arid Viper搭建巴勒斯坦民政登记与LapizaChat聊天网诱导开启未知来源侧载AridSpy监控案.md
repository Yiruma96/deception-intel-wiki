---
title: "[APT] Arid Viper搭建巴勒斯坦民政登记与LapizaChat聊天网诱导开启未知来源侧载AridSpy监控案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "巴勒斯坦与埃及"
date: "2024-06"
hop: "Hop-97A"
ui_self_check: "中东民众访问看似正规的“巴勒斯坦民政登记查询”“求职招聘门户”或LapizaChat私密聊天网站点击下载按钮后，按网页引导放开未知来源安装并授予正常政务或聊天所需权限，后台已按阶段拉取AridSpy监控载荷。"
---

# [APT] Arid Viper搭建巴勒斯坦民政登记与LapizaChat聊天网诱导开启未知来源侧载AridSpy监控案

## 0. §四.4 界面诱骗一句话自检
> 中东民众访问看似正规的“巴勒斯坦民政登记查询”“求职招聘门户”或LapizaChat私密聊天网站点击下载按钮后，按网页引导放开未知来源安装并授予正常政务或聊天所需权限，后台已按阶段拉取AridSpy监控载荷。

## 1. 事件摘要与核心载体
ESET研究员Lukáš Štefanko披露中东老牌APT组织Arid Viper（APT-C-23 / Desert Falcons）针对巴勒斯坦与埃及目标投放多阶段安卓间谍软件AridSpy的五轮活动：攻击者专门搭建高仿“巴勒斯坦民政登记处（Palestinian Civil Registry）”、求职招聘应用及基于正版StealthChat重打包的`LapizaChat`加密通讯网站，前端通过同源`myScript.js`动态生成APK下载路径；受害者按网页提示在系统设置开启“允许安装未知来源应用”完成侧载后，由于应用具备完整的户籍查询、职位浏览或私密聊天界面，用户自然放行通话记录、通讯录、短信、定位与相机录音权限，一阶段外壳随即从C2动态拉取二阶段核心间谍模块实施长期窃听。

## 2. 端侧交互行为链（4 阶段）
1. 架设克隆当地民政户籍查询、求职服务及私密聊天软件的专属官网，点击下载时由前端JS脚本动态投递木马化APK → 2. 诱导急需办理政务或求职的受害者手动开启Android“允许来自此来源的未知应用”完成非商店侧载 → 3. 完整保留原版民政查询与StealthChat聊天UI交互，借业务刚需顺畅获取通讯录、位置、短信、存储及音视频权限 → 4. 一阶段潜伏模块校验环境后从C2拉取二阶段AridSpy载荷，监听网络切换与通话状态按需回传设备机密数据

## 3. 权威披露原话与界面诱骗信号
> ESET调查报告指出，Arid Viper通过伪装巴勒斯坦民政登记应用、求职平台及重打包StealthChat的LapizaChat专属网站诱导目标开启未知来源安装，利用完全正常可用的前台应用功能骗取敏感权限并分阶段拉取AridSpy间谍载荷。

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger + SG拦截浏览器内调用动态JS脚本投递冒充政务户籍或知名加密聊天软件的侧载APK，并由HSDR阻断重打包应用在运行时从外部C2动态加载未签名二阶段DEX代码。

## 5. 权威一手信源
- [ESET Research: Arid Viper Group Poisons Palestinian Civil Registry & LapizaChat Apps with AridSpy - ESET](https://www.eset.com/us/about/newsroom/research/eset-research-arid-viper-group-targets-middle-east-again-poisons-palestinian-app-with-aridspy-spyware-1/)
