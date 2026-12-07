---
title: "[事件] Apple Platform Security《Wi-Fi password sharing security》：近场BLE广播一键共享Wi-Fi密码机制与线下社工套取企业内网凭据风险"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-12"
hop: "Hop-146B"
ui_self_check: "Apple官方Wi-Fi密码共享安全文档详述请求端发起BLE广播、邻近已解锁联系人设备弹出系统卡片一键回传Wi-Fi密码的流程，揭示办公区近场社工诱导员工点击“共享密码”泄露企业内网Wi-Fi凭据的风险。"
---

# [事件] Apple Platform Security《Wi-Fi password sharing security》：近场BLE广播一键共享Wi-Fi密码机制与线下社工套取企业内网凭据风险

## 0. §四.4 界面诱骗一句话自检
> Apple官方Wi-Fi密码共享安全文档详述请求端发起BLE广播、邻近已解锁联系人设备弹出系统卡片一键回传Wi-Fi密码的流程，揭示办公区近场社工诱导员工点击“共享密码”泄露企业内网Wi-Fi凭据的风险。

## 1. 事件摘要与核心载体
Apple官方《Wi-Fi password sharing security》说明了Apple设备间类似AirDrop的近场Wi-Fi密码一键共享机制：当请求设备选中某Wi-Fi并停留在密码输入界面时，系统通过低功耗蓝牙（BLE）发起广播，邻近处于解锁状态且互为联系人的Mac或iPhone屏幕即刻弹出原生“共享Wi-Fi密码”确认卡片，点击后即自动完成加密传输并连接。在企业办公区或线下渗透测试场景中，若外部人员先借名片/微信互加联系方式进入员工通讯录，再在工位附近发起同名企业Wi-Fi密码共享请求并配合“我手机连不上会议室网，你点一下弹窗帮我共享下”话术，极易绕过IT访客审核直接套取内部共享PSK密码。

## 2. 端侧交互行为链（4 阶段）
1. 外部访客或社工渗透人员先通过商务沟通进入企业员工的联系人列表，并在办公区近场选择企业内部PSK Wi-Fi网络触发BLE密码共享广播 → 2. 员工身旁已解锁的Mac或iPhone瞬间弹出原生系统级“是否共享Wi-Fi密码”卡片 → 3. 渗透人员配合口头催促“帮点一下共享，我要连网投屏”，员工习惯性点击确认后将内部Wi-Fi凭据直接移交 → 4. 企业安全基线应对内部办公网全面采用802.1X证书认证（而非共享PSK），并在端侧提醒用户审慎核对原生近场共享弹窗来源

## 3. 权威披露核心信号与界面诱骗机制
> Apple近场Wi-Fi密码共享依托BLE广播向邻近联系人弹出原生一键确认卡片，线下社工结合通讯录信任可诱导员工顺手泄露内部共享Wi-Fi凭据。

## 4. 3B Agent 端侧防御与检测要点
企业办公Wi-Fi应禁用共享PSK改用每设备证书802.1X认证；端侧安全意识与防线需提示用户在办公区域谨慎确认突发性原生Wi-Fi密码共享弹窗。

## 5. 权威一手信源
- [Wi-Fi password sharing security - Apple Support](https://support.apple.com/guide/security/wi-fi-password-sharing-security-secd2015ef35/web)
