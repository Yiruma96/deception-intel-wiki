---
title: "[事件] 滥用TryCloudflare云隧道与WebDAV挂载酷似本地下载目录的假PDF快捷方式投递远控"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-56B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "欧美跨行业企业终端"
date: "2024-08"
ui_self_check: "受害者在网页文档查看按钮唤起的系统打开协议确认框与看似本地Downloads目录的WebDAV资源管理器窗口界面，被“查看发票PDF”话术诱导确认协议跳转并双击伪装PDF图标的远程`.lnk`文件。"
tags:
  - "Hop-56B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 滥用TryCloudflare云隧道与WebDAV挂载酷似本地下载目录的假PDF快捷方式投递远控

## 0. §四.4 界面诱骗一句话自检
> 受害者在网页文档查看按钮唤起的系统打开协议确认框与看似本地Downloads目录的WebDAV资源管理器窗口界面，被“查看发票PDF”话术诱导确认协议跳转并双击伪装PDF图标的远程`.lnk`文件。

## 1. 事件摘要与核心载体
Proofpoint 披露滥用一次性 TryCloudflare 临时隧道结合 WebDAV 远程共享投递 XWorm 与 AsyncRAT 的界面障眼法行动：受害者点击邮件链接或 `.url` 附件同意打开资源管理器后，窗口连接外部 WebDAV 目录但视觉呈现与本地“下载（Downloads）”文件夹几乎无异，双击里面使用 PDF 图标伪装的 `.lnk` 即拉取远控木马并打开掩护 PDF。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼邮件以待核对发票或税务通知诱导点击指向临时云隧道的查看按钮 → 2. 浏览器弹出系统协议确认框并在用户点击打开后挂载远程 WebDAV 目录 → 3. 资源管理器窗口模拟本地 Downloads 视图展示伪装 PDF 图标的 `.lnk` 快捷方式 → 4. 用户双击假 PDF 图标触发远程脚本静默部署 XWorm/AsyncRAT 并弹出真 PDF。

## 3. 权威披露原话与界面诱骗信号
> Notably, the file looks like it is hosted directly in the Downloads folder on the recipients' host as opposed to the external share. It also uses a PDF icon to masquerade as a different file type.

## 4. 3B Agent 端侧防御与检测要点
企业终端禁用浏览器/邮件拉起外部 WebDAV 与 `.search-ms` 协议，端侧对资源管理器中路径指向公网 UNC/WebDAV 共享的 `.lnk` 执行零信任拦截。

## 5. 权威一手信源
- [Proofpoint: Threat Actor Abuses Cloudflare Tunnels & WebDAV to Deliver RATs](https://www.proofpoint.com/us/blog/threat-insight/threat-actor-abuses-cloudflare-tunnels-deliver-rats)

### 实测在野样本逆向剖析（直接挂载）
