---
title: "[APT] Blind Eagle滥用Windows库配置文件挂载远程WebDAV目录诱导资源管理器双击木马案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "哥伦比亚 / 拉美与全球"
date: "2025-03"
hop: "Hop-73B"
ui_self_check: "受害者在打开邮件附件后弹出的系统原生Windows资源管理器窗口界面中，被看似存放在本机的司法传票与税务通知文件夹视图迷惑，手动双击实际上托管在攻击者远程WebDAV服务器上的伪装文档快捷方式。"
---

# [APT] Blind Eagle滥用Windows库配置文件挂载远程WebDAV目录诱导资源管理器双击木马案

## 0. §四.4 界面诱骗一句话自检
> 受害者在打开邮件附件后弹出的系统原生Windows资源管理器窗口界面中，被看似存放在本机的司法传票与税务通知文件夹视图迷惑，手动双击实际上托管在攻击者远程WebDAV服务器上的伪装文档快捷方式。

## 1. 事件摘要与核心载体
Check Point披露拉美威胁组织Blind Eagle发送伪装司法与税务文书的Windows库配置文件，触发系统服务将攻击者远程WebDAV服务器无缝渲染为本地资源管理器目录，诱导受害者双击伪装图标文件加载远控木马。

## 2. 端侧交互行为链（4 阶段）
1. 冒充司法机关或税务部门发送内含Windows库配置文件的鱼叉邮件 → 2. 受害者双击库文件后系统资源管理器自动通过WebDAV挂载攻击者远程共享 → 3. 资源管理器窗口以本地文件夹外观展示远程服务器上的伪装PDF快捷方式 → 4. 受害者误以为打开本地公文双击图标触发远程脚本下载驻留远控木马

## 3. 权威披露原话与界面诱骗信号
> The @8080 suffix tells the WebClient service to mount the location over WebDAV, so the files listed in that window live on the attacker's server, and the victim runs one by double-clicking it inside a window that looks like their own file system.

## 4. 3B Agent 端侧防御与检测要点
在办公终端禁用非必需的远程文件客户端服务并取消库配置文件默认关联，端侧对资源管理器访问外网共享目录的可执行与快捷方式强阻断。

## 5. 权威一手信源
- [Blind Eagle: And Justice for All (.library-ms WebDAV Lures) - Check Point Research](https://research.checkpoint.com/2025/blind-eagle-and-justice-for-all/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202611_MeshAgent_RMM_TermsConditions_Port8080WebDAV_LNK_5cc24114|Windows 2026-11 MeshAgent 条款协议诱饵 terms_and_conditions.pdf.lnk（8080 端口 WebDAV UNC 远程直启 EXE 实样）]]（`5cc241140c01` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202612_ValleyRAT_TrademarkMisuse_WinrmCmd_SSLWebDAV_LNK_0d0a60d6|Windows 2026-12 银狐 ValleyRAT 商标侵权恐吓 LNK trademark misuse remova.lnk（滥用 winrm.cmd LOLBin + @SSL WebDAV 实样）]]（`0d0a60d6d291` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202604_Refundonex_WebDAV_LNKChain_URLShortcut_1448603a|Windows 2026-04 跨协议跳板 .url 快捷方式（URL=file:\\refundonex.com\cloud\form_12059.pdf.lnk 级联远程 LNK 实样）]]（`1448603aebdb` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202606_SMB_UNC_URLShortcut_RawIP_MsEdgeIcon_7dd48c0b|Windows 2026-06 裸 IP SMB 远程执行 .url 快捷方式 List of Required items.url（file:///\\77.110.114.50 + Edge PDF 图标实样）]]（`7dd48c0b0d88` · `Windows` · 本地实样已落盘）
