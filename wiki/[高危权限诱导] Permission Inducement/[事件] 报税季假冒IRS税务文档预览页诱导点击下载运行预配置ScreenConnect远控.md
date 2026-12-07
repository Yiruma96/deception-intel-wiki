---
title: "[事件] 报税季假冒IRS税务文档预览页诱导点击下载运行预配置ScreenConnect远控"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-53B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "美国企业财务与纳税人"
date: "2025-07"
ui_self_check: "受害者在报税季钓鱼邮件引导的IRS税务通知/退税单查看界面，被“下载安全文档查看器核对税单”话术诱导，双击运行携带有效数字签名的预配置ConnectWise ScreenConnect客户端交出桌面控制权。"
tags:
  - "Hop-53B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 报税季假冒IRS税务文档预览页诱导点击下载运行预配置ScreenConnect远控

## 0. §四.4 界面诱骗一句话自检
> 受害者在报税季钓鱼邮件引导的IRS税务通知/退税单查看界面，被“下载安全文档查看器核对税单”话术诱导，双击运行携带有效数字签名的预配置ConnectWise ScreenConnect客户端交出桌面控制权。

## 1. 事件摘要与核心载体
CyberProof 与 Huntress 等披露报税季高发的 IRS 主题 ScreenConnect 滥用行动：攻击者发送国税局合规通知或退税邮件，诱导点击查看税单按钮下载经 Authenticode 证书填充篡改参数但仍保持有效签名的 ConnectWise ScreenConnect 安装包，受害者误当文档查看器运行后即在无传统恶意代码落地的状态下被攻击者静默接管桌面。

## 2. 端侧交互行为链（4 阶段）
1. 报税季向企业财务与个人投递伪装 IRS 税务审查或退税单审阅邮件 → 2. 落地页提示“点击下载专用安全查看组件打开加密税单文件” → 3. 用户下载并运行文件名伪装为税务文档且带有效官方签名的 ScreenConnect 安装器 → 4. 自动回连预设恶意中继服务器赋予攻击者完整桌面远程控制与文件窃取权限。

## 3. 权威披露原话与界面诱骗信号
> IRS phishing campaigns using malicious ConnectWise ScreenConnect installers, Microsoft Authenticode stuffing, and active certificates to compromise systems.

## 4. 3B Agent 端侧防御与检测要点
端侧解析签名 RMM 安装包（如 ScreenConnect）二进制证书表填充区（Authenticode Stuffing）内嵌的自定义 C2 域名，对文档预览场景拉起 RMM 客户端实施强拦截。

## 5. 权威一手信源
- [CyberProof: ConnectWise ScreenConnect IRS-Themed Phishing Attacks](https://www.cyberproof.com/blog/connectwise-screenconnect-attacks-part-2-irs-themed-attacks/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202511_ScreenConnect_ZoomWorkspace_LeakedBuilderTemplate_RunAsCertutil_BAT_0e4f30b7|Windows 2025-11 ConnectWise ScreenConnect 假 Zoom 会议客户端 ZoomWorkspace.ClientSetup.bat（残留攻击者构建模板 :: EDIT THIS + RunAs 提权 + IWR/certutil 双通道下载实样）]]（`2025-11-19` | `Windows` | `0e4f30b737ba`）
- [[samples/[sample] Windows_202611_ConnectWise_MGHHealthcareRFP_EncodedPS_ImQuirkyPayload_LNK_d0856942|Windows 2026-11 ConnectWise 商业 RMM 医疗招标诱饵 RFP_Invitation_MGH-2026-1047.lnk（-EncodedCommand 无文件拉取 im-quirky[.]com/csr/payload.ps1 实样）]]（`2026-11-04` | `Windows` | `d08569427291`）
- [[samples/[sample] WinMSI_ConnectWise_2026Dec_SignedScreenConnectRMM_4c5ee2ea|[sample] WinMSI_ConnectWise_2026Dec_SignedScreenConnectRMM_4c5ee2ea（2026-12-04 合法DigiCert签名武器化ConnectWise ScreenConnect MSI实样：10.26MB WiX CustomAction预配置中继接管）]]（`sha256:4c5ee2ea8c44` · 本地实样已落盘）
- [[samples/[sample] WinLNK_ConnectWise_2026Dec_RMMProject_4cb1b4f9|[sample] WinLNK_ConnectWise_2026Dec_RMMProject_4cb1b4f9（2026-12-05 滥用合法远控ConnectWise/ScreenConnect项目概览LNK：静默部署合规签名远控）]]（`sha256:4cb1b4f922d3` · 本地实样已落盘）
