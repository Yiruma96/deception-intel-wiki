---
title: "[事件] Scarlet Goldfinch攻陷正规网站诱导执行代码与axios主流npm包被盗号自动更新投毒开发者Mac双链剖析案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球前端与全栈开发者Mac及企业终端"
date: "2026-05"
hop: "Hop-105B"
ui_self_check: "前端与全栈开发者在Mac上无论是浏览被Scarlet Goldfinch植入恶意脚本的合法网站按虚假升级/验证提示点击运行，还是在终端执行常规npm更新拉取到被盗号篡改的两个axios恶意版本，均会在已获开发目录与钥匙串信任的上下文内触发跨平台远控与窃密载荷。"
---

# [事件] Scarlet Goldfinch攻陷正规网站诱导执行代码与axios主流npm包被盗号自动更新投毒开发者Mac双链剖析案

## 0. §四.4 界面诱骗一句话自检
> 前端与全栈开发者在Mac上无论是浏览被Scarlet Goldfinch植入恶意脚本的合法网站按虚假升级/验证提示点击运行，还是在终端执行常规npm更新拉取到被盗号篡改的两个axios恶意版本，均会在已获开发目录与钥匙串信任的上下文内触发跨平台远控与窃密载荷。

## 1. 事件摘要与核心载体
Red Canary在2026年5月威胁情报洞察报告中并列揭示了冲击macOS与跨平台开发者终端的“前端网页诱导 + 后端包管理自动更新”双线失陷态势：一方面，位列全网威胁榜前五的活跃集群**`Scarlet Goldfinch`**（配合`ClearFake`与`KongTuke`流量分发网）专门攻陷合法正规的WordPress与商业网站注入恶意脚本，以虚假浏览器更新或人机验证界面欺骗访问者手动点击下载执行或终端粘贴运行（在macOS端直接投递排名第四的`MacSync Stealer`，在Windows端投递`ACR Stealer`与`NetSupport`）；另一方面，2026年3月30日爆发的**`axios` npm官方包维护者账号被盗投毒事件**通过自动化依赖更新向海量开发者Mac与CI节点推送了两个携带跨平台统一RAT后门的恶意版本，直接继承开发者终端既有高敏TCC与云密钥权限。

## 2. 端侧交互行为链（4 阶段）
1. 入口A（网页界面诱骗）：`Scarlet Goldfinch`与`ClearFake`黑入正规网站弹出伪更新/伪CAPTCHA框，诱导Mac用户执行粘贴命令落地`MacSync Stealer` → 2. 入口B（开发依赖信任劫持）：接管超热门HTTP库`axios`维护者账号发布两个恶意版本，诱使开发者在终端执行常规`npm install/update`时静默拉取执行 → 3. 两条路径殊途同归进入已持有SSH、云凭据与工作目录访问权的开发者用户态进程上下文 → 4. 窃取macOS钥匙串、支付卡、浏览器登录态与加密钱包，或部署跨平台统一RAT持久控制研发主机

## 3. 权威披露原话与界面诱骗信号
> Red Canary 2026年5月情报月报指出，位居全网前列的MacSync Stealer与Scarlet Goldfinch依托被攻陷合法网站的交互欺骗诱导用户执行恶意代码，而同期爆发的axios npm包账号接管事件则通过两个恶意版本借自动化更新直接攻陷开发者终端。

## 4. 3B Agent 端侧防御与检测要点
在研发办公Mac端实施“浏览器入口与包管理器生命周期脚本双锁”：page-tagger拦截正规站点被注入的`Scarlet Goldfinch`/`ClearFake`伪更新DOM层，同时在终端强制配置`npm config set ignore-scripts true`并由HSDR阻断`node`安装钩子外连未知C2及读取Keychain。

## 5. 权威一手信源
- [Intelligence Insights May 2026: MacSync Stealer, Scarlet Goldfinch Compromised-Site Lures & Axios npm Compromise - Red Canary](https://redcanary.com/blog/threat-intelligence/intelligence-insights-may-2026/)
