---
title: "[事件] 场外USDT交易扫码验资与小额测试伪装转账界面静默调起无限授权洗劫钱包案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-11"
hop: "Hop-74B"
ui_self_check: "受害者在移动钱包内置浏览器打开场外买方提供的验资收款码或酷似公链地址的短链后，被小额转入零点一枚USDT核验黑钱风险的话术诱导，在看似普通转账的确认弹窗中点击批准了无限额度代币授权。"
---

# [事件] 场外USDT交易扫码验资与小额测试伪装转账界面静默调起无限授权洗劫钱包案

## 0. §四.4 界面诱骗一句话自检
> 受害者在移动钱包内置浏览器打开场外买方提供的验资收款码或酷似公链地址的短链后，被小额转入零点一枚USDT核验黑钱风险的话术诱导，在看似普通转账的确认弹窗中点击批准了无限额度代币授权。

## 1. 事件摘要与核心载体
慢雾安全团队预警场外稳定币交易高频界面欺诈：骗子借口核验资金是否为黑钱要求卖家先转小额USDT测试，发送伪装成转账地址格式的钓鱼链接或收款二维码，在钱包内置浏览器渲染高仿转账页，底层实则调用无限额度授权清空全部USDT。

## 2. 端侧交互行为链（4 阶段）
1. 骗子在场外群组接洽换汇卖家要求转入小额USDT测试验资 → 2. 发送首尾酷似公链地址或收款二维码的钓鱼链接诱使钱包内置浏览器打开 → 3. 高仿转账界面显示极小测试金额但底层静默构造无限额度合约授权 → 4. 受害者误以为仅支付零钱点击确认后钱包内大额USDT遭恶意合约秒级划空

## 3. 权威披露原话与界面诱骗信号
> Before the actual transaction, the scammer asks the victim to transfer a small amount, say 0.1 USDT, to verify if their address poses any risks.

## 4. 3B Agent 端侧防御与检测要点
移动钱包应在内置浏览器打开外部收款码时强制以醒目红框区分普通代币转账与智能合约无限额度授权。

## 5. 权威一手信源
- [New Scam Alert: Beware of Phishing URLs Disguised as Transfer Addresses - SlowMist](https://slowmist.medium.com/new-scam-alert-beware-of-phishing-urls-disguised-as-transfer-addresses-95f094427364)
