---
title: "[事件] Latrodectus加载器借版权投诉云链接投递初始访问木马"
schema_version: "2.2"
hop: "Hop-33B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "欧美/全球"
date: "2024-04"
tactics: ["Initial Access", "Execution"]
tags:
  - "Hop-33B"
  - "RealWorldCase"
---

# [事件] Latrodectus加载器借版权投诉云链接投递初始访问木马

## 1. 事件摘要与核心载体
Proofpoint 与 Elastic 披露的新一代主力加载器 Latrodectus（被视为 IcedID 继任者）由 TA578 等团伙通过网站联系表单发送虚假“版权侵权投诉”并附云盘链接，诱骗企业员工下载运行恶意安装包以获取内网初始访问权。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者通过企业官网联系表单或钓鱼邮件发送紧迫的“版权侵权律师函” → 2. 诱导员工点击合法云存储链接下载“侵权证据压缩包” → 3. 受害者运行包内伪装文档的脚本或安装程序触发 Latrodectus 落地 → 4. 收集域信息并向勒索软件等下游团伙交付内网访问权。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字投诉表单全文（核心诱饵为法律侵权索赔与云盘取证链接）。

## 4. 3B Agent 端侧防御与检测要点
企业客服与法务岗位严禁直接运行外部云盘下载的脚本或安装文件；端侧拦截浏览器下载目录触发异常脚本执行链。

## 5. 权威一手信源
- [Proofpoint: Latrodectus Spider Bytes Like Ice](https://www.proofpoint.com/us/blog/threat-insight/latrodectus-spider-bytes-ice)
- [Elastic Security Labs: Spring Cleaning with Latrodectus](https://www.elastic.co/security-labs/threat-command/spring-cleaning-with-latrodectus)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202509_Latrodectus_AdobeConceptor_SSLComTimestamp_IgfxSDKSideload_MSI_dd62428e|Windows 2025-09 Latrodectus 伪装 adobe conceptor 安装包 3009_.msi（SSL.com 时间戳 + Intel igfxSDK.exe 侧载 wtsapi32/version.dll + 伪装 Run\onedrive + 域控探测实样）]]（`2025-09-30` | `Windows` | `dd62428e9979`）
- [[samples/[sample] Windows_TA577_QakBot_Signed_ManagedCustomAction_Noteswx_MSI_8db0b8f4|Windows TA577 / QakBot 商业签名 MSI Noteswx.msi（WiX 进程外托管自定义动作落地实样）]]（`8db0b8f45f72`，`Windows`，永久落盘验证）
- [[samples/[sample] Windows_Latrodectus_Kongtuke_BELLAP_SSLcomSigned_WiX_MSI_202603_17014299|Windows 2026-03 Latrodectus / Kongtuke 伪装 Updater Wizard 有效商业签名 WiX MSI（BELLAP LIMITED / SSL.com 实样）]]（`17014299f399`，`Windows`，永久落盘验证）
