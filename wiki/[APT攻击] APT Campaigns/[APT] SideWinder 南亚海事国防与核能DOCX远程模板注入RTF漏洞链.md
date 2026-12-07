---
title: "[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链"
category: "APT攻击"
hop: "Hop 27B"
active_period: "2012–2026"
region: "巴基斯坦、孟加拉、斯里兰卡、中国及地中海港口/核能机构"
target_os: "Windows"
actor_type: "APT"
incubation_mechanism: "长周期养号与定向武器化载体"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - APT档案
  - APT攻击
  - "Hop 27B"
---

# [APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链

> **归属类别**：`[APT攻击] APT Campaigns`（候选孵化手法：长周期养号与定向武器化载体） ｜ **活跃周期**：2012–2026 ｜ **主要波及地区**：巴基斯坦、孟加拉、斯里兰卡、中国及地中海港口/核能机构 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：SideWinder（南亚背景）

## 一、事件核心摘要

卡巴斯基与 Arctic Wolf（2025）披露 SideWinder 高频冒充海军与港务局（如仿冒巴基斯坦海军 `paknavy.dgps-govtpk.com`、红海港务局）投递内嵌远程模板注入的 DOCX 公文，打开即自动拉取远端恶意 RTF（如 `Fontlayer.rtf`）触发 CVE-2017-11882 执行内存 Shellcode。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 冒充军政海事发公文：伪造海军/港务局徽标与正式公文主题发送带 DOCX 附件的鱼叉邮件。
- 2. 打开触发远程模板注入：目标双击 DOCX 查看，Word 自动向攻击者服务器请求远端 RTF 模板。
- 3. 漏洞利用内存执行：拉取的恶意 RTF 触发 Office 公式编辑器漏洞（CVE-2017-11882）执行 Shellcode。
- 4. 轻量 JS 持久化窃密：解密运行轻量 JavaScript 拉取后续间谍模块窃取国防、海事与核能资料。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 仿冒域示例：`paknavy.dgps-govtpk.com`；远程载荷：`Fontlayer.rtf`；漏洞：CVE-2017-11882。

## 四、一手权威报告逐字原话

> The attacker sends spear-phishing emails with a DOCX file attached. The document uses the remote template injection technique to download an RTF file stored on a remote server controlled by the attacker.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG/HSDR: 拦截 Word 文档加载非内网可信域的外部 `.rtf`/`.dotm` 远程模板及 `EQNEDT32.EXE` 异常执行。

## 六、一手权威信源

- [SideWinder targets the maritime and nuclear sectors with an updated toolset - Securelist](https://securelist.com/sidewinder-apt-updates-its-toolset-and-targets-nuclear-sector/115847/)
- [SideWinder Utilizes New Infrastructure to Target Ports and Maritime Facilities - Arctic Wolf](https://arcticwolf.com/resources/blog/sidewinder-targets-ports-and-maritime-facilities-in-the-mediterranean-sea/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202506_SideWinder_PakistanMinistryOfInterior_MailGovtOrg_RemoteRTF_DOCX_d3fb61c0|Windows 2025-06 南亚 SideWinder 冒充巴基斯坦内政部公文 110,Ministry of Interior, New framework.docx（伪域 interior-gov-pk[.]mail-govt[.]org 远程模板注入 Profile.rtf 实样）]]（`2025-06-22` | `Windows` | `d3fb61c0211b`）
- [[samples/[sample] Windows_202510_SideWinder_DigitalPakistanVision_FakePMOGovPk_RemoteRTF_DOCX_99ed9f44|Windows 2025-10 南亚 SideWinder 冒充巴基斯坦总理办公室 Digital Pakistan vision.docx（伪造 pmo-gov-pk[.]snagdrive[.]com 远程加载 Font_Updates.rtf 实样）]]（`2025-10-27` | `Windows` | `99ed9f44a02a`）
- [[samples/[sample] Windows_202512_SideWinder_PakistanNewProvinces_FakeCommsGovPk_RemoteRTF_DOCX_30be03d9|Windows 2025-12 南亚 SideWinder 冒充巴基斯坦联邦通信部新省划设简报 Brief National Initiative for New Provinces.docx（伪域 www-communications-gov-pk[.]fetchdrive[.]org 远程注入实样）]]（`2025-12-11` | `Windows` | `30be03d9709a`）
- [[samples/[sample] Windows_202611_SideWinder_IranTravelAdvisory_FakeNepalMoFA_RemoteRTFTemplate_DOCX_07213fea|Windows 2026-11 南亚 SideWinder APT 外交诱饵 Travel Advisory-Iran .docx（伪造尼泊尔外交部域名 mofa-gov-np[.]donwloaad-file[.]org 远程模板注入 Fontlayer.rtf 实样）]]（`2026-11-13` | `Windows` | `07213fea4752`）
- [[samples/[sample] APT_SideWinder_202502_DOCX_RemoteTemplateInjection_RTF_CVE20170199_15cf5271|南亚 SideWinder APT 2025-02 DOCX 远程模板注入实样（document.xml.rels 外链 gso2[.]mail163[.]info/Profile.rtf）]]（`15cf5271c7b9`，`Windows`，永久落盘验证）
