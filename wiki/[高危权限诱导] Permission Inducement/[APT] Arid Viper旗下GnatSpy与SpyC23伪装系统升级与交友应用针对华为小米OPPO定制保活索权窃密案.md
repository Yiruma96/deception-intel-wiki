---
title: "[APT] Arid Viper旗下GnatSpy与SpyC23伪装系统升级与交友应用针对华为小米OPPO定制保活索权窃密案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "中东"
date: "2025-04"
hop: "Hop-89B"
ui_self_check: "中东目标在社交诱饵引导下安装伪装成APP-UPGRADE系统升级或私密交友的安卓应用，程序识别华为、小米或OPPO机型弹出定制权限与后台自启引导页，获权后静默录制双向通话。"
---

# [APT] Arid Viper旗下GnatSpy与SpyC23伪装系统升级与交友应用针对华为小米OPPO定制保活索权窃密案

## 0. §四.4 界面诱骗一句话自检
> 中东目标在社交诱饵引导下安装伪装成APP-UPGRADE系统升级或私密交友的安卓应用，程序识别华为、小米或OPPO机型弹出定制权限与后台自启引导页，获权后静默录制双向通话。

## 1. 事件摘要与核心载体
SentinelOne披露APT组织Arid Viper跨越多代演进的安卓间谍家族群（FrozenCell、GnatSpy至新版SpyC23）：攻击者将木马伪装成APP-UPGRADE更新包或加密交友聊天应用诱导目标侧载，专门内置Panda等厂商适配类库精准识别华为、OPPO与小米定制ROM，针对性引导用户批准通知、录音、存储及OEM后台自启白名单权限，调用原生库libcallrecfix.so持续窃取双向通话录音与文档。

## 2. 端侧交互行为链（4 阶段）
1. 定向社交工程引流目标下载伪装成APP-UPGRADE系统升级或私密聊天软件的安装包 → 2. 检测终端硬件品牌加载针对华为、小米与OPPO定制系统的专属权限与保活适配逻辑 → 3. 弹出伪装升级配置界面诱导用户批准通话录音、通讯录短信读取及厂商后台免杀白名单 → 4. 加载多架构原生库libcallrecfix.so静默录制全部语音通话并经分块上传服务回传C2

## 3. 权威披露原话与界面诱骗信号
> Arid Viper's SpyC23 and GnatSpy Android spyware masquerade as chat and APP-UPGRADE applications, importing manufacturer-specific functions targeting Huawei, Oppo, and Xiaomi devices to maintain persistence and record phone calls via libcallrecfix.so.

## 4. 3B Agent 端侧防御与检测要点
在国产OEM定制系统端侧结合SG + HSDR重点识别侧载应用调用厂商私有自启管理Intent跳转白名单设置页并加载外部原生通话录音库的行为。

## 5. 权威一手信源
- [Arid Viper's Nest of SpyC23 and GnatSpy Malware Targets Android Devices with OEM Adaptations](https://www.sentinelone.com/labs/arid-viper-apts-nest-of-spyc23-malware-continues-to-target-android-devices/)
