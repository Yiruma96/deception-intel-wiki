---
title: "[事件] Advanced Mac Cleaner借虚假系统故障诱导安装并故意报出数百项虚构风险恐吓用户付费解锁案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-05"
hop: "Hop-88A"
ui_self_check: "受害者被网页假优化提示或捆绑安装器装入Advanced Mac Cleaner后，桌面自动弹出红色危急扫描界面声称发现数百个严重系统错误与隐私威胁，点击修复即跳高价信用卡收银台。"
---

# [事件] Advanced Mac Cleaner借虚假系统故障诱导安装并故意报出数百项虚构风险恐吓用户付费解锁案

## 0. §四.4 界面诱骗一句话自检
> 受害者被网页假优化提示或捆绑安装器装入Advanced Mac Cleaner后，桌面自动弹出红色危急扫描界面声称发现数百个严重系统错误与隐私威胁，点击修复即跳高价信用卡收银台。

## 1. 事件摘要与核心载体
Malwarebytes披露高发macOS恐吓式流氓软件PUP.Advanced Mac Cleaner：其常通过伪造网页安全警告与第三方免费软件捆绑向导在用户不知情或受误导下写入开机启动项；一旦驻留即自动弹出全屏扫描仪表盘，将正常的系统缓存文件故意判定为数百个“高危系统损坏与安全问题（Intentional False Positives）”，利用红字告警焦虑施压用户付费购买激活码。

## 2. 端侧交互行为链（4 阶段）
1. 网页虚假系统过慢弹窗与捆绑安装器诱导macOS用户点击允许装入Advanced Mac Cleaner → 2. 注册用户登录启动代理使每次开机自动在桌面置顶弹出全盘系统诊断扫描窗口 → 3. 扫描逻辑将完全正常的macOS缓存目录蓄意标红渲染为数百项严重系统故障与威胁 → 4. 用户点击立即清理修复按钮时拦截操作并弹出高额年度订阅信用卡支付界面

## 3. 权威披露原话与界面诱骗信号
> PUP.Advanced Mac Cleaner is usually installed by users under false pretences and uses intentional false positives to convince Mac users that their systems have severe problems in order to sell the software.

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger识别蓄意将正常系统缓存标红恐吓的Scareware欺诈仪表盘界面，并通过SG拦截捆绑安装器未经显式单独确认静默注册开机自启清理器。

## 5. 权威一手信源
- [PUP.Advanced Mac Cleaner Malwarebytes Threat Analysis](https://www.malwarebytes.com/blog/detections/pup-advanced-mac-cleaner)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_MagicDiskCleaner_2026Nov_ScarewareDMG_9333beaf|[sample] macOS_MagicDiskCleaner_2026Nov_ScarewareDMG_9333beaf（2026-11-10 最新假磁盘清理实样Magic Disk Cleaner 5.0.2.dmg：6.63MB无公证DMG诱骗开启磁盘权限与凭据窃密）]]（`sha256:9333beaf8398` · 本地实样已落盘）
- [[samples/[sample] macOS_MacPowerSuite_2025Aug_FireebokOptimizerDMG_e2395897|[sample] macOS_MacPowerSuite_2025Aug_FireebokOptimizerDMG_e2395897（2025-08-15 假系统优化套件Mac_PowerSuite.dmg：4.53MB经fireebok[.]com分发诱导管理员授权与持续扫描恐吓）]]（`sha256:e23958971d44` · 本地实样已落盘）
