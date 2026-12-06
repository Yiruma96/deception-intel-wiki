---
title: "[事件] Glitch SPY伪装波兰租房平台借Brokewell加载器诱开未知来源与无障碍启动隐蔽远程浏览器案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "波兰与欧洲"
date: "2026-06"
hop: "Hop-99A"
ui_self_check: "租客访问波兰房屋租赁网站下载看房APK，按首屏提示批准“允许安装未知应用”释放二阶段程序并开启无障碍服务后，桌面图标立即消失，攻击者通过70余条指令操控隐蔽远程浏览器、篡改剪贴板钱包地址并能一键将全机文件加密为.enc。"
---

# [事件] Glitch SPY伪装波兰租房平台借Brokewell加载器诱开未知来源与无障碍启动隐蔽远程浏览器案

## 0. §四.4 界面诱骗一句话自检
> 租客访问波兰房屋租赁网站下载看房APK，按首屏提示批准“允许安装未知应用”释放二阶段程序并开启无障碍服务后，桌面图标立即消失，攻击者通过70余条指令操控隐蔽远程浏览器、篡改剪贴板钱包地址并能一键将全机文件加密为.enc。

## 1. 事件摘要与核心载体
Cyble与Zimperium于2026年6月底联合披露借虚假波兰房产租赁门户（`tutaj-dompl[.]com`）定向传播的新兴安卓远控与勒索窃密平台Glitch SPY：受害者点击房源应用下载链接首先落地知名的`Brokewell Android Loader`作为一阶段释放器，首屏诱导用户批准“安装未知来源应用”权限以静默部署二阶段Glitch SPY核心包；随后强制诱导开启AccessibilityService无障碍辅助服务，一旦获批即自动放行录屏、麦克风、短信与存储等全套权限并抹除桌面图标且拦截卸载操作，向攻击者开放逾70项远控指令——不仅包含实时屏幕串流、剪贴板加密货币地址掉包（Crypto Clipper）与静默远程浏览器（Remote Browser），还内置将外置存储文件全量加密为`.enc`并彻底粉碎原文件的破坏模块。

## 2. 端侧交互行为链（4 阶段）
1. 架设波兰本地化租房信息钓鱼网站，诱导急需找房的用户侧载伪装看房客户端的`Brokewell`一阶段加载器 → 2. 加载器第一时间弹窗请求开启未知来源应用安装权，获批后落地二阶段载荷并强索AccessibilityService无障碍权限 → 3. 滥用无障碍自动点击批准音视频、短信与全盘文件权限，立即隐藏应用图标并常驻监控设置页阻止用户卸载 → 4. 驱动70余条C2指令执行实时控屏、剪贴板币址替换与隐蔽远程浏览会话复用，并支持全盘`.enc`加密毁数勒索

## 3. 权威披露原话与界面诱骗信号
> Cyble与Zimperium威胁快报披露，Glitch SPY伪装波兰房产租赁应用经Brokewell加载器投递，诱导用户开启未知来源安装与无障碍服务以自授全套监控权限，提供超70项远控命令、剪贴板盗币、隐蔽远程浏览器及全盘.enc加密删档能力。

## 4. 3B Agent 端侧防御与检测要点
结合SG精准识别`Brokewell Loader`会话式解包特征，并由HSDR阻断侧载租房/生活服务类应用获授无障碍后立即调用隐藏图标接口、剪贴板高频改写及批量覆写外部存储文件扩展名为`.enc`的行为。

## 5. 权威一手信源
- [Glitch SPY: Android RAT with 70+ Commands & Hidden Remote Browser Distributed via Fake Polish Rental App - Cyble](https://cyble.com/blog/glitch-spy-rat-distributed-via-fake-polish-app/)
- [Rapid Response: Brokewell Android Loader Delivering Glitch SPY RAT Abusing Accessibility - Zimperium](https://zimperium.com/blog/rapid-response-zimperium-delivers-immediate-coverage-for-emerging-glitch-spy-rat-campaign)
