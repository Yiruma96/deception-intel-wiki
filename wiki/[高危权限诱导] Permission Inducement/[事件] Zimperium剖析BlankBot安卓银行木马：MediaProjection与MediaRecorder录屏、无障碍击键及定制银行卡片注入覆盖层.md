# [事件] Zimperium剖析BlankBot安卓银行木马：MediaProjection与MediaRecorder录屏、无障碍击键及定制银行卡片注入覆盖层

- **追踪批次**：`Hop-166A`
- **涉及地区**：中东/欧洲（土耳其为主）
- **披露/更新时间**：2024-08
- **§0 准入自检**：Zimperium分析报告剖析BlankBot安卓银行木马（主攻土耳其用户）：伪装合法实用工具诱导授予高危权限，综合滥用MediaProjection与MediaRecorder实时录屏录像（A6）、无障碍服务全量击键记录与远程唤醒/卸载控制（A1），以及高仿定制注入覆盖层窃取银行账密、支付卡与锁屏图案（A5）。

## 1. 机制与诱骗面综述

依据Zimperium发布的《BlankBot: A New Android Banking Trojan Cannot Evade on Device Machine Learning Protection》分析报告：BlankBot通过伪装日常实用工具APK诱导受害者侧载并授予一揽子高危交互权限，进而通过WebSocket长连接接受C2实时操控。其四大核心能力构成完整的端侧金融收割闭环：（1）调用`MediaProjection`与`MediaRecorder` API持续录制屏幕视频与截取图像；（2）借Android无障碍服务全天候记录用户击键输入；（3）支持远端C2指令远程唤醒设备、启动或卸载指定应用；（4）投放高度定制的假输入框覆盖层（Custom Injections）精准模仿目标银行界面套取登录凭据、银行卡信息与锁屏图案。

## 2. 端侧四阶段交互链

1. 受害者下载并侧载安装伪装为日常实用工具的BlankBot APK → 2. 应用在启动向导中连环诱导授予无障碍服务、悬浮窗与`MediaProjection`屏幕录制同意框 → 3. 获权后BlankBot建立WebSocket远控信道，一方面借无障碍记录击键与拦截短信，另一方面借`MediaProjection`+`MediaRecorder`静默录屏 → 4. 受害者打开网银时木马覆盖定制假输入框窃取账密、卡号与锁屏图案，并支持攻击者远程唤醒设备实施盗刷

## 3. 核心要点提炼

> BlankBot将`MediaProjection`+`MediaRecorder`持续录像、无障碍击键/远程唤醒与定制银行注入覆盖层集于一体，是典型的A1+A5+A6三联银行木马样本。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应结合端侧机器学习与静态特征对同时整合`MediaProjection`/`MediaRecorder`、无障碍服务与WebSocket远控指令的新装工具APK实施零日阻断；HSDR需在金融应用前台期间阻断并发录屏与第三方定制输入框覆盖层。

## 5. 一手验证来源

- [BlankBot: A New Android Banking Trojan Cannot Evade on Device Machine Learning Protection - Zimperium](https://zimperium.com/blog/blankbot_new_android_banking_trojan)
