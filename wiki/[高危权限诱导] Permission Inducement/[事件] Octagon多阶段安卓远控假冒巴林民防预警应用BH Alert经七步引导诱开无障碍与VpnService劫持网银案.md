---
title: "[事件] Octagon多阶段安卓远控假冒巴林民防预警应用BH Alert经七步引导诱开无障碍与VpnService劫持网银案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "巴林与中东"
date: "2026-08"
hop: "Hop-108A"
ui_self_check: "伪装国家民防应急预警应用在首次启动时弹出长达七步的系统权限配置向导，催促开启无障碍服务并授权建立本地VPN连接，用户在公共安全焦虑驱动下逐项放行。"
---

# [事件] Octagon多阶段安卓远控假冒巴林民防预警应用BH Alert经七步引导诱开无障碍与VpnService劫持网银案

## 0. §四.4 界面诱骗一句话自检
> 伪装国家民防应急预警应用在首次启动时弹出长达七步的系统权限配置向导，催促开启无障碍服务并授权建立本地VPN连接，用户在公共安全焦虑驱动下逐项放行。

## 1. 事件摘要与核心载体
Zimperium 与 K7 Security 联合披露多阶段安卓远控木马 `Octagon` 定向攻击中东地区用户。攻击者高仿巴林官方民防与公共安全预警软件 `BH Alert` 分发侧载安装包；主壳 APK 故意在 `AndroidManifest.xml` 中留空关键类声明逃避静态扫描，启动后从 `assets` 目录提取伪装成字体文件的 RC4 加密载荷经 `DexClassLoader` 内存加载，再通过精心设计的 7 步新手引导界面诱骗受害者授予无障碍服务与 `VpnService` 隧道权限，并在内存中释放子 APK 窃取锁屏 PIN 与网银凭据。

## 2. 端侧交互行为链（4 阶段）
1. **L0 应急预警伪装投递**：通过钓鱼渠道推送伪装官方民防应用 `BH Alert` 的精简壳 APK，诱导用户允许未知来源侧载安装。
2. **L1–L2 七步渐进式权限诱导**：内存加载主模块后渲染 7 步安全通知初始化向导，声称接收实时紧急警报必须开启无障碍辅助与安全网络通道，引导跳转系统设置放行 `AccessibilityService` 与 `VpnService`。
3. **L3 流量劫持与内存子包派生**：借助本地 `VpnService` 框架拦截并检查金融应用网络通信，同时在内存中静默装载二级子 APK 持续监听真实锁屏界面。
4. **L4 锁屏密码与网银收割**：利用无障碍节点遍历记录屏幕文本、键盘敲击与解锁 PIN 码，自动化点击操作完成账户接管。

## 3. 权威披露原话与界面诱骗信号
> 安全分析指出，Octagon 摒弃在主包直接堆砌敏感代码的传统做法，利用字体资源藏匿 RC4 加密 DEX，并以高度拟真的七步新手指引话术分摊高危权限心理阻抗，串联无障碍按键记录与 VpnService 流量劫持双通道窃取银行凭据。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：检测 `AndroidManifest.xml` 存在悬空组件引用且 `assets` 内字体资源熵值异常并伴随 `DexClassLoader` 调用的壳包特征。
- **page-tagger（页面打标）**：识别政务预警题材向导页连续跳转无障碍设置与 `VpnService.prepare()` 授权框的跨语义组合。
- **HSDR + 3B Agent**：对非商店来源民生预警应用同会话申请 `AccessibilityService` 与 `BIND_VPN_SERVICE` 触发高危拦截并提示官方渠道核验。

## 5. 权威一手信源
- [Rapid Response: Zimperium Secures Mobile Endpoints Against Octagon Android Malware - Zimperium](https://zimperium.com/blog/rapid-response-zimperium-secures-mobile-endpoints-against-octagon-android-malware)
- [Cyber Threat Monitor Report Q2 2026-27: Octagon BH Alert Lure, VPN Framework & Child APK Accessibility Abuse - K7 Security](https://resources.k7computing.com/wp-content/uploads/2026/10/K7_CTM_Q2_2026-27.pdf)
