---
title: "[事件] 波兰CERT Polska追踪GMBot跨国演进：窃取移动浏览器历史并主动发送诱饵SMS诱发用户登录网银触发覆盖层（波及6国）"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "波兰、土耳其、加拿大、德国、台湾、澳大利亚"
date: "2016-05"
hop: "Hop-135A"
ui_self_check: "CERT Polska记录GMBot在6个国家/地区大规模活跃，突破被动等待模式——先窃取移动浏览器历史锁定目标银行，再主动向受害者推送诱饵SMS诱使其立刻登录网银从而精准触发覆盖层窃密。"
---

# [事件] 波兰CERT Polska追踪GMBot跨国演进：窃取移动浏览器历史并主动发送诱饵SMS诱发用户登录网银触发覆盖层（波及6国）

## 0. §四.4 界面诱骗一句话自检
> CERT Polska记录GMBot在6个国家/地区大规模活跃，突破被动等待模式——先窃取移动浏览器历史锁定目标银行，再主动向受害者推送诱饵SMS诱使其立刻登录网银从而精准触发覆盖层窃密。

## 1. 事件摘要与核心载体
波兰国家CERT（CERT Polska）发布后续追踪报告《GMBot: new ways of phishing data from mobile web browsers》，揭示GMBot银行木马在土耳其、加拿大、德国、台湾、澳大利亚及波兰6个国家/地区爆发期间的主动诱导升级：除针对已安装网银App弹出覆盖层外，新版本将窃密触角延伸至移动Web浏览器——先提取受害者手机浏览器历史记录上传C2精准画像其常用银行，再由控制端主动向受害者发送伪装银行告警的诱饵SMS，主动诱发受害者立刻打开网银登录从而瞬间激活覆盖层窃取账密。

## 2. 端侧交互行为链（4 阶段）
1. GMBot落地Android终端并诱导获取浏览器历史、短信与悬浮窗覆盖层权限 → 2. 后台静默提取受害者移动浏览器历史记录经HTTP回传C2以识别其开户银行 → 3. 攻击者定向向受害者发送伪装该银行紧急提醒的诱饵SMS，诱导其主动打开网银登录 → 4. 受害者打开网银瞬间触发木马定制覆盖层，骗取真实网银账密与交易凭据

## 3. 权威披露核心信号与界面诱骗机制
> CERT Polska揭示GMBot通过窃取移动浏览器历史精准画像受害者银行，并主动发送诱饵SMS诱发用户打开网银以触发覆盖层窃密。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需关注“恶意应用读取浏览器历史 + 紧接弹出针对高频访问金融站点的全屏覆盖层”的主动诱发序列，并在网银登录前阻断非系统覆盖层。

## 5. 权威一手信源
- [GMBot: new ways of phishing data from mobile web browsers - CERT Polska](https://cert.pl/en/posts/2016/05/gmbot-new-ways-of-phishing-data-from-mobile-web-browsers/)
