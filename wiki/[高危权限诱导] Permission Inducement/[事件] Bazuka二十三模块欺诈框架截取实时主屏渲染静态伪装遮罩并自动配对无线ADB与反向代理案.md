---
title: "[事件] Bazuka二十三模块欺诈框架截取实时主屏渲染静态伪装遮罩并自动配对无线ADB与反向代理案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-11"
hop: "Hop-98A"
ui_self_check: "受害者下载伪装成人版TikTok（com.tiktok.premium）的加载器并按提示批准安装未知包与无障碍服务后，屏幕看似正常停留在自己刚才的手机桌面，实则那只是一张不可关闭的静态桌面截图遮罩，底下木马正自动开启无线调试配对ADB、建立反向TCP代理并中继盗刷。"
---

# [事件] Bazuka二十三模块欺诈框架截取实时主屏渲染静态伪装遮罩并自动配对无线ADB与反向代理案

## 0. §四.4 界面诱骗一句话自检
> 受害者下载伪装成人版TikTok（com.tiktok.premium）的加载器并按提示批准安装未知包与无障碍服务后，屏幕看似正常停留在自己刚才的手机桌面，实则那只是一张不可关闭的静态桌面截图遮罩，底下木马正自动开启无线调试配对ADB、建立反向TCP代理并中继盗刷。

## 1. 事件摘要与核心载体
ThreatFabric于2026年11月披露结合LLM受害者管理面板与23个按需热加载DEX模块的全功能安卓欺诈框架Bazuka：推广团伙（Traffers）分发伪装`com.tiktok.premium`等一阶段加载器释放核心编排器；一旦诱导开启AccessibilityService，当后台执行转账授权或拉取`tapread-nfc_module`贴卡中继、`proxy`反向TCP代理、`ussd`运营商指令与`push`本地伪造通知等模块时，木马先实时截取受害者当前真实主屏或锁屏画面，将其作为不可关闭的全屏静态图像覆盖在最顶层致盲机主，同时由`self_adb`模块在遮罩底下自动点开开发者选项与无线调试、截获配对PIN码完成本机ADB TLS握手驻留高特权终端控制。

## 2. 端侧交互行为链（4 阶段）
1. 联盟推广渠道投放伪装`com.tiktok.premium`的精简权限加载器绕过初审，诱导批准第三方装包拉起核心协调器并开启无障碍服务 → 2. 执行敏感操作前瞬间抓取受害者当前真实桌面或锁屏截图，置顶渲染为无法关闭的静态伪装层彻底遮蔽后台界面跳动 → 3. 在静态假桌面掩护下调用`self_adb`自动打开开发者选项与无线调试，读取屏幕6位配对PIN建立本地ADB加密连接实现抗卸载驻留 → 4. 按LLM价值评分动态下发23类子模块（含反向TCP代理、NFC贴卡读取、USSD控制、锁屏图案记录与HTML覆盖）实施精准洗劫

## 3. 权威披露原话与界面诱骗信号
> ThreatFabric与安全研究报告揭示，2026年底曝光的23模块安卓欺诈框架Bazuka在后台执行自动化盗刷或ADB提权时，会先实时截取受害者当前主屏幕或锁屏画面作为不可关闭的静态覆盖层蒙蔽视线，并在底层利用无障碍自动开启无线调试截取配对码连接本地ADB守护进程。

## 4. 3B Agent 端侧防御与检测要点
结合HSDR监测开启无障碍后立即截取当前屏幕并创建全屏不可穿透`TYPE_APPLICATION_OVERLAY`静态图像窗的“视觉冻结遮罩”特征，同时阻断`self_adb`对本机回环无线调试端口发起自动化TLS配对。

## 5. 权威一手信源
- [Bazuka: The Fraud Framework That Can Do It All (23 Modules, ADB Bridging & LLM Panel) - ThreatFabric](https://www.threatfabric.com/blogs/bazuka-the-fraud-framework-that-can-do-it-all)
- [Bazuka Android Malware Uses Fake Screen Overlays and Embedded ADB Client - The Hacker News](https://thehackernews.com/2026/11/bazuka-android-malware-uses-fake-screen.html)
