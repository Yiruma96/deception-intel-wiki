# [事件] MITRE ATT&CK Android通话控制规范（T1616，2026-05更新）：PROCESS_OUTGOING_CALLS、CALL_PHONE与ConnectionService接管及无权ACTION_DIAL配合输入注入改拨

- **追踪批次**：`Hop-164A`
- **涉及地区**：全球
- **披露/更新时间**：2026-05
- **§0 准入自检**：MITRE ATT&CK 2026-05-12更新移动技术规范T1616（Call Control）全面拆解Android六大高危通话权限（ANSWER_PHONE_CALLS、CALL_PHONE、PROCESS_OUTGOING_CALLS、MANAGE_OWN_CALLS、BIND_TELECOM_CONNECTION_SERVICE、WRITE_CALL_LOG），并点明即使无通话权限也可借ACTION_DIAL叠加无障碍输入注入静默外拨或转接（A7+A1）。

## 1. 机制与诱骗面综述

依据MITRE ATT&CK《Call Control (T1616)》（2026年5月12日更新）：攻击者控制受害者手机发起、转接或拦截电话主要依赖六项核心权限——`PROCESS_OUTGOING_CALLS`（窥探外拨号码并改拨或掐断，如Fakecalls劫持银行热线）、`CALL_PHONE`（不经拨号盘直接外拨）、`ANSWER_PHONE_CALLS`（静默接听实现窃听）、`MANAGE_OWN_CALLS`/`BIND_TELECOM_CONNECTION_SERVICE`（自托管通话通道）与`WRITE_CALL_LOG`（抹除恶意通话记录）。尤为值得警惕的是，规范指出即便恶意App未获任何通话权限，仍可零权限调用`Intent.ACTION_DIAL`预填号码拉起拨号盘，再配合无障碍服务输入注入（Input Injection）代点拨号键完成未经授权的呼叫或USSD呼叫转移设置。

## 2. 端侧四阶段交互链

1. 恶意App以“骚扰拦截/免费网络电话”名义诱导授予默认拨号器及`PROCESS_OUTGOING_CALLS`/`CALL_PHONE`权限（或仅骗取无障碍服务权限） → 2. 当受害者拨打银行官方热线时，木马借去电拦截改拨至诈骗团伙；或借`ACTION_DIAL`预填呼叫转移USSD代码并由无障碍自动点击拨出 → 3. 银行风控回访来电被静默转移或自动挂断，阻断银行人工核实渠道 → 4. 恶意程序进一步调用`WRITE_CALL_LOG`删除异常外拨与转接记录，掩盖作案痕迹

## 3. 核心要点提炼

> 除直接索取默认拨号器与六项通话权限外，“零权限`ACTION_DIAL` + 无障碍自动点击拨号”构成绕过常规通话权限审计的新型A7+A1组合呼叫劫持链。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应重点审计非通讯类App申请`PROCESS_OUTGOING_CALLS`、`BIND_TELECOM_CONNECTION_SERVICE`与`WRITE_CALL_LOG`；HSDR需拦截无障碍服务在系统拨号盘界面自动点击拨号按钮（尤其是包含`*21*`/`*67*`等呼叫转移USSD码时）的异常注入行为。

## 5. 一手验证来源

- [Call Control, Technique T1616 - Mobile | MITRE ATT&CK](https://attack.mitre.org/techniques/T1616/)
