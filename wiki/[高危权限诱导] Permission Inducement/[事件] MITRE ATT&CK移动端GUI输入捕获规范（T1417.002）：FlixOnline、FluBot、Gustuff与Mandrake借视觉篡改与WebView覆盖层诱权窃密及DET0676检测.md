# [事件] MITRE ATT&CK移动端GUI输入捕获规范（T1417.002）：FlixOnline、FluBot、Gustuff与Mandrake借视觉篡改与WebView覆盖层诱权窃密及DET0676检测

- **追踪批次**：`Hop-164A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：MITRE ATT&CK移动子技术规范T1417.002（GUI Input Capture）系统归档了FlixOnline、FluBot、Ginp、Gustuff、Mandrake与Riltok等代表性木马通过仿冒系统/Google Play/银行WebView覆盖层与视觉控件篡改诱骗高危权限及窃取锁屏/银行卡凭据的手法，并给出DET0676检测基线（A5）。

## 1. 机制与诱骗面综述

依据MITRE ATT&CK《Input Capture: GUI Input Capture (T1417.002)》技术规范：移动攻击者高频伪造操作系统原生弹窗或高信任App界面，在看似合法的交互语境下诱导用户输入敏感凭据或批准高危权限。典型实证涵盖：Gustuff通过伪造银行推送通知触发WebView覆盖层同时套取设备锁屏码与网银/加密凭据；Mandrake直接篡改视觉界面元素诱骗用户点击授予高危权限并结合JS注入窃密；Ginp实施“先登网银、再补绑银行卡”多步钓鱼覆盖；Riltok与GPlayed则伪造Google Play绑卡弹窗收割信用卡信息。规范`DET0676`要求对偏离应用基线与正常用户工作流的异常弹窗序列实时告警。

## 2. 端侧四阶段交互链

1. 恶意App申请悬浮窗权限或借助推送通知制造紧迫场景（如Gustuff伪造银行风控推送） → 2. 受害者点击通知或打开合法银行/Play应用瞬间，木马无缝覆盖WebView高仿真登录窗、绑卡窗或锁屏密码框 → 3. 类似Mandrake的样本进一步篡改表层视觉控件诱导用户误点底层高危权限确认按钮 → 4. 受害者提交的账密、卡号CVV与锁屏PIN被实时截获回传C2

## 3. 核心要点提炼

> 由伪造银行推送触发的WebView覆盖层、多步绑卡钓鱼与视觉控件篡改诱权构成了MITRE `T1417.002`下最具欺骗性的A5 GUI捕获范式。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧page-tagger与3B Agent应重点识别第三方进程绘制的仿Google Play绑卡窗、仿银行WebView登录覆盖层及“银行推送点击后秒弹非官方域名登录页”的异常序列；HSDR需落地`DET0676`基线阻断非预期跨应用覆盖流。

## 5. 一手验证来源

- [GUI Input Capture, Sub-technique T1417.002 - Mobile | MITRE ATT&CK](https://attack.mitre.org/techniques/T1417/002/)
