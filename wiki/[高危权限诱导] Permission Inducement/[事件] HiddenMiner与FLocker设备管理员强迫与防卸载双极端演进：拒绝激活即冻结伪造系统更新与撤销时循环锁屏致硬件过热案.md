---
title: "[事件] HiddenMiner与FLocker设备管理员强迫与防卸载双极端演进：拒绝激活即冻结伪造系统更新与撤销时循环锁屏致硬件过热案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-03"
hop: "Hop-109A"
ui_self_check: "应用启动30分钟后突然弹出设备管理员激活请求，若点击拒绝立即全屏冻结伪装“系统正在更新”逼迫就范；而一旦激活后试图进设置取消，木马则疯狂循环锁屏并满载挖矿直至手机过热损坏。"
---

# [事件] HiddenMiner与FLocker设备管理员强迫与防卸载双极端演进：拒绝激活即冻结伪造系统更新与撤销时循环锁屏致硬件过热案

## 0. §四.4 界面诱骗一句话自检
> 应用启动30分钟后突然弹出设备管理员激活请求，若点击拒绝立即全屏冻结伪装“系统正在更新”逼迫就范；而一旦激活后试图进设置取消，木马则疯狂循环锁屏并满载挖矿直至手机过热损坏。

## 1. 事件摘要与核心载体
Trend Micro 对 `FLocker`（横跨安卓手机与智能电视的勒索木马）与 `HiddenMiner`（隐蔽门罗币挖矿木马）的技术追踪，揭示了黑产围绕设备管理员（`Device Administrator`）权限在“拒授惩罚”与“撤权对抗”两个极端维度的界面操控手法。`FLocker` 为规避沙箱先静默潜伏 30 分钟再突然弹出设备管理员请求，**一旦用户点击拒绝，立即冻结整块屏幕伪造“系统更新中”假象**，迫使用户屈服或重启后再遭弹窗围堵，同时利用带 JS 接口的勒索 HTML 调用前置摄像头偷拍受害者面部展示在勒索页增强恐吓；`HiddenMiner` 则伪装 Google Play 更新诱导激活设备管理员并隐藏桌面图标，当用户进系统设置尝试取消其管理员权限时，利用 `onDisableRequested` 间隙循环锁定屏幕阻止撤权，后台不设上限榨干 CPU 挖矿导致电池鼓包与硬件损坏。

## 2. 端侧交互行为链（4 阶段）
1. **L0 延时潜伏与假Play更新诱饵**：伪装 Google Play 更新包或借垃圾短信链接侧载，`FLocker` 先校验非东欧地区并静默等待 30 分钟绕过动态沙箱。
2. **L1 拒授即冻结假系统更新逼签**：弹出系统设备管理员激活框，若受害者拒绝授权，立即渲染全屏不可交互的伪系统升级冻结画面实施心理施压。
3. **L3 摄像头偷拍恐吓与onDisableRequested循环锁屏**：`FLocker` 通过 WebView JS 接口偷拍机主照片嵌入全屏勒索页；`HiddenMiner` 则在用户尝试取消激活管理员时触发高频锁屏死循环挫败卸载。
4. **L4 跨手机电视勒索或满负荷算力榨取**：锁定智能手机与智能电视索要赎金，或在无图标隐身状态下满载运行门罗币挖矿直至设备过热故障。

## 3. 权威披露原话与界面诱骗信号
> 对比两起经典案例可见，攻击者在设备管理员授权前以“拒绝即冻结伪装系统升级”实施强迫诱导，授权后又以“尝试撤销即死循环锁屏”封死退路，甚至叠加前置摄像头实时偷拍照片强化界面心理震慑。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：检测包含 `DeviceAdminReceiver` 且同时集成 WebView `@JavascriptInterface` 静默拍照或原生 CPU 挖矿库的可疑侧载包。
- **page-tagger（页面打标）**：识别紧随用户点击“取消/拒绝设备管理员”之后立即弹出的全屏伪系统升级进度条或警务摄像头取证恐吓页。
- **HSDR + 3B Agent**：禁止非系统进程屏蔽状态栏下拉与安全模式重启提示，发现某设备管理员应用短时连续触发屏幕锁定或 CPU 持续 100% 温升异常时提供一键吊销管理员并强制卸载通道。

## 5. 权威一手信源
- [HiddenMiner Android Malware Prevents Removal of Device Administrator Privileges via Screen-Lock Trick - Trend Micro](https://www.trendmicro.com/en/research/18/c/monero-mining-hiddenminer-android-malware-can-potentially-cause-device-failure.html)
- [FLocker Mobile & Smart TV Ransomware Freezes Screen Faking System Update When Device Admin Denied - Trend Micro](https://www.trendmicro.com/ru_ru/research/16/f/flocker-ransomware-crosses-smart-tv.html)
