---
title: "[事件] PyStealer采用临时签名将macOS窃密应用捆绑包伪装成PDF文档诱导点击越过安全警告运行案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-12"
hop: "Hop-90A"
ui_self_check: "受害者下载标有业务名称且显示PDF图标的文件双击打开时，未注意其真实身份为Ad-Hoc临时签名的macOS应用捆绑包，按引导点击越过系统安全告警后即遭一次性无驻留窃密。"
---

# [事件] PyStealer采用临时签名将macOS窃密应用捆绑包伪装成PDF文档诱导点击越过安全警告运行案

## 0. §四.4 界面诱骗一句话自检
> 受害者下载标有业务名称且显示PDF图标的文件双击打开时，未注意其真实身份为Ad-Hoc临时签名的macOS应用捆绑包，按引导点击越过系统安全告警后即遭一次性无驻留窃密。

## 1. 事件摘要与核心载体
Objective-See在2024年度macOS恶意软件报告中披露PyStealer窃密战役：攻击者弃用持久化后门，将基于Python打包的轻量信息窃密器封装为携带Ad-Hoc临时签名的macOS .app应用捆绑包，并赋予逼真的PDF文档图标与诱饵命名；一旦受害者误以为打开PDF阅读器需要放行安全提示而手动点击允许运行，程序瞬间搜刮浏览器会话、密码与加密钱包回传且不留开机启动项以逃避事后排查。

## 2. 端侧交互行为链（4 阶段）
1. 投递携带Ad-Hoc临时签名并替换成高清PDF文档图标的PyStealer应用捆绑包 → 2. 受害者在访达中误认其为待审阅PDF文档双击触发macOS未公证应用安全提示 → 3. 结合紧迫业务沟通话术诱导受害者在系统安全设置或右键菜单中手动点击确认打开 → 4. 采取无持久化即窃即走策略瞬间打包浏览器Cookie、保存密码与本地钱包上传C2

## 3. 权威披露原话与界面诱骗信号
> Disguised with a PDF icon, PyStealer is not a PDF document at all, but rather an ad-hoc signed macOS application; if the user is tricked into opening the item and clicking through the macOS security warnings, it steals credentials without persisting.

## 4. 3B Agent 端侧防御与检测要点
结合SG + page-tagger对Ad-Hoc临时签名且图标资源为PDF/Word文档样式的.app捆绑包在访达与安全设置放行页标注“伪装文档的可执行程序”红字强预警。

## 5. 权威一手信源
- [The Mac Malware of 2024: PyStealer Ad-Hoc Signed Fake PDF Application](https://objective-see.org/downloads/MacMalware_2024.pdf)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_Covid_UPXFakeAppleTracker_78318061|[sample] macOS_Covid_UPXFakeAppleTracker_78318061（SentinelOne披露OSX.Covid 704KB UPX加壳样本：借疫情热点冒充苹果官方组件投毒macOS）]]（`sha256:783180617285` · 本地实样已落盘）
- [[samples/[sample] macOS_Pwnet_UPXFontFixDropper_9a879286|[sample] macOS_Pwnet_UPXFontFixDropper_9a879286（OSX.Pwnet UPX加壳僵尸后门：假字体修复包fontfix.zip投放与LaunchAgents持久化）]]（`sha256:9a8792864ac0` · 本地实样已落盘）
- [[samples/[sample] macOS_Revir_FakeImageDMGDropper_b1e52289|[sample] macOS_Revir_FakeImageDMGDropper_b1e52289（OSX.Revir/Imuler伪装图像与DMG文档双载体诱点执行并拉取二阶段后门）]]（`sha256:b1e52289977e` · 本地实样已落盘）
