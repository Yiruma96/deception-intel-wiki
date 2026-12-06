---
title: "[APT] 南亚Confucius组织SunBird与Hornbill伪装谷歌安全框架诱授设备管理员与无障碍抓取WhatsApp聊天与通知案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "南亚（巴基斯坦等）"
date: "2021-02"
hop: "Hop-93A"
ui_self_check: "目标人员安装伪装成“Google Security Framework”或本地新闻体育的应用并按提示开启设备管理员与无障碍服务后，WhatsApp与BBM界面聊天的每条消息、联系人、语音条及状态栏通知均被实时抓取打包上传。"
---

# [APT] 南亚Confucius组织SunBird与Hornbill伪装谷歌安全框架诱授设备管理员与无障碍抓取WhatsApp聊天与通知案

## 0. §四.4 界面诱骗一句话自检
> 目标人员安装伪装成“Google Security Framework”或本地新闻体育的应用并按提示开启设备管理员与无障碍服务后，WhatsApp与BBM界面聊天的每条消息、联系人、语音条及状态栏通知均被实时抓取打包上传。

## 1. 事件摘要与核心载体
Lookout揭露南亚APT组织Confucius投入定向情报战的两款安卓间谍武器SunBird与Hornbill：伪装成虚构系统组件“Google Security Framework”、地区新闻或宗教工具定向投递，启动后诱导目标授予Device Administrator设备管理员防卸载特权与AccessibilityService无障碍服务；获权后利用无障碍直接遍历读取WhatsApp、BlackBerry Messenger（BBM）及IMO聊天窗口文本、联系人与实时通知栏消息，同时采集WhatsApp本地语音备忘录、通话录音、相机偷拍与屏幕截图压缩回传C2。

## 2. 端侧交互行为链（4 阶段）
1. 定向投递伪装“Google Security Framework”及地区资讯应用的安装包诱导目标人员侧载运行 → 2. 首屏连续诱导批准激活设备管理员权限与AccessibilityService无障碍辅助功能 → 3. 借助无障碍服务实时爬取WhatsApp与BBM会话界面消息节点树、通讯录及顶栏新消息通知 → 4. 同步开启通话与环境录音、摄像头抓拍及屏幕截图存入本地SQLite库定期打包ZIP外传

## 3. 权威披露原话与界面诱骗信号
> Lookout威胁情报报告披露，Confucius组织旗下的SunBird与Hornbill伪装成Google Security Framework等应用诱导开启设备管理员与无障碍权限，专门利用无障碍抓取WhatsApp及BBM消息正文、通知内容与语音文件。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR直接拦截非Google签名的第三方APK冒用Google Security Framework名称申请设备管理员与无障碍服务并跨进程读取加密通讯软件UI文本节点。

## 5. 权威一手信源
- [Lookout Discovers Novel Confucius APT Android Spyware SunBird & Hornbill Scraping WhatsApp via Accessibility](https://www.lookout.com/threat-intelligence/article/lookout-discovers-novel-confucius-apt-android-spyware-linked-to-india-pakistan-conflict)
