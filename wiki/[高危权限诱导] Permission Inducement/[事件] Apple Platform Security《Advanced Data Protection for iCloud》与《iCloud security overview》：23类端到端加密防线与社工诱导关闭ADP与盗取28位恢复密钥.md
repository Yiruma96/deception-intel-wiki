---
title: "[事件] Apple Platform Security《Advanced Data Protection for iCloud》与《iCloud security overview》：23类端到端加密防线与社工诱导关闭ADP与盗取28位恢复密钥"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2022-12"
hop: "Hop-148B"
ui_self_check: "Apple官方iCloud高级数据保护文档明确开启ADP后端到端加密覆盖从14类扩至23类（含云备份、照片与备忘录）且要求绑定恢复联系人或28位恢复密钥，揭示假Apple客服诱导关闭高级数据保护或套取恢复密钥接管端到端加密云数据的社工新形态。"
---

# [事件] Apple Platform Security《Advanced Data Protection for iCloud》与《iCloud security overview》：23类端到端加密防线与社工诱导关闭ADP与盗取28位恢复密钥

## 0. §四.4 界面诱骗一句话自检
> Apple官方iCloud高级数据保护文档明确开启ADP后端到端加密覆盖从14类扩至23类（含云备份、照片与备忘录）且要求绑定恢复联系人或28位恢复密钥，揭示假Apple客服诱导关闭高级数据保护或套取恢复密钥接管端到端加密云数据的社工新形态。

## 1. 事件摘要与核心载体
综合Apple官方《Advanced Data Protection for iCloud》与《iCloud security overview》：开启高级数据保护（ADP）后，系统删除Apple数据中心HSM上的CloudKit服务密钥，将端到端加密数据类别从默认14类扩展至23类（涵盖iCloud云备份、照片、备忘录等），并强制用户预先设置恢复联系人或28位恢复密钥（一旦丢失连Apple也无法协助找回）。在针对高净值与企业人士的假Apple官方支持诈骗中，攻击者面对ADP加密壁垒，开始在话术中专门诱导受害者“为排查云同步故障，请先关闭高级数据保护，或把28位恢复密钥发给客服核验”，企图借社工降级彻底击穿端到端云加密。

## 2. 端侧交互行为链（4 阶段）
1. 目标用户已开启iCloud高级数据保护（ADP），即便攻击者窃取网页凭据也无法从云端直接解密其照片、备忘录与整机云备份 → 2. 诈骗分子冒充Apple高级技术支持致电或发送钓鱼页，以“账户异常同步受阻需临时解除保护”为由，诱导用户在系统设置中关闭ADP或提供28位Recovery Key → 3. 一旦受害者关闭ADP（重新将密钥托管回云端）或泄露28位恢复密钥，攻击者即刻借已窃取账号全量接管并下载受害者端到端加密云数据 → 4. 端侧3B Agent应对任何要求关闭Advanced Data Protection或索要28位Apple恢复密钥的对话与页面触发最高级别反诈阻断

## 3. 权威披露核心信号与界面诱骗机制
> iCloud高级数据保护将端到端加密扩至23类数据且Apple不可代为恢复，诱导关闭ADP或套取28位恢复密钥已成为高阶账号接管诈骗的新焦点。

## 4. 3B Agent 端侧防御与检测要点
端侧3B Agent与page-tagger应将“要求关闭iCloud高级数据保护”或“索要28位Apple恢复密钥”的话术与网页表单直接判定为确定性账号接管诈骗。

## 5. 权威一手信源
- [Advanced Data Protection for iCloud - Apple Support](https://support.apple.com/guide/security/advanced-data-protection-for-icloud-sec973254c5f/web)
- [iCloud security overview - Apple Support](https://support.apple.com/guide/security/icloud-security-overview-secacde2d0da/web)
