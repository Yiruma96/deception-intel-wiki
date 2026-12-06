---
title: "[事件] Rocinante伪装Security Protector诱开无障碍接管设备与新版TrickMo冒充Google Services索取默认短信角色案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "巴西与全球金融市场"
date: "2024-11"
hop: "Hop-102A"
ui_self_check: "受害者点击银行安全升级钓鱼页安装名为Security Protector或Google Services的系统组件后，前者循环弹窗诱骗开启无障碍服务挂载网银假登录页，后者则直接弹出系统对话框要求将“Google Services”设为默认短信应用独占全部验证码。"
---

# [事件] Rocinante伪装Security Protector诱开无障碍接管设备与新版TrickMo冒充Google Services索取默认短信角色案

## 0. §四.4 界面诱骗一句话自检
> 受害者点击银行安全升级钓鱼页安装名为Security Protector或Google Services的系统组件后，前者循环弹窗诱骗开启无障碍服务挂载网银假登录页，后者则直接弹出系统对话框要求将“Google Services”设为默认短信应用独占全部验证码。

## 1. 事件摘要与核心载体
Gen Digital（Avast/Norton母公司）在季度威胁报告中披露两起高频滥用系统级伪装名骗取核心特权的Android银行木马行动：其一，源自ERMAC泄露源码演进、在巴西快速蔓延的新家族`Rocinante`通过仿冒银行与安全更新钓鱼页投递，安装后显示名称为极具迷惑性的『Security Protector』，诱导受害者开启无障碍服务以执行全局按键记录、远端UI操控及弹出巴西本地银行钓鱼页并将凭据汇总至Telegram群组；其二，同步捕获的新版`TrickMo`银行木马将自身图标与名称直接伪装成系统核心服务『Google Services』，一启动便向用户弹出Android原生角色切换确认框，诱导点击同意将其设为**默认短信应用（Default SMS app）**以静默截留销毁一次性交易密码。

## 2. 端侧交互行为链（4 阶段）
1. 通过仿冒手机银行升级或系统安全补丁的钓鱼落地页诱导受害者侧载恶意APK → 2. `Rocinante`以『Security Protector』安全护盾名义诱导开启无障碍服务；新版`TrickMo`则以『Google Services』系统服务名义请求设为默认短信应用 → 3. 用户误认系官方安全组件或谷歌底层服务而在系统弹窗点击允许，交出全局界面控制权或默认短信读写独占权 → 4. 实时记录键盘输入、叠加高仿本地银行登录窗窃取账号口令，并静默拦截转发全部双因素认证短信至Telegram与C2

## 3. 权威披露原话与界面诱骗信号
> Gen Digital威胁报告披露，巴西新型银行木马Rocinante伪装成“Security Protector”诱导受害者开启无障碍服务实施设备接管，而新版TrickMo则伪装成“Google Services”直接请求成为系统默认短信应用。

## 4. 3B Agent 端侧防御与检测要点
在page-tagger + SG层建立系统保留品牌名（`Google Services`、`Security Protector`、`System Update`）与非官方签名证书的强冲突拦截规则，严禁侧载未认证APK冒用系统服务名称发起`ROLE_SMS`或无障碍授权弹窗。

## 5. 权威一手信源
- [Gen Q3/2024 Threat Report: Rocinante 'Security Protector' Accessibility Lure & TrickMo 'Google Services' Default SMS Hijack - Gen Digital](https://www.gendigital.com/blog/insights/reports/threat-report-q3-2024)
