---
title: "[事件] Viking Horde伪装Google Play热门休闲手游Viking Jump诱导安装构建代理点击与Root防删僵尸网络案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2016-05"
hop: "Hop-89A"
ui_self_check: "玩家从Google Play下载排行靠前的休闲跳跃游戏Viking Jump正常游玩时，后台静默创建本地代理转发连接实施广告点击欺诈并在已Root设备上植入无法手动卸载的系统级后门。"
---

# [事件] Viking Horde伪装Google Play热门休闲手游Viking Jump诱导安装构建代理点击与Root防删僵尸网络案

## 0. §四.4 界面诱骗一句话自检
> 玩家从Google Play下载排行靠前的休闲跳跃游戏Viking Jump正常游玩时，后台静默创建本地代理转发连接实施广告点击欺诈并在已Root设备上植入无法手动卸载的系统级后门。

## 1. 事件摘要与核心载体
Check Point披露潜伏在Google Play热门免费手游Viking Jump（下载量达5万至10万次）等五款应用中的新型僵尸网络Viking Horde：玩家被正常游戏关卡界面吸引下载运行后，应用在非Root设备上建立代理IP转发连接伪造真实广告点击并可发起DDoS与垃圾短信攻击，在Root设备上则额外部署系统分区守护组件彻底阻断用户手动卸载。

## 2. 端侧交互行为链（4 阶段）
1. 将恶意桥头堡组件嵌入休闲手游Viking Jump等应用绕过扫描上架Google Play → 2. 玩家下载并正常体验前台游戏画面掩护后台C2注册与设备Root状态探测 → 3. 在普通终端上建立代理IP中继通道模拟点击欺诈广告并待命执行DDoS与短信群发 → 4. 在高权限终端下发二阶段载荷写入系统目录篡改权限阻止用户通过应用管理卸载

## 3. 权威披露原话与界面诱骗信号
> Uncovered on Google Play inside popular games like Viking Jump, Viking Horde creates a botnet using proxied IP addresses to disguise ad clicks, send spam messages, and on rooted devices deliver payloads impossible to remove manually.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR检测手游客户端内嵌与游戏逻辑无关的代理中继Socket组件及运行期拉取二阶段可执行载荷的僵尸网络驻留行为。

## 5. 权威一手信源
- [Viking Horde: A New Type of Android Botnet Malware on Google Play](https://blog.checkpoint.com/research/viking-horde-a-new-type-of-android-malware-on-google-play/)
