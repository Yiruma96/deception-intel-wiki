---
title: "[事件] 巴西CriminalMW与WebDroid克隆Google Play商店钓鱼页诱导安装并借无障碍实施PIX自动转账案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "巴西与拉美"
date: "2024-02"
hop: "Hop-97A"
ui_self_check: "巴西储户点击社交广告进入外观与Google Play官方商店一模一样的网页点击“安装”按钮，实则下载侧载APK并按引导开启无障碍服务，结果打开手机银行时被新型覆盖层遮蔽视线并在后台通过ATS自动转空PIX余额。"
---

# [事件] 巴西CriminalMW与WebDroid克隆Google Play商店钓鱼页诱导安装并借无障碍实施PIX自动转账案

## 0. §四.4 界面诱骗一句话自检
> 巴西储户点击社交广告进入外观与Google Play官方商店一模一样的网页点击“安装”按钮，实则下载侧载APK并按引导开启无障碍服务，结果打开手机银行时被新型覆盖层遮蔽视线并在后台通过ATS自动转空PIX余额。

## 1. 事件摘要与核心载体
Cyble与Zimperium追踪拉美高发移动银行欺诈生态披露：与GoatRAT、FantasyMW同属巴西开发者团伙（在核心人员被捕后迅速重塑品牌为WebDroid）的月租5000美元MaaS木马CriminalMW，专门构建高度逼真的虚假Google Play商店Web钓鱼页分发APK，使受害者误以为正在从官方应用市场安全安装应用而放松对未知来源与权限索取的警惕；一旦诱导开启AccessibilityService无障碍服务，木马立即针对10家巴西主流银行启用自动转账系统（ATS）框架与新型覆盖层，捕获会话凭据后直接在受害者本机自动化操控PIX即时支付接口完成秒级资金划转。

## 2. 端侧交互行为链（4 阶段）
1. 投放像素级仿冒Google Play官方应用详情页的钓鱼网站，点击“Install”实则触发浏览器直接下载恶意APK → 2. 借假商店背书诱导用户放行侧载安装，并在启动首屏以“安全组件初始化”话术强索无障碍辅助服务权限 → 3. 持续监听10款巴西主流银行App前台启动事件，瞬时渲染定制覆盖层截获账户解锁口令与会话态 → 4. 调用内置ATS自动转账引擎，在遮罩掩护下由无障碍自动点击填写收款PIX密钥与金额完成端侧静默盗刷

## 3. 权威披露原话与界面诱骗信号
> Cyble与Zimperium移动金融欺诈报告指出，CriminalMW（后重塑为WebDroid）利用伪造的Google Play商店网页诱骗巴西用户下载安装并开启无障碍权限，结合新型覆盖层与ATS自动转账框架针对十家本地银行实施PIX即时支付盗刷。

## 4. 3B Agent 端侧防御与检测要点
通过page-tagger实时识别非`play.google.com`域名却1:1复刻Google Play安装按钮与评分布局的侧载落地页，并由HSDR在PIX转账确认页拦截无障碍自动化坐标点击与控件填单。

## 5. 权威一手信源
- [The Fate of the CriminalMW Group and WebDroid Rebranding Targeting Brazilian PIX via Fake Play Store - Cyble](https://cyble.com/blog/the-fate-of-the-criminalmw-group-endgame-or-a-new-rebranding-journey/)
- [Mobile Fraud in 2026: GoatRat, PixBankBot & ATS Malware Targeting Mobile Banking in LATAM - Zimperium](https://zimperium.com/blog/mobile-fraud-in-2026-malware-is-actively-targeting-mobile-banking-apps-in-latam)
