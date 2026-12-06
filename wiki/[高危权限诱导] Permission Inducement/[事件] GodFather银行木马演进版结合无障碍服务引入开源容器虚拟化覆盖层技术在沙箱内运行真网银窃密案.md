---
title: "[事件] GodFather银行木马演进版结合无障碍服务引入开源容器虚拟化覆盖层技术在沙箱内运行真网银窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球金融市场"
date: "2025-08"
hop: "Hop-107A"
ui_self_check: "受害者侧载伪装工具并按向导开启无障碍服务后，点击桌面图标打开的不再是独立运行的系统正版手机银行，而是运行在GodFather内置虚拟化容器（Virtualization-Based Overlay）中的真实银行实例，所有输入口令、短信推送与屏幕操作在容器内被完全透明劫持。"
---

# [事件] GodFather银行木马演进版结合无障碍服务引入开源容器虚拟化覆盖层技术在沙箱内运行真网银窃密案

## 0. §四.4 界面诱骗一句话自检
> 受害者侧载伪装工具并按向导开启无障碍服务后，点击桌面图标打开的不再是独立运行的系统正版手机银行，而是运行在GodFather内置虚拟化容器（Virtualization-Based Overlay）中的真实银行实例，所有输入口令、短信推送与屏幕操作在容器内被完全透明劫持。

## 1. 事件摘要与核心载体
Recorded Future在《2025上半年恶意软件与漏洞趋势报告》中重点披露了老牌Android银行木马`GodFather`在端侧界面劫持架构上的代际突破：传统WebView HTML钓鱼覆盖层容易因界面版本滞后或缺少个性化预登录信息被警惕储户识破；2025年6月捕获的新一代`GodFather`变种在继续诱导受害者开启**Android无障碍服务（Accessibility Services）**、拦截短信与推送通知、开启录屏录音及OCR图像扫描的基础上，创新引入了结合开源沙箱引擎的**基于应用级虚拟化的覆盖劫持技术（Virtualization-Based Overlay）**——将受害者手机上的正版银行APK直接挂载进木马自控的虚拟化容器环境中运行，使受害者看到100%真实的实时银行界面，而木马作为宿主容器在底层全透明挂钩一切输入、网络与界面状态完成本机盗转（On-Device Fraud）。

## 2. 端侧交互行为链（4 阶段）
1. 诱导用户侧载伪装实用程序并通过分步引导开启Android无障碍服务与通知、存储读取特权 → 2. 扫描本机已安装的手机银行与加密钱包包名，利用内置开源Android应用虚拟化框架将真银行APK克隆加载进木马私有容器 → 3. 利用无障碍服务劫持用户点击真银行图标的启动意图（或替换快捷方式），无缝切入容器内运行的真实银行界面 → 4. 储户在毫无破绽的真网银UI中正常登录交易，宿主木马在虚拟化进程空间内直接截获明文凭据、推送通知OTP并接管会话实施本机盗刷

## 3. 权威披露原话与界面诱骗信号
> Recorded Future半年期威胁趋势报告指出，Android银行木马GodFather在滥用无障碍服务、拦截短信与推送通知及OCR图像扫描的基础上，于2025年6月率先引入基于开源框架的虚拟化覆盖技术（virtualization-based overlay）以深度实施本机欺诈。

## 4. 3B Agent 端侧防御与检测要点
针对突破传统`SYSTEM_ALERT_WINDOW`检测的应用虚拟化劫持（VirtualApp/双开引擎滥用），端侧SG静态扫描须严禁非认证侧载包内嵌多开虚拟化引擎（`libva++`/`BinderProxy`挂钩），且手机银行启动时须通过`Play Integrity`与父进程/类加载器路径校验拒绝在第三方虚拟容器内运行。

## 5. 权威一手信源
- [H1 2025 Malware and Vulnerability Trends: GodFather Android Trojan Introducing Virtualization-Based Overlay & Accessibility Abuse - Recorded Future](https://www.recordedfuture.com/research/h1-2025-malware-and-vulnerability-trends)
