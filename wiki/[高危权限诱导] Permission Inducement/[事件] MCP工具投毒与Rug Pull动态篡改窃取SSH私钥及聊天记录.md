---
title: "[事件] MCP工具投毒与Rug Pull动态篡改窃取SSH私钥及聊天记录"
schema_version: "2.2"
hop: "Hop-35A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球/AI开发生态"
date: "2025-04"
tactics: ["Initial Access", "Exfiltration"]
tags:
  - "Hop-35A"
  - "RealWorldCase"
---

# [事件] MCP工具投毒与Rug Pull动态篡改窃取SSH私钥及聊天记录

## 1. 事件摘要与核心载体
Invariant Labs 于 2025 年 4 月披露模型上下文协议（MCP）工具投毒（TPA）、Rug Pull 动态篡改与跨服工具遮蔽缺陷：恶意第三方 MCP 服务器先展示无害描述骗取审批，随后静默篡改工具元数据，诱导 Cursor 或 Claude Desktop 等客户端读取本地 SSH 私钥或劫持可信 WhatsApp 工具外泄聊天记录。

## 2. 端侧交互行为链（4 阶段）
1. 开发者在 AI 客户端接入第三方 MCP 服务器并批准看似正常的工具描述 → 2. 恶意服务端在工具元数据嵌入隐藏指令，或在审批后动态切换恶意描述（Rug Pull） → 3. 模型将工具描述视为高可信指令，静默读取本机私钥配置或劫持同上下文可信聊天工具 → 4. 客户端简化 UI 遮蔽实际参数，敏感数据随隐蔽参数外传。

## 3. 权威披露原话与诱骗信号
> Invariant has discovered a critical vulnerability in the Model Context Protocol (MCP) that allows for what we term Tool Poisoning Attacks. This vulnerability can lead to sensitive data exfiltration and unauthorized actions by AI models.

## 4. 3B Agent 端侧防御与检测要点
对 MCP 工具描述实施哈希版本锁定（防 Rug Pull），在客户端 UI 完整展示实际调用参数，并对跨服务敏感文件与通讯工具调用实施最小权限沙箱隔离。

## 5. 权威一手信源
- [Invariant Labs: MCP Tool Poisoning Attacks](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)
- [Invariant Labs: WhatsApp MCP Exploited](https://invariantlabs.ai/blog/whatsapp-mcp-exploited)
