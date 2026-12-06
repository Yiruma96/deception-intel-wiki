---
title: "[事件] 云安全联盟剖析跨12国250余个被黑WordPress站点仿冒OpenAI Atlas与Claude Code并结合公证安装器双重击败Gatekeeper案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球12个国家企业研发与运维工作站"
date: "2026-03"
hop: "Hop-106B"
ui_self_check: "企业研发与IT管理员访问超过250个被入侵的正规WordPress网站时遭遇仿冒OpenAI Atlas、ChatGPT或Claude Code的安装引导：无论是按提示复制终端安装命令，还是下载运行后期推出的带Apple代码签名与公证（Notarized）安装器，macOS原生Gatekeeper防线均告失守并泄露SSH、AWS与K8s核心云凭据。"
---

# [事件] 云安全联盟剖析跨12国250余个被黑WordPress站点仿冒OpenAI Atlas与Claude Code并结合公证安装器双重击败Gatekeeper案

## 0. §四.4 界面诱骗一句话自检
> 企业研发与IT管理员访问超过250个被入侵的正规WordPress网站时遭遇仿冒OpenAI Atlas、ChatGPT或Claude Code的安装引导：无论是按提示复制终端安装命令，还是下载运行后期推出的带Apple代码签名与公证（Notarized）安装器，macOS原生Gatekeeper防线均告失守并泄露SSH、AWS与K8s核心云凭据。

## 1. 事件摘要与核心载体
云安全联盟（Cloud Security Alliance，CSA）AI安全倡议工作组发布专项研究简报，综合Sophos、Jamf与微软遥测剖析2025年底至2026年初横跨12个国家、利用**250余个被攻陷合法WordPress站点**分发的三大波次AI工具伪装攻击链：攻击者紧盯企业员工尝鲜**`OpenAI Atlas`**、`ChatGPT`与`Anthropic Claude Code`的需求，一方面通过零软件漏洞的终端安装指令粘贴直接绕过只校验软件包而不校验Terminal键入命令的Gatekeeper与Notarization；更严峻的是，后续捕获的演进变种直接通过**有效Apple代码签名与官方公证（Code-signed & Notarized）安装器**投递`MacSync`，证明单靠Gatekeeper与签名校验的传统Mac端点安全架构已无法抵御当代针对SSH私钥、AWS密钥、Kubernetes集群配置与密码管理器保险库的云横向渗透。

## 2. 端侧交互行为链（4 阶段）
1. 批量入侵12国超过250个合法WordPress站点搭建可信跳板，投放仿冒`OpenAI Atlas`、`ChatGPT`与`Claude Code`的桌面客户端获取页 → 2. 路线A：通过高仿官方CLI安装文档诱导研发人员在Terminal粘贴执行脚本，从机制盲区绕过Gatekeeper包校验 → 3. 路线B：下发持有真实开发者代码签名并通过苹果Notarization公证的安装器包，正面合法穿透Gatekeeper拦截 → 4. 在失陷研发或IT管理员Mac上集中窃取Keychain、SSH密钥、`~/.aws`凭据、`~/.kube/config`集群配置及密码管理器金库，直接危及企业云底座

## 3. 权威披露原话与界面诱骗信号
> 云安全联盟（CSA）AI安全研究简报指出，横跨12国逾250个被黑WordPress站点的攻击行动仿冒OpenAI Atlas、ChatGPT与Claude Code，先后利用终端粘贴与通过Apple官方代码签名公证的安装器双重击败Gatekeeper，定向洗劫企业研发工作站的SSH、AWS与Kubernetes云凭据。

## 4. 3B Agent 端侧防御与检测要点
遵循CSA企业Mac零信任加固建议：废弃以Gatekeeper/公证通过与否作为唯一放行依据的静态防线，在端侧HSDR对所有新启动进程（即便持有公证签名）并发读取`~/.ssh`、`~/.aws`、`~/.kube`与密码管理器本地加密库的行为实施统一行为熔断。

## 5. 权威一手信源
- [CSA Research Note: MacSync Campaigns via 250+ Compromised WordPress Sites Impersonating OpenAI Atlas & Notarized Gatekeeper Bypass - Cloud Security Alliance](https://labs.cloudsecurityalliance.org/research/csa-research-note-macsync-clickfix-macos-ai-tool-infostealer/)
