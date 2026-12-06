---
title: "[事件] 网页与二维码tel协议触发安卓默认拨号器免确认执行毁灭性USSD指令与安全拨号器角色接管防御机制剖析案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球Android移动终端"
date: "2012-10"
hop: "Hop-104A"
ui_self_check: "受害者仅用手机浏览器打开暗藏恶意iframe的网页或扫描一张二维码，系统默认拨号器（Default Dialer）在未弹出拨号确认按钮的情况下直接解析tel协议自动执行恢复出厂设置或锁死SIM卡PUK码的USSD指令，而安全防护工具亦需引导用户替换默认拨号器方可拦截。"
---

# [事件] 网页与二维码tel协议触发安卓默认拨号器免确认执行毁灭性USSD指令与安全拨号器角色接管防御机制剖析案

## 0. §四.4 界面诱骗一句话自检
> 受害者仅用手机浏览器打开暗藏恶意iframe的网页或扫描一张二维码，系统默认拨号器（Default Dialer）在未弹出拨号确认按钮的情况下直接解析tel协议自动执行恢复出厂设置或锁死SIM卡PUK码的USSD指令，而安全防护工具亦需引导用户替换默认拨号器方可拦截。

## 1. 事件摘要与核心载体
香港计算机保安事故协调中心（HKCERT）与ESET研究团队记录了Android默认拨号器（`Default Dialer`）历史上最具代表性的URI协议信任穿透与角色防御机制：在存在缺陷的厂商定制默认拨号器实现中，外部浏览器网页（如自动加载隐藏`<iframe>`）、二维码扫描器、NFC标签或WAP推送传入包含特殊USSD控制码（如`**21*<号码>#`无条件呼叫转移或三星机型专属恢复出厂擦除指令）的`tel:` URI时，默认拨号器未要求用户手动按下拨出键便直接向基带执行指令造成整机数据清空或通信劫持；为在不修改系统固件的前提下阻断该链条，ESET专门推出`ESET USSD Control`引导用户在默认操作选择器中勾选“默认使用此应用”接管系统默认拨号入口，对所有传入`tel:`意图进行前置恶意USSD清洗确认。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者通过网页隐藏框架、二维码海报或近场NFC标签向目标Android手机投递内含特殊USSD指令的`tel:`协议链接 → 2. 浏览器或扫码应用通过隐式`ACTION_VIEW / ACTION_DIAL` Intent将该URI直接移交系统默认拨号器组件处理 → 3. 缺乏USSD字符过滤的默认拨号器免用户点击确认直接向运营商网络或设备底层执行呼叫转移（`**21*`）及恢复出厂擦除指令 → 4. 防御侧通过引导用户将安全校验器设为默认拨号处理程序（Default Dialer），在指令送达真实拨号器前弹窗拦截高危USSD序列

## 3. 权威披露原话与界面诱骗信号
> HKCERT安全公告与ESET技术文档证实，脆弱的Android默认拨号器在接收网页、二维码或NFC传入的tel: URI时会免提示直接执行呼叫转移或恢复出厂设置等破坏性USSD代码，需通过接管默认拨号入口前置扫描USSD编码方可阻断。

## 4. 3B Agent 端侧防御与检测要点
在现代Android端侧SG + HSDR架构中，一方面严格限制第三方应用抢占`ROLE_DIALER`默认电话角色（对齐Android 16/17受限设置），另一方面在系统默认拨号器与WebView层彻底封禁外部`tel:`链接携带`*`、`#`及URI编码`%23`自动发起USSD会话。

## 5. 权威一手信源
- [Dialer Vulnerability in Android Phones Executing USSD Codes via Web, QR & NFC tel: URIs - HKCERT](https://www.hkcert.org/blog/dialer-vulnerability-exists-in-some-android-phones-could-lead-to-data-damage)
- [Android USSD Vulnerability Protection by Setting USSD Control as Default Dialer - ESET](https://www.eset.com/blog/en/free-android-ussd-vulnerability-protection-from-eset-now-on-google-play/)
