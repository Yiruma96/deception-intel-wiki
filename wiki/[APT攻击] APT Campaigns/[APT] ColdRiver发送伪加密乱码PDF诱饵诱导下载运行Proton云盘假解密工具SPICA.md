---
title: "[APT] ColdRiver发送伪加密乱码PDF诱饵诱导下载运行Proton云盘假解密工具SPICA"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-56A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "英美及北约智库与防务专家"
date: "2024-01"
ui_self_check: "受害者在打开显示加密乱码的征求意见PDF阅读界面及随后的Proton Drive下载页，被同行学者“请下载专用解密工具阅读文稿”话术诱导，手动下载运行伪装解密器的SPICA后门。"
tags:
  - "Hop-56A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] ColdRiver发送伪加密乱码PDF诱饵诱导下载运行Proton云盘假解密工具SPICA

## 0. §四.4 界面诱骗一句话自检
> 受害者在打开显示加密乱码的征求意见PDF阅读界面及随后的Proton Drive下载页，被同行学者“请下载专用解密工具阅读文稿”话术诱导，手动下载运行伪装解密器的SPICA后门。

## 1. 事件摘要与核心载体
Google TAG 与英国 NCSC 披露俄罗斯关联组织 ColdRiver（Star Blizzard）从纯钓鱼升级投递定制后门 SPICA 的社工链：冒充知名学者发送故意做成乱码无法正常阅读的“加密待审文稿 PDF”，待受害者回信询问打不开时，顺势发送托管在 Proton Drive 的假解密器（`Proton-decrypter.exe`），运行后展示掩护文稿并植入后门。

## 2. 端侧交互行为链（4 阶段）
1. 冒充同领域知名专家用个人邮箱发送学术论文审稿请求建立互动 → 2. 发送打开后呈现密文/损坏假象的 PDF 附件促使受害者主动回信询问 → 3. 顺势回复 Proton Drive 云盘链接引导下载所谓专用“PDF 解密工具” → 4. 受害者双击运行 `Proton-decrypter.exe`，前台弹出真实掩护文稿同时驻留 SPICA 后门。

## 3. 权威披露原话与界面诱骗信号
> This decryption utility, while also displaying a decoy document, is in fact a backdoor, tracked as SPICA, giving COLDRIVER access to the victim's machine.

## 4. 3B Agent 端侧防御与检测要点
端侧对外部云盘下载且以“文档解密器/专用阅读器”命名的未签名可执行程序（打开文档同时创建持久化计划任务）触发高危定向攻击阻断。

## 5. 权威一手信源
- [Google TAG: COLDRIVER Expands Targeting with SPICA Decrypter Malware](https://blog.google/threat-analysis-group/google-tag-coldriver-russian-phishing-malware/)
- [UK NCSC: Star Blizzard Spear-Phishing Campaigns Advisory](https://www.ncsc.gov.uk/news/star-blizzard-continues-spear-phishing-campaigns)
