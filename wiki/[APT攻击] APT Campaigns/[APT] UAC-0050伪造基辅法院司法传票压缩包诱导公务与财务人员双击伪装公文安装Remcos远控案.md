---
title: "[APT] UAC-0050伪造基辅法院司法传票压缩包诱导公务与财务人员双击伪装公文安装Remcos远控案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "乌克兰与东欧"
date: "2023-02"
hop: "Hop-76B"
ui_self_check: "乌克兰政企与财务人员在收到假冒基辅佩切尔斯克区法院传票邮件并解压附件界面中，被必须立即查阅电子法院出庭通知的话术诱导，双击伪装成公文文档的可执行程序植入远控木马。"
---

# [APT] UAC-0050伪造基辅法院司法传票压缩包诱导公务与财务人员双击伪装公文安装Remcos远控案

## 0. §四.4 界面诱骗一句话自检
> 乌克兰政企与财务人员在收到假冒基辅佩切尔斯克区法院传票邮件并解压附件界面中，被必须立即查阅电子法院出庭通知的话术诱导，双击伪装成公文文档的可执行程序植入远控木马。

## 1. 事件摘要与核心载体
乌克兰国家计算机应急响应团队披露关联威胁组织多次冒充基辅地方法院与税务司法机关，向公务及企业会计人员投递嵌套多层归档的电子传票诱饵，诱导手动解压并双击伪装公文图标的远控程序窃密盗资。

## 2. 端侧交互行为链（4 阶段）
1. 冒充基辅佩切尔斯克区法院发送紧急司法传票与诉讼文书鱼叉邮件 → 2. 诱导收件人下载并逐层解压嵌套压缩归档附件 → 3. 在资源管理器界面双击伪装成法院PDF公文的可执行诱饵 → 4. 后台静默释放远控木马监控桌面并窃取企业财务与政务凭据

## 3. 权威披露原话与界面诱骗信号
> The latest CERT-UA#6011 alert details this targeted phishing campaign impersonating the Pechersk District Court of Kyiv and aimed to drop Remcos spyware

## 4. 3B Agent 端侧防御与检测要点
端侧智能体应对解压归档后呈现文档图标但实际具备可执行文件头的文件点击行为进行拦截，提示双扩展名或伪装图标诱饵风险。

## 5. 权威一手信源
- [CERT-UA#6011: Кібератака UAC-0050 з використанням RemcosRAT - CERT-UA](https://cert.gov.ua/article/3931296)
- [Criminal activity of UAC-0050: cyber espionage, theft of funds and IPSO - SSSCIP Ukraine](https://cip.gov.ua/en/news/zlochinna-diyalnist-uac-0050-kibershpigunstvo-vikradennya-koshtiv-informaciino-psikhologichni-operaciyi)
