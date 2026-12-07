---
title: "[事件] Black Hat Europe 2025 Silence On macOS基于MALET 46540样本揭示93%未签名执行现状、osascript内存盲区与Santa CEL阻断假密码框规则"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-12"
hop: "Hop-126B"
ui_self_check: "尽管普遍以为Gatekeeper能阻断所有未签名代码，但Black Hat Europe 2025基于MALET 46,540枚样本实测指出93%恶意样本呈未签名状态，终端复制粘贴（ClickFix）与osascript内存脚本令传统防线失明，需借Santa CEL规则专项拦截假密码框。"
---

# [事件] Black Hat Europe 2025 Silence On macOS基于MALET 46540样本揭示93%未签名执行现状、osascript内存盲区与Santa CEL阻断假密码框规则

## 0. §四.4 界面诱骗一句话自检
> 尽管普遍以为Gatekeeper能阻断所有未签名代码，但Black Hat Europe 2025基于MALET 46,540枚样本实测指出93%恶意样本呈未签名状态，终端复制粘贴（ClickFix）与osascript内存脚本令传统防线失明，需借Santa CEL规则专项拦截假密码框。

## 1. 事件摘要与核心载体
Black Hat Europe 2025专题演讲《Silence On macOS》（2025年12月10日）对macOS执行前检查（Gatekeeper/Notarization/XProtect）与运行时管控（AMFI/TCC/SIP）展开系统缺口审计：基于MALET语料库46,540枚macOS恶意样本统计指出，高达93%的恶意样本依然是未签名代码——根源在于通过Terminal复制粘贴执行的ClickFix脚本直接绕过静态公证校验，而传统安全工具虽能看到osascript进程运行却对内存中的脚本正文处于盲区；演讲直指Apple原生防线缺乏基于上下文的脚本参数拦截能力，并给出基于Santa CEL（Common Expression Language）表达式精准阻断假系统密码框（Block Fake Password Prompts）的端侧实战规则。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者通过ClickFix页面诱导macOS用户在Terminal复制粘贴脚本，直接绕过Gatekeeper与Apple公证检查 → 2. 载荷调用系统原生签名二进制osascript在内存中动态渲染假系统密码框，使传统二进制白名单失明 → 3. 受害者输入管理员口令后恶意脚本畅通解锁钥匙串并批量外传敏感资产 → 4. 部署支持CEL上下文参数评估的端侧规则（如Santa规则）在osascript调用假密码框参数瞬间实施精准阻断

## 3. 权威披露核心信号与界面诱骗机制
> Black Hat Europe 2025基于46,540枚MALET样本证实93%恶意代码未签名且借ClickFix与osascript内存脚本穿透Gatekeeper，须引入上下文脚本参数规则阻断假密码框。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR与3B Agent应对osascript、bash/zsh等合法签名的系统解释器启用参数级上下文规则审计，精准阻断含display dialog + with hidden answer的假密码框调用。

## 5. 权威一手信源
- [Silence On macOS - Black Hat Europe 2025](https://i.blackhat.com/BH-EU-25/eu-25-Godwin-Silence-On-macOS.pdf)
