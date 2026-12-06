---
title: "[事件] 韩国假杀毒软件诱饵揭出KevDroid安卓远控木马诱导授予通话与短信权限全程窃听双向电话录音案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "韩国与东亚地区"
date: "2018-04"
hop: "Hop-106A"
ui_self_check: "韩国用户在手机上安装伪装移动反病毒安全卫士的应用并按安全体检提示授予电话、通讯录与短信权限后，木马不仅搜刮全量历史通信记录，还利用内置开源通话录音模块将用户每一通电话秘密录制外传（旧机型甚至并发触发内核提权）。"
---

# [事件] 韩国假杀毒软件诱饵揭出KevDroid安卓远控木马诱导授予通话与短信权限全程窃听双向电话录音案

## 0. §四.4 界面诱骗一句话自检
> 韩国用户在手机上安装伪装移动反病毒安全卫士的应用并按安全体检提示授予电话、通讯录与短信权限后，木马不仅搜刮全量历史通信记录，还利用内置开源通话录音模块将用户每一通电话秘密录制外传（旧机型甚至并发触发内核提权）。

## 1. 事件摘要与核心载体
Cisco Talos与韩国EST Security联合调查一起以**虚假Android防病毒软件（Fake Antivirus）**为前端诱饵的定向远控监控行动，由此揭开新型Android远控木马`KevDroid`（同C2服务器还托管了滥用合法全球数据流网络`PubNub` API通信的跨平台`PubNubRAT`）：攻击者针对韩国移动用户对终端安全体检工具的信任，诱导安装披着杀毒软件外衣的KevDroid变种并在初始化扫描界面索取通讯录、短信、通话记录与麦克风录音权限；一旦获批，两个变种均利用改编自GitHub开源项目的通话录音引擎静默录制受害者所有双向语音通话、每10秒轮询回传敏感隐私数据，且其中一个变种还内置root提权模块企图夺取底层最高系统控制权。

## 2. 端侧交互行为链（4 阶段）
1. 将`KevDroid`远控木马包装为韩国本地化移动杀毒防护软件，诱导目标用户下载侧载启动 → 2. 借“病毒查杀与来电安全防护”界面话术诱导用户批准通话状态、录音、短信与通讯录访问权限 → 3. 挂载内置通话录音模块秘密录制机主每一通呼入呼出语音电话，并尝试在未修补机型触发本地root提权 → 4. 将窃取的通话音频、短信、联系人与通话历史经HTTP POST持续回传至同时托管`PubNubRAT`的指控服务器

## 3. 权威披露原话与界面诱骗信号
> Cisco Talos调查报告披露，伪装成韩国Android防病毒软件的KevDroid远控木马通过诱导获取敏感通信权限（部分变种结合本地root提权），窃取联系人、短信与通话记录并全程静默录制受害者的语音通话。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG + HSDR层对未列入权威AV认证白名单的侧载“杀毒/清理卫士”应用实施严苛行为审计：凡假借安全扫描名义索取通话录音（`CAPTURE_AUDIO_OUTPUT`/`MIC`于`CALL_STATE_OFFHOOK`期间激活）与短信外传者直接按伪杀软RAT拦截。

## 5. 权威一手信源
- [Fake AV Investigation Unearths KevDroid Android RAT Recording Phone Calls & Stealing SMS - Cisco Talos](https://blog.talosintelligence.com/fake-av-investigation-unearths-kevdroid/)
