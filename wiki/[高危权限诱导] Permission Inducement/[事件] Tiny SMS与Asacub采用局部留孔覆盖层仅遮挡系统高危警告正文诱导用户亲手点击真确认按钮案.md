---
title: "[事件] Tiny SMS与Asacub采用局部留孔覆盖层仅遮挡系统高危警告正文诱导用户亲手点击真确认按钮案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "俄语区与欧洲"
date: "2017-03"
hop: "Hop-94A"
ui_self_check: "安卓系统弹出“正在向高资费号码发送短信”或“激活设备管理器”原生确认窗时，上半部分风险提示文字被伪装界面精准盖住，仅露出底部真实的“允许/激活”系统按钮诱导用户误点。"
---

# [事件] Tiny SMS与Asacub采用局部留孔覆盖层仅遮挡系统高危警告正文诱导用户亲手点击真确认按钮案

## 0. §四.4 界面诱骗一句话自检
> 安卓系统弹出“正在向高资费号码发送短信”或“激活设备管理器”原生确认窗时，上半部分风险提示文字被伪装界面精准盖住，仅露出底部真实的“允许/激活”系统按钮诱导用户误点。

## 1. 事件摘要与核心载体
卡巴斯基年度移动威胁报告揭示Tiny SMS与Asacub银行木马突破Android系统安全确认窗的经典“局部留孔遮罩（Partial Overlay / Tapjacking）”手法：当系统弹出高资费增值短信确认框或设备管理员激活框时，若全屏覆盖会导致底层真实系统按钮无法响应点击，木马遂绘制局部自定义窗口精准盖住系统弹窗的警告说明区域，却刻意留出原窗口底部的确认按钮或映射点击，诱使机主在虚假业务提示下亲手按下原生高危授权键。

## 2. 端侧交互行为链（4 阶段）
1. 恶意应用发起发送高额增值短信或激活Device Admin设备管理员的系统特权请求 → 2. Android系统弹出包含明确风险警示文本与确认按钮的原生安全对话框 → 3. 木马投射局部尺寸悬浮窗精准遮蔽原生弹窗上半部风险说明文字并替换为无害提示 → 4. 故意保留原生弹窗底部确认按钮不被遮挡，诱导用户在完全误解用途下亲手点击批准授权

## 3. 权威披露原话与界面诱骗信号
> 卡巴斯基安全公报披露，Tiny SMS与Asacub为绕过Android高危操作二次确认，专门绘制不遮挡原窗口底部按钮的局部覆盖层盖住系统原始警告说明，诱骗用户在不知情下按下激活设备管理员或付费短信确认键。

## 4. 3B Agent 端侧防御与检测要点
在系统安全弹窗与HSDR层强制启用`FILTER_TOUCHES_WHEN_OBSCURED`及窗口几何交集检测，凡系统权限确认窗上方存在任何部分重叠（Partial Overlap）的非系统图层一律冻结按钮响应。

## 5. 权威一手信源
- [Kaspersky Security Bulletin: Tiny SMS & Asacub Partial Overlay Concealing Device Admin Prompts](https://media.kasperskydaily.com/wp-content/uploads/sites/102/2017/03/06015525/Kaspersky_Security_Bulletin_2016_Review_ENG.pdf)
