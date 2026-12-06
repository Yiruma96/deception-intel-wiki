---
title: "[事件] MaliBot银行木马高仿百万下载加密行情应用TheCryptoApp：诱装侧载包抢占默认短信监控并截获呼出电话与网银凭据案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲与全球"
date: "2022-08"
hop: "Hop-111A"
ui_self_check: "钓鱼页面克隆拥有超百万下载量的正版加密行情软件TheCryptoApp诱导手动侧载APK，安装后密集申请呼出电话监听、短信收发与默认短信角色并借无障碍发起Web注入钓鱼。"
---

# [事件] MaliBot银行木马高仿百万下载加密行情应用TheCryptoApp：诱装侧载包抢占默认短信监控并截获呼出电话与网银凭据案

## 0. §四.4 界面诱骗一句话自检
> 钓鱼页面克隆拥有超百万下载量的正版加密行情软件TheCryptoApp诱导手动侧载APK，安装后密集申请呼出电话监听、短信收发与默认短信角色并借无障碍发起Web注入钓鱼。

## 1. 事件摘要与核心载体
Group-IB 深度剖析了针对欧洲及全球银行与加密资产用户的金融木马 `MaliBot` 的伪装与权限收割链。攻击者一方面利用短信钓鱼（Smishing）定向推广，另一方面像素级克隆 Google Play 上拥有逾百万次下载的正版热门工具 `TheCryptoApp`，诱导用户手动下载侧载恶意 APK；安装后木马高频申领 `PROCESS_OUTGOING_CALLS`（拦截监听外呼电话）、`SEND_SMS`、`RECEIVE_SMS`、外部存储读写及无障碍服务权限，并诱导接管**默认短信应用（Default SMS application）**角色以全面控制双因素验证码与隐藏银行告警短信，配合 Web 注入覆盖层盗取网银与加密钱包凭据。

## 2. 端侧交互行为链（4 阶段）
1. **L0 百万级热门加密应用克隆与短信钓鱼引流**：仿造 `TheCryptoApp` 官网与商店外观分发恶意 APK，利用正版高口碑消解侧载戒心。
2. **L1–L2 外呼拦截、默认短信与无障碍密集索权**：首启以安全验证和行情推送为借口，索取外呼电话监听（`PROCESS_OUTGOING_CALLS`）、短信收发、默认短信角色及无障碍服务。
3. **L3 隐蔽监控呼出电话与双向短信通道**：接管默认短信流过滤银行 2FA 与消费提醒，并结合呼出电话监听识别受害者是否试图致电银行挂失。
4. **L4 Web注入覆盖层窃取网银与多链钱包资产**：在目标金融与加密应用前台加载定制 Web 注入表单，窃取账号密码、助记词与动态口令。

## 3. 权威披露原话与界面诱骗信号
> Group-IB 案例研判指出，对抗 MaliBot 类高仿克隆木马不能仅靠哈希查杀，必须将“默认短信应用变更监控”“外呼电话权限异常申领”与无障碍/覆盖层行为分析深度绑定。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：比对应用图标/名称与官方签名证书偏离度（精准揪出克隆 `TheCryptoApp` 等百万级正版应用的伪造签名包），并重点审查 `PROCESS_OUTGOING_CALLS` + `ROLE_SMS` 组合。
- **page-tagger（页面打标）**：拦截行情资讯类应用在首次运行时弹出“设为默认短信应用”系统切换框与无障碍诱导页。
- **HSDR + 3B Agent**：对刚侧载应用的默认短信角色接管请求施加高敏二次核验，监控金融会话期间的外呼劫持与 WebView 注入。

## 5. 权威一手信源
- [MaliBot Android Banking & Crypto Trojan: Cloning TheCryptoApp, PROCESS_OUTGOING_CALLS & Default SMS Hijacking - Group-IB](https://www.group-ib.com/blog/malibot/)
