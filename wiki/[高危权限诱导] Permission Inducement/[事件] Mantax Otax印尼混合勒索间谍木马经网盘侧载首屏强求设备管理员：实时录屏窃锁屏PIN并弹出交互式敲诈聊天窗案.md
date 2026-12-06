---
title: "[事件] Mantax Otax印尼混合勒索间谍木马经网盘侧载首屏强求设备管理员：实时录屏窃锁屏PIN并弹出交互式敲诈聊天窗案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "印度尼西亚"
date: "2026-09"
hop: "Hop-110A"
ui_self_check: "经第三方网盘分享链接诱导手动侧载安装APK，打开首屏立即强制拉起系统设备管理员（Device Administrator）激活窗，获权后同步窃取锁屏PIN、录屏加密文件并弹出双向敲诈聊天界面。"
---

# [事件] Mantax Otax印尼混合勒索间谍木马经网盘侧载首屏强求设备管理员：实时录屏窃锁屏PIN并弹出交互式敲诈聊天窗案

## 0. §四.4 界面诱骗一句话自检
> 经第三方网盘分享链接诱导手动侧载安装APK，打开首屏立即强制拉起系统设备管理员（Device Administrator）激活窗，获权后同步窃取锁屏PIN、录屏加密文件并弹出双向敲诈聊天界面。

## 1. 事件摘要与核心载体
Zimperium zLabs 披露关联印尼威胁行为体的高侵扰性移动混合木马 `Mantax Otax`，首次将全功能间谍监控与实时对话式移动端勒索深度合体。攻击者通过社交私信与钓鱼消息传播托管在第三方文件分享平台的独立 APK 诱导用户手动侧载；应用首次启动即向受害者发起设备管理员（`Device Administrator`）授权请求以锁死防卸载权限，继而在后台实施实时屏幕录制、窃取锁屏 PIN、浏览器历史、通讯录、通话记录、短信与偷拍照片，在较旧安卓版本上执行本地文件加密后，立即接管手机前台界面弹出交互式实时聊天门户（Interactive On-Screen Chat Portal），由黑产人员在线同步发起双重勒索谈判。

## 2. 端侧交互行为链（4 阶段）
1. **L0 第三方网盘链接与私信侧载诱导**：通过即时通讯与钓鱼文案分发托管于公共文件分享平台的独立 APK，绕过官方应用商店审核。
2. **L1 首屏强制索要设备管理员权限**：应用安装打开后直接触发系统 `Device Administrator` 激活界面，诱骗用户点击激活以防事后卸载。
3. **L3 全维度隐私窃密与静默录屏**：在后台持续实时录制屏幕、窃取设备锁屏 PIN、短信、通话记录、通讯录、浏览历史并擅自拍照上传。
4. **L4 本地文件加密叠加实时在线敲诈聊天窗**：加密用户文件后强制改写前台界面弹出专属聊天窗口，黑产坐席在线以公开私密照与解锁数据实施双重勒索。

## 3. 权威披露原话与界面诱骗信号
> Zimperium 分析指出，Mantax Otax 打破了传统间谍软件与移动端勒索软件的边界，以首屏设备管理员授权为支点，将实时录屏窃密、本地加密与屏内双向勒索聊天窗整合进同一条移动攻击链。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：检测侧载包同时申请 `BIND_DEVICE_ADMIN`、文件遍历加密例程、前置摄像头静默拍摄及内嵌双向即时通讯 WebView 的复合特征。
- **page-tagger（页面打标）**：对第三方网盘下载的新装应用首屏即强拉系统设备管理员激活面板或弹出倒计时勒索聊天窗的行为直接高危拦截。
- **HSDR + 3B Agent**：在消费类应用申请设备管理员时强制弹出中文风险透视卡，阻断未知进程批量重写外部存储文件并保留安全模式撤权引导。

## 5. 权威一手信源
- [Mantax Otax: Indonesian Mobile Ransomware with Spyware Integration, Device Admin Request & On-Screen Extortion Chat - Zimperium](https://zimperium.com/blog/mantax-otax-indonesian-mobile-ransomware-with-spyware-integration)
