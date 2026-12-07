# [事件] Kaspersky剖析正反向NFC中继诈骗与SuperCard X跨国扩散（2026-01）：诱导更改默认NFC支付应用、骗设新PIN与ATM贴卡盗刷

- **追踪批次**：`Hop-160A`
- **涉及地区**：欧洲/拉美（意大利、俄罗斯、巴西）
- **披露/更新时间**：2026-01
- **§0 准入自检**：Kaspersky 2026-01-13安全报告追踪SuperCard X自2025年初意大利爆发并迅速扩散至俄罗斯（2025-05）与巴西（2025-08）的正向与反向NFC中继诈骗，精准提炼三大UI与社工高危信号：诱导更改系统默认NFC支付应用、要求设置“新PIN”以及远程指挥受害者赴ATM贴卡操作。

## 1. 机制与诱骗面综述

依据Kaspersky 2026年1月13日发布的《Direct and reverse NFC relay attacks being used to steal money》报告：以SuperCard X为代表的Android NFC中继木马已从意大利快速蔓延至俄罗斯、巴西等国，并衍生出“正向中继（受害者贴卡供骗子在远端ATM取现）”与“反向中继（将骗子银行卡令牌经NFC模拟投射至受害者手机，诱骗受害者亲自在ATM机上用手机贴感应区将现金存入骗子账户）”两大形态。报告精准总结出此类攻击在终端界面与社工话术上的三大必现破绽：（1）引导用户进入系统设置将陌生侧载App设为**默认NFC支付应用**；（2）在App界面要求受害者输入或重设一个“新PIN”；（3）任何在电话/聊天指挥下要求持手机前往ATM机执行贴靠操作的场景。

## 2. 端侧四阶段交互链

1. 骗子冒充银行安全部门或执法人员致电受害者，谎称账户面临风险需将资金转入“安全防护卡”，诱导侧载安装SuperCard X类NFC木马 → 2. 应用弹出系统设置跳转提示，催促受害者将本应用设为系统**默认NFC支付应用**（接管HCE默认支付路由） → 3. 在正向中继中，应用引导受害者贴靠实体银行卡并输入PIN；在反向中继中，应用远程注入骗子卡令牌并指示受害者前往附近ATM用手机NFC贴靠存现 → 4. 资金在短短数分钟内通过ATM无卡取现或反向存现流向团伙控制账户，难以追回

## 3. 核心要点提炼

> 诱导将陌生App设为“默认NFC支付应用”叠加“输入/重设PIN”及“赴ATM贴机操作”，是识别正反向NFC中继诈骗（SuperCard X等）的三条铁律。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR应对非主流银行/官方钱包类新装App发起切换默认NFC支付应用（`ACTION_CHANGE_DEFAULT`）的请求弹出强警告并拦截；page-tagger与3B Agent需对聊天/通话或App引导页中出现“更改默认NFC支付方式”“将卡贴在手机背面并输入PIN”“去ATM贴手机存钱”等高危特征实施即时反诈阻断。

## 5. 一手验证来源

- [Direct and reverse NFC relay attacks being used to steal money - Kaspersky](https://www.kaspersky.com/blog/nfc-gate-relay-attacks-2026/55116/)
