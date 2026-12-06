---
title: "[事件] FakeCop木马假冒日本运营商KDDI官方防毒软件诱导默认短信权限并以兼容性借口诱删真杀软案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "日本与韩国"
date: "2021-11"
hop: "Hop-87A"
ui_self_check: "受害者收到冒充KDDI运营商短信下载伪装知名防毒软件的安卓应用，启动时批准默认短信权限后弹出检测到安全软件冲突提示框诱导用户亲手点击确认卸载正版杀毒软件。"
---

# [事件] FakeCop木马假冒日本运营商KDDI官方防毒软件诱导默认短信权限并以兼容性借口诱删真杀软案

## 0. §四.4 界面诱骗一句话自检
> 受害者收到冒充KDDI运营商短信下载伪装知名防毒软件的安卓应用，启动时批准默认短信权限后弹出检测到安全软件冲突提示框诱导用户亲手点击确认卸载正版杀毒软件。

## 1. 事件摘要与核心载体
亚太电信钓鱼团伙假扮日本运营商KDDI发送安全提醒，诱导用户侧载伪装成日韩主流手机防毒软件的FakeCop木马；应用启动后先请求接管默认短信应用（ROLE_SMS）及通讯录权限拦截验证码并群发钓鱼短信，随后自动扫描机内已安装的正版安全防护软件，弹出伪造“软件兼容性冲突”警告框诱骗用户自行点击授权卸载真实杀软。

## 2. 端侧交互行为链（4 阶段）
1. 冒充日本电信运营商KDDI群发安全升级短信引导用户在钓鱼站侧载伪装防毒应用 → 2. 首次启动仿造安全软件初始化流程诱导批准设为默认短信应用与读取联系人权限 → 3. 扫描终端已安装应用列表识别正版手机杀毒与反诈防护工具包名 → 4. 弹出伪造系统兼容性冲突告警弹窗诱导受害者点击确定卸载正版安全软件实现免杀驻留

## 3. 权威披露原话与界面诱骗信号
> FakeCop disguises itself as a popular Japanese antivirus application distributed via fake KDDI messages; once installed, it scans the smartphone for legitimate security apps and uses a fake compatibility warning to trick the user into authorizing their uninstallation.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR + page-tagger拦截非官方渠道侧载应用冒用知名杀软图标申请ROLE_SMS权限及高频发起ACTION_DELETE卸载正版安全防护软件的诱导弹窗。

## 5. 权威一手信源
- [黑客集團假扮KDDI送防毒軟件為名散播Android木馬FakeCop誘刪真防毒](https://www.wepro180.com/kddi211105/)
