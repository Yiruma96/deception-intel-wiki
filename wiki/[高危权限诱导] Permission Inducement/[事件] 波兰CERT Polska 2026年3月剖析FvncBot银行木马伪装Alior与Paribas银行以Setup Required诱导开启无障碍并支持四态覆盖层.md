---
title: "[事件] 波兰CERT Polska 2026年3月剖析FvncBot银行木马伪装Alior与Paribas银行以Setup Required诱导开启无障碍并支持四态覆盖层"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "波兰与欧洲"
date: "2026-03"
hop: "Hop-134A"
ui_self_check: "CERT Polska 2026年3月实证FvncBot伪装波兰主流银行（Alior/Paribas），采用“假银行界面→Setup Required引导开无障碍→提示All Systems Operational”社工剧本，并支持URL、HTML、黑屏与加载中四态覆盖层。"
---

# [事件] 波兰CERT Polska 2026年3月剖析FvncBot银行木马伪装Alior与Paribas银行以Setup Required诱导开启无障碍并支持四态覆盖层

## 0. §四.4 界面诱骗一句话自检
> CERT Polska 2026年3月实证FvncBot伪装波兰主流银行（Alior/Paribas），采用“假银行界面→Setup Required引导开无障碍→提示All Systems Operational”社工剧本，并支持URL、HTML、黑屏与加载中四态覆盖层。

## 1. 事件摘要与核心载体
波兰国家CERT（CERT Polska）于2026年3月30日发布深度逆向报告《Analysis of FvncBot campaign》，完整还原活跃于波兰银行业的FvncBot Android银行木马诱骗与控屏链：全系列样本均精准仿冒波兰本地商业银行（如Alior Bank、BNP Paribas）作为前台诱饵，受害者点击启动后随即弹出“Setup Required（需要配置）”界面强引导开启无障碍服务，一旦开启便展示安抚文案“All Systems Operational（系统运行正常）”以消除戒心；其核心架构采取投放器/诱饵与真正恶意模块分离设计，且支持远端操作员动态下发URL、HTML、黑屏（black-screen）与加载中（loading）四类覆盖层掩护后台无障碍操控。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者投放高仿Alior或Paribas等波兰银行的诱饵APK诱导受害者侧载安装 → 2. 打开假银行App后立即弹出“Setup Required”引导页迫使用户前往设置开启无障碍服务 → 3. 获权后前台切换为“All Systems Operational”安抚界面，后台静默激活二阶段控屏核心 → 4. 操作员动态指令下发URL/HTML钓鱼覆盖层或黑屏/加载中遮罩掩护资金盗刷

## 3. 权威披露核心信号与界面诱骗机制
> CERT Polska 2026年3月拆解FvncBot以“Setup Required→开启无障碍→All Systems Operational”标准剧本配合URL/HTML/黑屏/加载中四态覆盖层实施网银劫持。

## 4. 3B Agent 端侧防御与检测要点
端侧page-tagger应识别仿冒银行名称的侧载包弹出“Setup Required”并直跳无障碍设置的特征，HSDR需拦截获无障碍后立即拉起全屏黑屏或加载中遮罩层的控屏操作。

## 5. 权威一手信源
- [Analysis of FvncBot campaign - CERT Polska](https://cert.pl/en/posts/2026/03/fvncbot-analysis/)
