---
title: "[事件] 卡巴斯基披露土耳其新型安卓银行木马Frogblight：仿冒法院案件文件查看器、社会救助与Chrome诱装侧载窃密代发短信案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "土耳其"
date: "2025-12"
hop: "Hop-113A"
ui_self_check: "土耳其手机用户收到声称涉及“法院诉讼案件文件查看”、政府社会救助补贴或Chrome浏览器更新的诱导信息，下载安装伪装APK并授予短信与敏感权限后，木马随即窃取网银凭据并暗中代发短信。"
---

# [事件] 卡巴斯基披露土耳其新型安卓银行木马Frogblight：仿冒法院案件文件查看器、社会救助与Chrome诱装侧载窃密代发短信案

## 0. §四.4 界面诱骗一句话自检
> 土耳其手机用户收到声称涉及“法院诉讼案件文件查看”、政府社会救助补贴或Chrome浏览器更新的诱导信息，下载安装伪装APK并授予短信与敏感权限后，木马随即窃取网银凭据并暗中代发短信。

## 1. 事件摘要与核心载体
Kaspersky 于 2025 年 12 月正式披露并命名了自 2025 年 8 月起在野快速迭代演进的新型安卓银行木马 **`Frogblight`**。该木马高度定向狙击土耳其移动金融用户，深谙当地高转化率社工恐吓与民生刚需心理，将恶意 APK 包装为三大高信任度载体：**声称用于查阅个人涉诉详情的“法院案件文件查看器（Court Case Files Viewer）”、政府“社会救助补贴应用（Social Support App）”以及常规的“Google Chrome 浏览器”**。受害者因担心涉诉或急于领取补贴而手动侧载安装并放行权限后，`Frogblight` 立即收集设备敏感指纹、窃取手机银行登录凭据，并滥用短信发送权限向外扩散或配合完成金融交易验证。

## 2. 端侧交互行为链（4 阶段）
1. **L0 法院涉诉恐吓与政府救助补贴精准社工**：向土耳其安卓用户定向投送“您有待查阅法院案件文件”或“申领社会救助金”及假 Chrome 更新链接。
2. **L1 紧迫感驱动绕过商店侧载伪装APK**：受害者在司法恐慌或民生需求驱使下允许未知来源安装假冒查看器或救助应用。
3. **L2 借身份核验与文件解码名义索要敏感与短信权限**：启动后诱导授予读取/发送短信与设备信息权限，掩护后续网银钓鱼与验证拦截。
4. **L4 窃取土耳其网银凭据与代发短信扩散**：收割受害者银行账号密码回传 C2，并利用短信权限发送恶意指令或进一步扩散诱饵。

## 3. 权威披露原话与界面诱骗信号
> 卡巴斯基披露显示，Frogblight 精准利用“查阅法院案件文件”制造司法紧迫感，并搭配社会救助与 Chrome 浏览器伪装，在短短数月内迅速演进为威胁土耳其移动银行用户的新兴主力木马。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：建立针对土耳其司法/政务热词（如 `UYAP`/法院案件/社会救助）仿冒包名与非官方签名 Chrome 壳包的静态检测特征。
- **page-tagger（页面打标）**：对浏览器或短信中声称“查看个人法院传票/案件档案必须下载独立 APK”的诱导页弹出最高级别政务诈骗警示。
- **HSDR + 3B Agent**：监控非官方商店来源的“文件查看器”应用申请 `SEND_SMS`、`READ_SMS` 或弹出银行账号输入框的严重功能背离行为并立即阻断。

## 5. 权威一手信源
- [Kaspersky Uncovers Frogblight: New Android Banking Trojan Targeting Turkiye via Fake Court Case Viewer, Social Support & Chrome APKs - Kaspersky](https://www.kaspersky.com/about/press-releases/kaspersky-uncovers-frogblight-a-new-android-banking-trojan-targeting-turkiye)
