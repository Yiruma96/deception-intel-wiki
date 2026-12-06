---
title: "[事件] ESET揭露假冒Flash Player安卓银行木马横扫澳新土美逾15家主流银行并借设备管理员权限阻断常规卸载案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "澳大利亚、新西兰、土耳其与美国"
date: "2016-03"
hop: "Hop-112A"
ui_self_check: "网页弹出伪造“Adobe Flash Player组件缺失需更新”提示诱导下载APK，安装后以安全组件名义诱导激活设备管理员权限，随后定向覆盖澳新、土耳其与美国逾15家大型银行客户端窃密并阻止一键卸载。"
---

# [事件] ESET揭露假冒Flash Player安卓银行木马横扫澳新土美逾15家主流银行并借设备管理员权限阻断常规卸载案

## 0. §四.4 界面诱骗一句话自检
> 网页弹出伪造“Adobe Flash Player组件缺失需更新”提示诱导下载APK，安装后以安全组件名义诱导激活设备管理员权限，随后定向覆盖澳新、土耳其与美国逾15家大型银行客户端窃密并阻止一键卸载。

## 1. 事件摘要与核心载体
SecurityWeek 援引 ESET 移动安全研究披露了一起跨洲际精准收割多国零售银行用户的安卓木马行动。攻击者沿用极高转化率的“虚假 Flash Player 更新”社工界面诱导下载恶意 APK，并在安装初始化阶段以插件激活名义诱骗用户授予**设备管理员（`Device Administrator`）**权限以锁死常规应用列表中的卸载按钮；一旦潜伏成功，木马针对澳大利亚（NAB、ANZ、Bankwest、St.George、ME Bank）、新西兰（ASB、BNZ、Kiwibank）、美国（Wells Fargo）及土耳其（Halkbank、Yapı Kredi、VakıfBank、Garanti、Akbank、Finansbank、İş Bankası、Ziraat）等逾 `15` 家头部商业银行手机端定向投射覆盖层窃取登录凭据，受害者必须手动深入 `Settings > Security > Device administrators` 取消勾选 `Flash` 管理员权限后方可将其卸载。

## 2. 端侧交互行为链（4 阶段）
1. **L0 网页虚假Flash Player更新诱饵侧载**：在影音或被黑网页弹出“浏览器缺少 Flash 插件，点击下载安装”横幅诱导侧载 APK。
2. **L1 插件初始化话术诱骗激活设备管理员**：启动后拉起系统设备管理员激活界面，利用受害者急于观看视频的心理骗取防卸载特权。
3. **L3 跨四国逾15家头部银行覆盖层精准投放**：后台轮询前台银行包名，命中澳、新、美、土主流银行时立即弹出高仿钓鱼输入界面。
4. **L4 阻断常规卸载与高门槛手动撤权**：因持有设备管理员权限导致桌面长按卸载失效，迫使普通用户须层层进入安全设置取消勾选方能清理。

## 3. 权威披露原话与界面诱骗信号
> ESET 处置指引清晰反映出设备管理员诱导的典型粘性效应：伪装 Flash Player 的银行木马一旦骗过激活窗，常规卸载即遭锁死，必须先在系统安全设置中手动剥离其管理员身份才能清除。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：直接将所有移动端自称 `Adobe Flash Player` 且申请 `BIND_DEVICE_ADMIN` 或包含多国银行包名列表的 APK 标定为高危恶意木马（移动端早已彻底淘汰 Flash）。
- **page-tagger（页面打标）**：拦截移动浏览器中弹出“下载 Flash Player APK 播放视频”的经典钓鱼横幅与下载页。
- **HSDR + 3B Agent**：对非企业管理应用申请设备管理员给出“激活后将无法直接卸载”的高亮警告，并提供一键跳转解除管理员与卸载的应急入口。

## 5. 权威一手信源
- [Android Trojan Posing as Flash Player Targets 15+ Major Banks Across Australia, New Zealand, Turkey & US Using Device Admin - SecurityWeek](https://www.securityweek.com/android-trojan-posing-flash-player-targets-banking-apps/)
