---
title: "[APT] Chrysaor国家级安卓监控木马借定向社工诱导侧载伪装应用实施实时界面截屏按键记录与拾音案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "中东与欧亚及拉美"
date: "2017-04"
hop: "Hop-89B"
ui_self_check: "高价值目标受定向社工消息诱导在非商店渠道手动开启未知来源侧载伪装系统或通讯辅助包后，木马隐藏痕迹并实时开启麦克风室内监听、按键记录与WhatsApp界面内容抓取。"
---

# [APT] Chrysaor国家级安卓监控木马借定向社工诱导侧载伪装应用实施实时界面截屏按键记录与拾音案

## 0. §四.4 界面诱骗一句话自检
> 高价值目标受定向社工消息诱导在非商店渠道手动开启未知来源侧载伪装系统或通讯辅助包后，木马隐藏痕迹并实时开启麦克风室内监听、按键记录与WhatsApp界面内容抓取。

## 1. 事件摘要与核心载体
Google安全团队联合Lookout披露与Pegasus同源的Android定向监控木马Chrysaor：由于未进入Google Play，攻击者完全依赖针对个人的精准社会工程诱饵欺骗数十名记者与政要手动侧载安装伪装包（冒充运营商、系统更新与WhatsApp辅助组件）；落地后借助高危权限或Superuser驻留实施全天候实时麦克风环境监听、全局键盘输入记录、屏幕快照捕获、短信劫持及远程自毁清痕。

## 2. 端侧交互行为链（4 阶段）
1. 定向发送高度定制的社会工程钓鱼链接诱导目标手动开启未知来源侧载伪装应用包 → 2. 冒充系统服务与流行通讯组件诱导批准短信、通话、麦克风与辅助监控权限 → 3. 执行抗取证检测驻留系统目录并开启ContentObserver监听聊天数据库变更 → 4. 实施实时室内语音监听、屏幕截图、键盘记录并在感知异常风险时自动触发自毁卸载

## 3. 权威披露原话与界面诱骗信号
> Identified by Google Verify Apps across targeted victim devices outside Google Play, Chrysaor relies on targeted social engineering installs to perform live audio surveillance, screenshot capture, keylogging, and message exfiltration.

## 4. 3B Agent 端侧防御与检测要点
针对高敏政企人群终端启用Google Play Protect实时扫描与端侧HSDR，强阻断非商店侧载伪系统包注册ContentObserver跨域读取加密通讯与长时静默拾音。

## 5. 权威一手信源
- [An Investigation of Chrysaor Targeted Spyware on Android](https://security.googleblog.com/2017/04/an-investigation-of-chrysaor-malware-on.html)
