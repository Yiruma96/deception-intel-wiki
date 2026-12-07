# [事件] Zimperium披露Android BankBot-YNRK银行木马（2025-11）：伪装合法应用、借无障碍静默静音与屏蔽通知实施自动化金融盗刷

- **追踪批次**：`Hop-163A`
- **涉及地区**：全球
- **披露/更新时间**：2025-11
- **§0 准入自检**：Zimperium 2025-11-17移动威胁观察报告披露新型Android银行木马Android/BankBot-YNRK：伪装合法应用诱导侧载，滥用无障碍服务提权、自动将设备静音并压制银行交易提醒通知，进而在受害者毫无察觉下自动化执行金融与加密钱包盗刷（A1+A4）。

## 1. 机制与诱骗面综述

依据Zimperium 2025年11月17日发布的《New Android/BankBot-YNRK Trojan Reinforces Mobile Banking Threats》通告：Android/BankBot-YNRK延续经典BankBot金融木马血脉并强化了静默隐蔽机制。攻击者通过伪装合法实用应用诱导受害者安装并授予Android无障碍服务权限；得手后木马利用无障碍自动提权，将终端音频强制静音并屏蔽系统及银行动账提醒通知，从而在后台自动化发起银行转账与加密货币钱包转出时彻底消除声光提示，延迟受害者发现与挂失止损窗口。

## 2. 端侧四阶段交互链

1. 攻击者分发伪装为合法常用应用的Android/BankBot-YNRK恶意APK，诱导受害者侧载安装 → 2. 应用在首次启动引导中诱骗用户授予Android无障碍服务权限以“完成功能初始化” → 3. 获权后木马借助无障碍自动批复后续权限，同时将手机调至静音并拦截屏蔽银行动账与安全提醒通知 → 4. 恶意模块在无声无息的环境下自动操控受害者手机银行与加密钱包完成资金盗刷

## 3. 核心要点提炼

> 无障碍自动提权叠加“强制静音 + 屏蔽银行动账通知”是Android/BankBot-YNRK拉长盗刷隐蔽窗口的核心反感知战术。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR需对非系统无障碍服务在金融应用操作窗口期内突然调低媒体/通知音量、静默清除银行类通知并自动点击转账确认按钮的组合行为实施即时阻断；SG应对侧载仿冒应用申请无障碍+通知控制权限组合重点预警。

## 5. 一手验证来源

- [New Android/BankBot-YNRK Trojan Reinforces Mobile Banking Threats - Zimperium](https://zimperium.com/blog/mobile-threat-watch/new-android/bankbot-ynrk-trojan-reinforces-mobile-banking-threats)
